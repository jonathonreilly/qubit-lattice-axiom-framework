"""Row 2244, class D' guide (floating point, free U(1) field on the L^4 torus).

Partial correlation of the two stacked finest fluxes F_p1 (ridge, z4=0) and F_p2
(face, z4=1) given coarser ridge-plane records, proxied by all 2x2 square fluxes on
the even grid of the ridge plane in a window (their span contains every coarser
in-plane loop flux of the window). Also E[Cov(sgn F1, sgn F2 | X)] by Monte Carlo.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

L = 48
k = 2 * np.pi * np.arange(L) / L
kh = 2 * (1 - np.cos(k))
K1 = kh.reshape(L, 1, 1, 1); K2 = kh.reshape(1, L, 1, 1)
K3 = kh.reshape(1, 1, L, 1); K4 = kh.reshape(1, 1, 1, L)
den = K1 + K2 + K3 + K4
den[0, 0, 0, 0] = np.inf
num = (K1 + K2) / den  # spectral weight of (1,2) flux, summed later
g = {}
for d4 in (0, 1):
    g[d4] = (num * np.cos(d4 * k).reshape(1, 1, 1, L)).sum(axis=(2, 3)) / L**2  # (k1,k2)

def D(a, kk):  # sum_{m<a} e^{i k m}
    m = np.arange(a)
    return np.exp(1j * np.outer(kk, m)).sum(axis=1)

def cov(r, s):
    """r,s = (x1,x2,z4,a): a x a square flux with lower corner (x1,x2) at height z4"""
    (x1, x2, z1, a), (y1, y2, z2, b) = r, s
    A = D(a, k).reshape(L, 1) * D(a, k).reshape(1, L)
    B = D(b, k).reshape(L, 1) * D(b, k).reshape(1, L)
    ph = np.exp(1j * (np.outer(k * (x1 - y1), np.ones(L)) + np.outer(np.ones(L), k * (x2 - y2))))
    return float(np.real((g[abs(z1 - z2)] * A * np.conj(B) * ph).sum()) / L**2)

p1 = (2, 2, 0, 1); p2 = (2, 2, 1, 1)
X = [(2 * i, 2 * j, 0, 2) for i in range(-3, 5) for j in range(-3, 5)]
recs = [p1, p2] + X
n = len(recs)
C = np.empty((n, n))
for i in range(n):
    for j in range(i, n):
        C[i, j] = C[j, i] = cov(recs[i], recs[j])
S11 = C[:2, :2]; S12 = C[:2, 2:]; S22 = C[2:, 2:]
cond = S11 - S12 @ np.linalg.solve(S22, S12.T)
k_unc = S11[0, 1] / np.sqrt(S11[0, 0] * S11[1, 1])
k_par = cond[0, 1] / np.sqrt(cond[0, 0] * cond[1, 1])
print(f"Var F_p = {S11[0,0]:.6f}, unconditional kappa = {k_unc:.6f}")
print(f"conditional variances {cond[0,0]:.6f} {cond[1,1]:.6f}; partial kappa given {len(X)} 2x2 ridge squares = {k_par:.6f}")

# E[Cov(sgn F1, sgn F2 | X)] = E[sgn F1 sgn F2] - E[E[sgn F1|X] E[sgn F2|X]]
from scipy.special import erf
rng = np.random.default_rng(2244)
Lc = np.linalg.cholesky(S22)
W = np.linalg.solve(S22, S12.T)  # conditional mean = W^T x
xs = rng.standard_normal((200000, len(X))) @ Lc.T
m = xs @ W
e1 = erf(m[:, 0] / np.sqrt(2 * cond[0, 0])); e2 = erf(m[:, 1] / np.sqrt(2 * cond[1, 1]))
uncond = 2 / np.pi * np.arcsin(k_unc)
print(f"E[sgn sgn] = {uncond:.6f}; E[E[sgn1|X]E[sgn2|X]] ~ {np.mean(e1*e2):.6f} (MC, 2e5); "
      f"E[Cov(sgn,sgn|X)] ~ {uncond - np.mean(e1*e2):.6f}")
