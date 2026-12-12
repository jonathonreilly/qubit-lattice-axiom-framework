#!/usr/bin/env python3
"""Row 2205 numerics (floating point: a guide, never a proof step).
SU(2): r_j = I_{2j+1}(beta)/I_1(beta).  U(1): t_n = I_n(beta)/I_0(beta).
Capped single-plaquette column D = f^{1/2} C^4 f^{1/2} split by conjugation spin L (L=0 class functions,
L=1 vector sector that carries the extra singlet, L=2 tensor sector).
Tube-tree test value Theta = A (3 + 12 kappa + 12 sqrt(kappa)), A = r^4, kappa = 1 + 3 r_1.
"""
import numpy as np, mpmath as mp
from scipy.special import roots_gegenbauer, eval_gegenbauer, roots_legendre
mp.mp.dps = 30

def rj(beta, n):   # n = 2j
    return float(mp.besseli(n + 1, beta) / mp.besseli(1, beta))
def tn(beta, n):
    return float(mp.besseli(n, beta) / mp.besseli(0, beta))

def quad_check(beta):
    # direct class-angle quadrature of r and r_1 (independent of Bessel functions)
    x, w = roots_legendre(200)
    th = (x + 1) * np.pi / 2; w = w * np.pi / 2
    dens = np.exp(beta * np.cos(th)) * np.sin(th) ** 2
    Z = np.sum(w * dens)
    r = np.sum(w * dens * np.cos(th)) / Z                    # int f w0
    r1 = np.sum(w * dens * (4 * np.cos(th) ** 2 - 1)) / (3 * Z)
    return r, r1

def sector(beta, L, nmax=40, nq=400):
    """Top eigenvalues of C^2 F C^2 in the conjugation-spin-L sector. Basis: Gegenbauer C^{(L+1)}_{n-L}(cos th), n>=L,
    orthogonal for (1-x^2)^{L+1/2} dx; one-link convolution eigenvalue r_{n/2}; signed and entrywise-absolute forms."""
    x, w = roots_gegenbauer(nq, L + 1)
    ns = list(range(L, nmax + 1))
    B = np.array([eval_gegenbauer(n - L, L + 1, x) for n in ns])
    B = B / np.sqrt(np.sum(w * B * B, axis=1))[:, None]
    c0 = float(2 * mp.besseli(1, beta) / beta)
    f = np.exp(beta * x) / c0
    F = (B * (w * f)) @ B.T
    c2 = np.array([1.0 if n == 0 else rj(beta, n) ** 2 for n in ns])
    Ssig = c2[:, None] * F * c2[None, :]
    Sabs = c2[:, None] * np.abs(F) * c2[None, :]
    ev = np.sort(np.linalg.eigvalsh(Ssig))[::-1]
    eva = np.sort(np.linalg.eigvalsh(Sabs))[::-1]
    return ev, eva, F

def u1_column(beta, nmax=40):
    ns = np.arange(-nmax, nmax + 1)
    F = np.array([[tn(beta, abs(n - m)) for m in ns] for n in ns])
    c2 = np.array([tn(beta, abs(n)) ** 2 for n in ns])
    ev = np.sort(np.linalg.eigvalsh(c2[:, None] * F * c2[None, :]))[::-1]
    return ev

def theta(A, kappa, n1=3, n2=12): return A * (n1 + n2 * kappa + 2 * np.sqrt(n1 * n2 * kappa))

def bisect(fun, lo, hi):
    for _ in range(80):
        mid = (lo + hi) / 2
        if fun(mid) < 1: lo = mid
        else: hi = mid
    return lo

if __name__ == '__main__':
    print('== quadrature cross-check of r, r1 (class-angle integral vs Bessel ratio) ==')
    for beta in (0.8, 1.0, 2.0, 2.5):
        q = quad_check(beta); print(f'beta={beta}: quad r={q[0]:.12f} r1={q[1]:.12f} | bessel r={rj(beta,1):.12f} r1={rj(beta,2):.12f}')
    print('\n== SU(2) table ==')
    print('beta   r        r1       A=r^4     kappa   3A      Theta   g*      lam1/lam0  mu0/lam0  mu0abs/lam0 (mu0/lam1)^2 nu0/lam0   B_e=r^6(1+3r1)/4  k0  k1')
    for beta in (0.8, 1.0, 1.5, 1.8, 2.0, 2.2, 2.5, 4.0):
        r, r1 = rj(beta, 1), rj(beta, 2)
        A = r ** 4; kap = 1 + 3 * r1
        th = theta(A, kap)
        # needed junction factor g: 3 + 12 g kap + 12 sqrt(g kap) = 1/A
        y = (-12 + np.sqrt(144 + 48 * (1 / A - 3))) / 24   # y = sqrt(g kap), 12 y^2 + 12 y + 3 - 1/A = 0
        gstar = y * y / kap if 1 / A > 3 else float('nan')
        e0, _, _ = sector(beta, 0); e1, e1a, F1 = sector(beta, 1); e2, _, _ = sector(beta, 2)
        print(f'{beta:4.1f} {r:.6f} {r1:.6f} {A:.6f} {kap:.4f} {3*A:.4f} {th:.4f} {gstar:.4f}  {e0[1]/e0[0]:.6f}  {e1[0]/e0[0]:.6f}  {e1a[0]/e0[0]:.6f}   {(e1[0]/e0[1])**2:.4f}    {e2[0]/e0[0]:.2e}  {r**6*(1+3*r1)/4:.6f} {r**6/4:.6f} {3*r**6*r1/4:.6f}')
    b = 2.0; e0, _, _ = sector(b, 0); e1, e1a, F1 = sector(b, 1)
    print('\nbeta=2 detail: lam0, lam1 =', e0[:2], ' mu0, mu0abs =', e1[0], e1a[0])
    print('leading forms: r^4(1+3r1) =', rj(b,1)**4*(1+3*rj(b,2)), ' r^4(1-r1) =', rj(b,1)**4*(1-rj(b,2)), ' r^4(1+r1) =', rj(b,1)**4*(1+rj(b,2)))
    print('F^(1) top-left 3x3 (vector sector cap matrix; first entry should be 1 - r1):\n', F1[:3, :3], ' 1-r1 =', 1 - rj(b, 2))
    print('negative entries of F^(1) (first 8x8):', int((F1[:8, :8] < -1e-12).sum()))
    bs = bisect(lambda be: theta(rj(be, 1) ** 4, 1 + 3 * rj(be, 2)), 0.1, 6.0)
    print(f'\nSU(2) tube-tree threshold: Theta=1 at beta*={bs:.4f}, r*={rj(bs,1):.4f}, r1*={rj(bs,2):.4f}')
    bs0 = bisect(lambda be: theta(rj(be, 1) ** 4, 1.0), 0.1, 6.0)
    print(f'SU(2) with the extra singlet dropped (kappa=1): beta*={bs0:.4f}, r*={rj(bs0,1):.4f}')
    bp = bisect(lambda be: 3 * rj(be, 1) ** 4, 0.1, 30.0)
    print(f'SU(2) paths only (3A=1): beta={bp:.4f}, r={rj(bp,1):.4f}')
    print('\n== U(1) control ==')
    print('beta   t1       t2       A=t1^4    kappa   3A      Theta   lam1/lam0')
    for beta in (0.5, 0.8, 0.96, 1.011, 1.2, 1.5, 2.0, 3.0):
        t1, t2 = tn(beta, 1), tn(beta, 2); A = t1 ** 4; kap = 1 + t2
        ev = u1_column(beta)
        print(f'{beta:5.3f} {t1:.6f} {t2:.6f} {A:.6f} {kap:.4f} {3*A:.4f} {theta(A,kap):.4f}  {ev[1]/ev[0]:.6f}')
    bu = bisect(lambda be: theta(tn(be, 1) ** 4, 1 + tn(be, 2)), 0.05, 6.0)
    print(f'U(1) tube-tree threshold: Theta=1 at beta*={bu:.4f}, t1*={tn(bu,1):.4f}, t2*={tn(bu,2):.4f}')
    bup = bisect(lambda be: 3 * tn(be, 1) ** 4, 0.05, 30.0)
    print(f'U(1) paths only (3A=1): beta={bup:.4f}, t1={tn(bup,1):.4f}')
    print(f'U(1) bulk transition (CITED, numerical): beta_c ~ 1.011, t1 = {tn(1.011,1):.4f}; SU(2) beta with the same ratio r: ', end='')
    bm = bisect(lambda be: rj(be, 1) / tn(1.011, 1), 0.1, 6.0); print(f'{bm:.4f}')
    # cell-level count: 7 path exits, 21 exit pairs
    print('\n== cell-level generating function 7A + 2 sqrt(21 B) < 1 : admissible A with B = g A^2 ==')
    for g in (1.0, 3/7, 1/3, 3/13, 1/4, 0.0):
        print(f'g={g:.4f}: A < {1/(7+2*np.sqrt(21*g)):.5f}')
