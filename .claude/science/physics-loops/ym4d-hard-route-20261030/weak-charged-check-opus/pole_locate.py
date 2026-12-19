"""GUIDE: locate the first pole t(k_perp) along k_j = pi + i t (golden search
on log sigma_min), for several transverse momenta; also the sup of ||X|| on
the t_o line over a transverse grid."""
import itertools, math, sys
import numpy as np
from common_float import load, mats
S = load(sys.argv[1])
ts, to = math.acosh(19/8), math.log(17/4)
def smin(k):
    return np.linalg.svd(mats(S, k, ("S",))["S"], compute_uv=False)[-1]
def at(j, kp, x, t):
    k = np.zeros(4, complex)
    for i, v in zip([i for i in range(4) if i != j], kp):
        k[i] = v
    k[j] = x + 1j*t
    return k
j = 0
for kp in [(0,0,0), (math.pi,0,0), (math.pi,math.pi,0), (math.pi,)*3, (math.pi/2,0,0), (2.356,0,0), (0.3,0,0)]:
    ts_grid = np.linspace(1.40, 1.60, 401)
    s = [smin(at(j, kp, math.pi, t)) for t in ts_grid]
    i = int(np.argmin(s))
    lo, hi = ts_grid[max(i-1,0)], ts_grid[min(i+1,400)]
    for _ in range(40):
        a, b = lo + (hi-lo)*0.382, lo + (hi-lo)*0.618
        if smin(at(j,kp,math.pi,a)) < smin(at(j,kp,math.pi,b)): hi = b
        else: lo = a
    tm = (lo+hi)/2
    print(f"k_perp={np.round(kp,3)}: min sigma_min {smin(at(j,kp,math.pi,tm)):.3g} at t={tm:.6f} (t_*={ts:.6f}); ||X|| at t_o {1/smin(at(j,kp,math.pi,to)):.4g}")
# sup on t_o line over transverse grid and Re k_j
vals = np.linspace(0, math.pi, 9)
best = (0, None)
for kp in itertools.product(vals, repeat=3):
    for x in np.linspace(0, math.pi, 9):
        v = 1/smin(at(j, kp, x, to))
        if v > best[0]:
            best = (v, (np.round(kp,3), round(x,3)))
print("sup ||X|| on t_o line over 9^4 grid (axis 0):", best)
