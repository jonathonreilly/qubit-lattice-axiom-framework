"""GUIDE (floating point). Massive / massless lattice scalar on the four shapes B_j=(2L)^j L^(3-j),
slab lag k=L/2 (physical r/2), mesh a=r/L. Variance-one modes xi_l, u_l=exp(-k w_l), c_l=u/(1-u^2).
Four-pin defect = sum_l c_l (xi-xi')(zeta-zeta').
Ellipsoid G_R = {sum c_l xi_l^2 <= R^2}, R^2 = log(129/128)/4, so sup_{G^4} |defect| = 4R^2 exactly.
Reports, per (m r, shape, L):
  Sc = sum c_l, cmax, N1 = 4 q^2 cmax (zero-mode quantile pair, any G), N2 = 1.9976 Sc (pair average, any G),
  Chernoff upper bounds for H3 (vacuum), H4 (periodic 2k slice), H2 (escape from G in lag k).
"""
import os, sys, math
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.stats import norm

LOGC = math.log(129/128)
R2 = LOGC/4
ETA, ETA1, ETAP = 1/16384, 1/1024, 1/32768
Q = norm.isf(ETA)          # G meets {xi_0 >= q} whenever P(xi_0>=q) > eta


def modes(L, j, mr):
    k = L//2
    ma = mr/L
    sides = [2*L]*j + [L]*(3-j)
    s1 = [4*np.sin(np.pi*np.arange(Li)/Li)**2 for Li in sides]
    # accumulate weights by looping over first axis to bound memory
    out = []
    s23 = (s1[1][:, None] + s1[2][None, :]).ravel()
    for a in s1[0]:
        s = ma*ma + a + s23
        w = 2*np.arcsinh(np.sqrt(s)/2)
        out.append(np.exp(-k*w))
    u = np.concatenate(out)
    return u


def chernoff(weights, thr):
    from scipy.optimize import minimize_scalar
    cm = weights.max()
    w = weights[weights > 1e-18*cm]
    f = lambda t: -t*thr - 0.5*np.sum(np.log1p(-2*t*w))
    res = minimize_scalar(f, bounds=(0.0, 0.4999/cm), method="bounded", options={"xatol": 1e-6/cm})
    return min(0.0, res.fun)  # log of the probability bound (convex in t)


def report(mr, L, j, massless=False):
    u = modes(L, j, 0.0 if massless else mr)
    if massless:
        u = u[u < 1 - 1e-15]   # drop the flat zero mode (noncompact, treated separately)
    c = u/(1-u*u)
    Sc, cm = c.sum(), c.max()
    N1 = 4*Q*Q*cm
    N2 = 1.9976*Sc
    v = (1+u*u)/(1-u*u)
    h3 = chernoff(c, R2)
    h4 = chernoff(c*v, R2)
    um = u.max()
    h2 = chernoff(c*(1-u*u), R2*(1-um)**2)
    ok = (h3 <= math.log(ETA)) and (h4 <= math.log(ETAP)) and (h2 <= math.log(ETA1))
    nec = (N1 <= LOGC) and (N2 <= LOGC)
    return dict(mr=mr, L=L, j=j, nmodes=u.size, Sc=Sc, cmax=cm, N1=N1, N2=N2,
                logP3=h3, logP4=h4, logP2=h2, necessary_ok=nec, ellipsoid_ok=ok)


if __name__ == "__main__":
    print(f"R^2={R2:.6e}  4R^2=log(129/128)={LOGC:.6e}  q_eta={Q:.4f}  log eta={math.log(ETA):.3f}")
    rows = []
    for mr in [4, 12, 16, 18, 20, 22, 24, 26, 30, 40]:
        for L in [16, 32, 64]:
            for j in [0, 3]:
                rows.append(report(mr, L, j))
    for r in rows:
        print("mr={mr:>3} L={L:>3} j={j} modes={nmodes:>8} Sc={Sc:.3e} cmax={cmax:.3e} N1={N1:.3e} N2={N2:.3e} "
              "lnP3={logP3:8.2f} lnP4={logP4:8.2f} lnP2={logP2:8.2f} nec={necessary_ok} ellip={ellipsoid_ok}".format(**r))
    print("massless control (flat zero mode removed):")
    for L in [16, 32, 64]:
        for j in [0, 3]:
            r = report(0, L, j, massless=True)
            print("L={L:>3} j={j} Sc={Sc:.4f} cmax={cmax:.4f} N1={N1:.3f} N2={N2:.4f} nec={necessary_ok}".format(**r))
    # thresholds on all four shapes at L=64 (fine mesh) by bisection
    def thr(pred, lo=5.0, hi=80.0, L=64):
        for _ in range(14):
            mid = 0.5*(lo+hi)
            if all(pred(report(mid, L, j)) for j in range(4)):
                hi = mid
            else:
                lo = mid
        return hi
    for L in [32, 64]:
        tn = thr(lambda r: r["necessary_ok"], L=L)
        te = thr(lambda r: r["ellipsoid_ok"], L=L)
        print(f"L={L}: all-shape necessary threshold m r ~ {tn:.2f}; ellipsoid H1-H4 threshold m r ~ {te:.2f}")
