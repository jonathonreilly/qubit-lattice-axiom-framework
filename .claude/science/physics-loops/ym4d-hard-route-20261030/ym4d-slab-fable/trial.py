"""Direct evaluation of explicit finite-range response fields in the Gaussian measure.

For a linear field V = M u (translation invariant, matrix kernel M(x), charged sector),
with K(k) = (A0 M + M^dag A0)/2, the certified part of the score variance is
    cap(M) = sum_k [ 4 tr(A1 G K G) - 4 tr(K G K G) ]  <=  full = sum_k tr(A1 G A1 G),
and the lost response at height D is  loss = (D/n^3) (full - cap).

Fields tested:
  'tri'  : the Schur (lower-triangular) field with mu truncated to the cube R1, then the
           WHOLE kernel truncated to the cube R (hard range R).  R=None: no outer truncation.
  'sym'  : M* = G A1 / 2 truncated to the cube R.
"""
import sys
import numpy as np
import slabk


def full_grid(D, n):
    J = slabk.kgrid(n)
    A0, A1, A2, N0, N2 = slabk.sector_matrices(D, n, J, "uniform")
    A0raw, A1raw = A0.copy(), A1.copy()
    # k = 0: remove the w mode by decoupling it
    A0[0, 0, :] = 0
    A0[0, :, 0] = 0
    A0[0, 0, 0] = 1.0
    A1[0, 0, :] = 0
    A1[0, :, 0] = 0
    return A0, A1, A0raw, A1raw


def cube_mask(n, R):
    c = np.arange(n)
    c = np.where(c > n // 2, c - n, c)
    X, Y, Z = np.meshgrid(c, c, c, indexing="ij")
    return (np.maximum(np.maximum(np.abs(X), np.abs(Y)), np.abs(Z)) <= R)


def trunc(Mk, n, R):
    """Mk: [K,N,N] on the full grid; hard truncation of the real-space kernel to cube R."""
    N = Mk.shape[1]
    Mx = np.fft.ifftn(Mk.reshape(n, n, n, N, N), axes=(0, 1, 2))
    Mx *= cube_mask(n, R)[..., None, None]
    return np.fft.fftn(Mx, axes=(0, 1, 2)).reshape(-1, N, N)


def captured(A0, A1, G, M):
    M = M.copy()
    M[0, 0, :] = 0   # the w mode does not exist at k = 0
    M[0, :, 0] = 0
    K = 0.5 * (A0 @ M + np.conj(np.swapaxes(M, 1, 2)) @ A0)
    GK = G @ K
    GA1 = G @ A1
    cov = np.einsum("kij,kji->", GA1, GK).real
    var = np.einsum("kij,kji->", GK, GK).real
    return 4 * cov - 4 * var, cov, var


def run(D, n, R1s, Rs):
    A0, A1, A0raw, A1raw = full_grid(D, n)
    K_, N = A0.shape[0], A0.shape[1]
    G = np.linalg.inv(A0)
    GA1 = G @ A1
    full = np.einsum("kij,kji->", GA1, GA1).real
    f = D / n ** 3
    print("D=%d n=%d N=%d: full variance term (D/n^3) sum tr(GA1GA1) = %.10f" % (D, n, N, f * full), flush=True)
    # Schur pieces
    g = np.linalg.inv(A0[:, 1:, 1:])
    A0z, A1z = A0, A1
    A0, A1 = A0raw, A1raw      # raw entries: the kernel is continued smoothly through k = 0
    X = np.einsum("kij,kj->ki", g, A0[:, 1:, 0])
    s0 = (A0[:, 0, 0] - np.einsum("kj,kj->k", A0[:, 0, 1:], X)).real
    s1 = (A1[:, 0, 0] - 2 * np.einsum("kj,kj->k", A1[:, 0, 1:], X).real
          + np.einsum("ki,kij,kj->k", X.conj(), A1[:, 1:, 1:], X)).real
    mu = s1 / (2 * s0)
    mu[0] = 0.0
    Muu = 0.5 * g @ A1[:, 1:, 1:]
    MuuH = np.conj(np.swapaxes(Muu, 1, 2))
    base_uw = np.einsum("kij,kj->ki", g, A1[:, 1:, 0] - np.einsum("kij,kj->ki", MuuH, A0[:, 1:, 0]))
    A0, A1 = A0z, A1z

    def tri(muR):
        M = np.zeros_like(A0)
        M[:, 0, 0] = muR
        M[:, 1:, 1:] = Muu
        M[:, 1:, 0] = base_uw - X * muR[:, None]
        return M

    mask_cache = {}
    mux = np.fft.ifftn(mu.reshape(n, n, n))
    out = []
    for R1 in R1s:
        muR = np.fft.fftn(mux * cube_mask(n, R1)).reshape(-1)
        pars = 4 * (np.abs(mu - muR) ** 2).sum()
        M = tri(muR)
        cap, _, _ = captured(A0, A1, G, M)
        print("  tri R1=%2d, no outer cut : loss=%.10f  (Parseval formula %.10f)" % (R1, f * (full - cap), f * pars), flush=True)
        for R in Rs:
            if R < R1:
                continue
            MR = trunc(M, n, R)
            cap, cov, var = captured(A0, A1, G, MR)
            # optimal rescaling alpha of the truncated field
            capopt = cov * cov / var
            print("  tri R1=%2d, hard range R=%2d: loss=%.10f   with optimal scale: %.10f" % (R1, R, f * (full - cap), f * (full - capopt)), flush=True)
            out.append((R1, R, f * (full - cap)))
    for R in Rs:
        MR = trunc(0.5 * GA1, n, R)
        cap, cov, var = captured(A0, A1, G, MR)
        print("  sym  hard range R=%2d: loss=%.10f   with optimal scale: %.10f" % (R, f * (full - cap), f * (full - cov * cov / var)), flush=True)
    return out


if __name__ == "__main__":
    D, n = int(sys.argv[1]), int(sys.argv[2])
    R1s = [int(x) for x in sys.argv[3].split(",")]
    Rs = [int(x) for x in sys.argv[4].split(",")]
    run(D, n, R1s, Rs)
