"""Row 2244 free-field correlations (guide only, floating point).

kappa = Cov(F_p1, F_p2) / Var(F_p) for two (1,2) plaquette fluxes stacked one
step apart in direction 4, free U(1) lattice field, action (1/2) sum_p F_p^2.
Cov = 4 (G(e4) - G(e1+e4)),  Var = 4 (G(0) - G(e1)) = 1/2 (infinite volume).
Also: the same ratio for s x s square fluxes stacked s apart (stage-j analogue).
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy import integrate, special

def q(x, t):  # 1D continuous-time walk kernel, rate 1 each way, infinite line
    return special.ive(abs(x), 2 * t)

def p(xs, t):
    out = 1.0
    for x in xs:
        out = out * q(x, t)
    return out

def Gdiff(x, y):
    f = lambda t: p(x, t) - p(y, t)
    a, _ = integrate.quad(f, 0, 50, limit=400)
    b, _ = integrate.quad(f, 50, np.inf, limit=400)
    return a + b

d_stack = Gdiff((0, 0, 0, 1), (1, 0, 0, 1))
d_var = Gdiff((0, 0, 0, 0), (1, 0, 0, 0))
print("infinite volume: G(0)-G(e1) =", d_var, "(exact 1/8)")
print("infinite volume: G(e4)-G(e1+e4) =", d_stack, " lower bound used 1/324 =", 1 / 324)
kinf = 8 * d_stack / (8 * d_var)
print("kappa_inf =", kinf, " (2/pi) arcsin kappa =", 2 / np.pi * np.arcsin(kinf),
      " proved lower bound 2/81 =", 2 / 81)

# torus L, Fourier sums
L = 48
k = 2 * np.pi * np.arange(L) / L
c = np.cos(k)
kh = 2 * (1 - c)
K1, K2, K3, K4 = np.meshgrid(kh, kh, kh, kh, indexing="ij", sparse=True)
den = K1 + K2 + K3 + K4
den[0, 0, 0, 0] = np.inf

def torus_ratio(s):
    # |D_s(k)|^2 = (1-cos(sk))/(1-cos k), = s^2 at k=0
    with np.errstate(divide="ignore", invalid="ignore"):
        Ds = np.where(c < 1 - 1e-15, (1 - np.cos(s * k)) / (1 - c), float(s * s))
    D1 = Ds.reshape(L, 1, 1, 1)
    D2 = Ds.reshape(1, L, 1, 1)
    C4 = np.cos(s * k).reshape(1, 1, 1, L)
    w = (K1 + K2) * D1 * D2 / den
    var = w.sum() / L**4
    cov = (w * C4).sum() / L**4
    return cov / var, var, cov

for s in (1, 2, 4, 8):
    r, var, cov = torus_ratio(s)
    print(f"torus L={L} square side s={s}: Var={var:.6f} Cov={cov:.6f} kappa_s={r:.6f}")
