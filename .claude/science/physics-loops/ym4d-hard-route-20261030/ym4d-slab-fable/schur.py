"""Schur-complement channel decomposition and the response kernel mu.

Per momentum k (slice variables (w; u)):
  log det A_theta = log det a_uu,theta + log sigma_theta,
  sigma_theta = a_ww - a_wu a_uu^{-1} a_uw   (stiffness of the wall-to-wall holonomy field w)
  mu(k) = sigma'_theta / (2 sigma)  at theta = 0.
  F2(k) = d^2 log det a_uu + sigma''/sigma - 4 mu^2  (+ neutral).

Trial family ("Schur family"): M lower triangular in (w; u), M_ww = mu_R = real-space
truncation of mu to the cube |x_i| <= R, M_uu = a_uu^{-1} A1_uu / 2,
M_uw = a_uu^{-1} (A1_uw - M_uu^dag a_uw - a_uw mu_R).  Its certified variance is
  full - 4 sum_k |mu - mu_R|^2,
so the lost response at height D is  loss = 4 D sum_{x outside cube} |mu(x)|^2  (Parseval).
"""
import numpy as np
import slabk


def channel_per_k(D, n, J):
    """Returns sigma, rho=sigma', sigma'', Tu = d^2 log det a_uu, neutral  (arrays over J).
    At k = 0 the w mode is absent: sigma=1, rho=0, sigma''=0 there."""
    A0, A1, A2, N0, N2 = slabk.sector_matrices(D, n, J, "uniform")
    K = len(J)
    iszero = np.all(J % n == 0, axis=1)
    sig = np.ones(K)
    rho = np.zeros(K)
    sig2 = np.zeros(K)
    Tu = np.zeros(K)
    neu = np.zeros(K)
    nu = A0.shape[1] - 1
    if nu > 0:
        g = np.linalg.inv(A0[:, 1:, 1:])
        gA1 = g @ A1[:, 1:, 1:]
        Tu = (np.einsum("kij,kji->k", g, A2[:, 1:, 1:]) - np.einsum("kij,kji->k", gA1, gA1)).real
        X = np.einsum("kij,kj->ki", g, A0[:, 1:, 0])          # g a_uw
        s0 = A0[:, 0, 0] - np.einsum("kj,kj->k", A0[:, 0, 1:], X)
        s1 = (A1[:, 0, 0] - 2 * np.einsum("kj,kj->k", A1[:, 0, 1:], X).real
              + np.einsum("ki,kij,kj->k", X.conj(), A1[:, 1:, 1:], X))
        Y = A1[:, 1:, 0] - np.einsum("kij,kj->ki", A1[:, 1:, 1:], X)
        s2 = (A2[:, 0, 0] - 2 * np.einsum("kj,kj->k", A2[:, 0, 1:], X).real
              + np.einsum("ki,kij,kj->k", X.conj(), A2[:, 1:, 1:], X)
              - 2 * np.einsum("ki,kij,kj->k", Y.conj(), g, Y))
    else:
        s0, s1, s2 = A0[:, 0, 0], A1[:, 0, 0], A2[:, 0, 0]
    nz = ~iszero
    sig[nz] = s0[nz].real
    rho[nz] = s1[nz].real
    sig2[nz] = s2[nz].real
    # neutral
    for mask, sl in ((nz, slice(0, None)), (iszero, slice(1, None))):
        if mask.any() and N0[mask][:, sl, sl].shape[1] > 0:
            G0 = np.linalg.inv(N0[mask][:, sl, sl])
            neu[mask] = 0.5 * np.einsum("kij,kji->k", G0, N2[mask][:, sl, sl]).real
    return sig, rho, sig2, Tu, neu


def channels(D, n, chunk=4000):
    """Full-grid arrays [n,n,n] of sigma, rho, and the channel sums.
    Uses the symmetries: sigma even in every k_i, rho odd in k_s and even in k_1,k_2."""
    keys, mult = slabk.reduced_kgrid(n)
    S = {}
    tot = np.zeros(4)  # Tu, sigma''/sigma, 4mu^2, neutral
    sigf = np.zeros((n, n, n))
    rhof = np.zeros((n, n, n))
    for a in range(0, len(keys), chunk):
        Jc = keys[a:a + chunk]
        sig, rho, sig2, Tu, neu = channel_per_k(D, n, Jc)
        m = mult[a:a + chunk]
        mu = rho / (2 * sig)
        tot += np.array([(m * Tu).sum(), (m * sig2 / sig).sum(), (m * 4 * mu * mu).sum(), (m * neu).sum()])
        for (j0, j1, j2), s_, r_ in zip(Jc, sig, rho):
            for a0, sg in ((j0, 1.0), ((n - j0) % n, -1.0)):
                for b1, c2 in ((j1, j2), (j2, j1)):
                    for b in (b1, (n - b1) % n):
                        for c in (c2, (n - c2) % n):
                            sigf[a0, b, c] = s_
                            rhof[a0, b, c] = sg * r_ if a0 != (n - a0) % n else (r_ if sg > 0 else rhof[a0, b, c])
    # rho at self-conjugate k_s (0 or pi) must vanish
    tot *= D / n ** 3
    return sigf, rhof, tot


def mu_real_space(sigf, rhof):
    mu_k = rhof / (2 * sigf)
    mu_k[0, 0, 0] = 0.0
    mu_x = np.fft.ifftn(mu_k)
    return mu_k, mu_x


def tail_loss(D, n, mu_x, Rs, shape="cube"):
    c = np.arange(n)
    c = np.where(c > n // 2, c - n, c)
    X, Y, Z = np.meshgrid(c, c, c, indexing="ij")
    w2 = np.abs(mu_x) ** 2
    if shape == "cube":
        r = np.maximum(np.maximum(np.abs(X), np.abs(Y)), np.abs(Z))
    else:
        r = np.sqrt(X * X + Y * Y + Z * Z)
    return np.array([4 * D * w2[r > R].sum() for R in Rs])


if __name__ == "__main__":
    np.set_printoptions(precision=10, linewidth=200)
    for (D, n) in ((1, 8), (2, 8), (3, 12), (4, 16)):
        sigf, rhof, tot = channels(D, n)
        h1 = slabk.H1(D, n)
        print("D=%d n=%d: Tu=%.10f Tsig=%.10f 4mu2=%.10f neutral=%.10f  sum=%.10f  H1=%.10f"
              % (D, n, tot[0], tot[1], tot[2], tot[3], tot[0] + tot[1] - tot[2] + tot[3], h1))
        mu_k, mu_x = mu_real_space(sigf, rhof)
        print("   max |Re mu_x| = %.2e (should be 0), Parseval: %.10f vs %.10f"
              % (np.abs(mu_x.real).max(), 4 * D * (np.abs(mu_x) ** 2).sum(), tot[2]))
        print("   loss(R) cube R=0..n/2:", tail_loss(D, n, mu_x, range(0, n // 2 + 1)))
        print("   -Im mu(x) on the s axis x=(j,0,0):", (-mu_x.imag[:n // 2 + 1, 0, 0]))
