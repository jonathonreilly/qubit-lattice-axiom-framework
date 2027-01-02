#!/usr/bin/env python3
"""Row 2205. Second derivation of the capped-column numbers by direct SU(2) integration (no characters):
one-link convolution as an integral kernel on S^3 in the class angle, Funk-Hecke form
  K_L(th,th') = (1/2) int_{-1}^{1} f(cos th cos th' + sin th sin th' c) P_L(c) dc,
acting on L^2((2/pi) sin^2 th dth); D_L = f^{1/2} K_L^4 f^{1/2}. L=0: class functions; L=1: vector sector.
Also: the absolute form of the cap in the vector sector, cap spin by cap spin (character side).
Floating point: a guide, not a proof step."""
import numpy as np, mpmath as mp
from scipy.special import roots_legendre, eval_legendre, roots_gegenbauer, eval_gegenbauer, eval_chebyu
from numerics import rj, sector

def nystrom(beta, L, n=160, nc=160):
    x, w = roots_legendre(n); th = (x + 1) * np.pi / 2; w = w * np.pi / 2 * (2 / np.pi) * np.sin(th) ** 2
    c, wc = roots_legendre(nc)
    c0 = float(2 * mp.besseli(1, beta) / beta)
    ct, st = np.cos(th), np.sin(th)
    arg = ct[:, None, None] * ct[None, :, None] + st[:, None, None] * st[None, :, None] * c[None, None, :]
    K = 0.5 * np.sum(np.exp(beta * arg) / c0 * (wc * eval_legendre(L, c))[None, None, :], axis=2)
    M = np.sqrt(w)[:, None] * K * np.sqrt(w)[None, :]
    fh = np.sqrt(np.exp(beta * ct) / c0)
    Dm = fh[:, None] * np.linalg.matrix_power(M, 4) * fh[None, :]
    ev = np.sort(np.linalg.eigvalsh((Dm + Dm.T) / 2))[::-1]
    evC = np.sort(np.linalg.eigvalsh((M + M.T) / 2))[::-1]
    return ev, evC

def vector_abs_by_cap_spin(beta, nmax=40, kmax=40, nq=400):
    """mu0 in the vector sector with |.| taken on every cap-spin term: F_abs = sum_k d_k r_k |<n|chi_k|m>|."""
    L = 1
    x, w = roots_gegenbauer(nq, L + 1)
    ns = list(range(L, nmax + 1))
    B = np.array([eval_gegenbauer(n - L, L + 1, x) for n in ns]); B = B / np.sqrt(np.sum(w * B * B, axis=1))[:, None]
    Fs = np.zeros((len(ns), len(ns))); Fa = np.zeros_like(Fs); nneg = 0
    for k in range(kmax + 1):
        Mk = (B * (w * eval_chebyu(k, x))) @ B.T
        Mk[np.abs(Mk) < 1e-13] = 0
        coef = (k + 1) * (1.0 if k == 0 else rj(beta, k))
        Fs += coef * Mk; Fa += coef * np.abs(Mk); nneg += int((Mk < 0).sum())
        if k == 2: M2_11 = Mk[0, 0]
    c2 = np.array([rj(beta, n) ** 2 for n in ns])
    es = np.sort(np.linalg.eigvalsh(c2[:, None] * Fs * c2[None, :]))[::-1]
    ea = np.sort(np.linalg.eigvalsh(c2[:, None] * Fa * c2[None, :]))[::-1]
    return es[0], ea[0], M2_11, nneg

if __name__ == '__main__':
    print('beta | character side: lam0 lam1 mu0 | direct side: lam0 lam1 mu0 | one-link conv top eigenvalues L=0 (1, r, r1) and L=1 (r, r1)')
    for beta in (0.8, 1.0, 2.0, 2.5):
        e0, _, _ = sector(beta, 0); e1, _, _ = sector(beta, 1)
        d0, c0v = nystrom(beta, 0); d1, c1v = nystrom(beta, 1)
        print(f'{beta} | {e0[0]:.10f} {e0[1]:.10f} {e1[0]:.10f} | {d0[0]:.10f} {d0[1]:.10f} {d1[0]:.10f} | {c0v[0]:.8f} {c0v[1]:.8f} {c0v[2]:.8f} ; {c1v[0]:.8f} {c1v[1]:.8f}   (r={rj(beta,1):.8f}, r1={rj(beta,2):.8f})')
    print('\nvector sector, cap-spin absolute form:')
    print('beta  mu0_signed  mu0_abs  ratio  ratio^2  (1-r1)/(1+r1)  <chi_1> on first vector state  #negative cap-spin entries')
    for beta in (0.8, 1.0, 1.5, 2.0, 2.2, 2.5, 4.0):
        s, a, m2, nneg = vector_abs_by_cap_spin(beta)
        r1 = rj(beta, 2)
        print(f'{beta:4.1f}  {s:.8f}  {a:.8f}  {s/a:.5f}  {(s/a)**2:.5f}  {(1-r1)/(1+r1):.5f}  {m2:.6f}  {nneg}')
