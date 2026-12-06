"""epsilon_D(R): extra loss when the WHOLE Schur kernel (mu cut at R) is cut hard at the cube R.
loss_hard(R) = tau(R) + eps(R).  Also prints the u-sector-only statistics."""
import sys, json, time
import numpy as np
import trial, slabk

def run(D, n, Rs):
    A0, A1, A0raw, A1raw = trial.full_grid(D, n)
    N = A0.shape[1]
    G = np.linalg.inv(A0)
    GA1 = G @ A1
    full = np.einsum("kij,kji->", GA1, GA1).real
    f = D / n ** 3
    g = np.linalg.inv(A0[:, 1:, 1:])
    X = np.einsum("kij,kj->ki", g, A0raw[:, 1:, 0])
    k = 2 * np.pi * slabk.kgrid(n) / n
    lam = (2 - 2 * np.cos(k)).sum(1); lam[0] = 1.0
    mu = np.sin(k[:, 0]) / lam; mu[0] = 0.0
    Muu = 0.5 * g @ A1raw[:, 1:, 1:]
    MuuH = np.conj(np.swapaxes(Muu, 1, 2))
    base_uw = np.einsum("kij,kj->ki", g, A1raw[:, 1:, 0] - np.einsum("kij,kj->ki", MuuH, A0raw[:, 1:, 0]))
    del MuuH
    mux = np.fft.ifftn(mu.reshape(n, n, n))
    out = {}
    for R in Rs:
        muR = np.fft.fftn(mux * trial.cube_mask(n, R)).reshape(-1)
        tau = f * 4 * (np.abs(mu - muR) ** 2).sum()
        M = np.zeros_like(A0)
        M[:, 0, 0] = muR
        M[:, 1:, 1:] = Muu
        M[:, 1:, 0] = base_uw - X * muR[:, None]
        MR = trial.trunc(M, n, R)
        del M
        cap, cov, var = trial.captured(A0, A1, G, MR)
        hard = f * (full - cap)
        out[R] = (tau, hard, hard - tau)
        print("D=%d n=%d R=%2d (R/D=%.3f): tau=%.8f hard=%.8f eps=%.3e" % (D, n, R, R / D, tau, hard, hard - tau), flush=True)
    return out

if __name__ == "__main__":
    res = {}
    for spec in sys.argv[1:]:
        D, n = map(int, spec.split(","))
        Rs = [R for R in range(1, n // 2) if R <= 2 * D + 2]
        r = run(D, n, Rs)
        res[spec] = {str(R): v for R, v in r.items()}
        json.dump(res, open("eps_%s.json" % "_".join(sys.argv[1:]).replace(",", "x"), "w"))
