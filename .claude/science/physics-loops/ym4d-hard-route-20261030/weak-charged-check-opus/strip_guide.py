"""GUIDE: smallest singular value of the tree saddle S(k) on complex strips.
Tests the claims of row 1883: holomorphy for |Im k_j| < arcosh(19/8), the
sharp pole at k_perp = 0, k_j = pi + i t_*, and ||X|| < 7.8e6 on
|Im k_j| = log(17/4). Floats only."""
import math, sys, time
import numpy as np
from common_float import load, mats

S = load(sys.argv[1])
rng = np.random.default_rng(20261129)
ts, to = math.acosh(19/8), math.log(17/4)

def xnorm(k):
    s = np.linalg.svd(mats(S, k, ("S",))["S"], compute_uv=False)
    return 1/s[-1], s[0]

t0 = time.time()
# 1. pole scan at k_perp = 0, Re k_j = pi
for j in range(4):
    line = []
    for t in (0.0, 1.0, 1.4, to, 1.5, ts - 1e-4, ts, ts + 0.01):
        k = np.zeros(4, complex); k[j] = math.pi + 1j*t
        line.append(f"{t:.4f}:{xnorm(k)[0]:.3g}")
    print(f"axis {j} k_perp=0 Re k_j=pi, ||X|| at t:", " ".join(line))
# 2. contour sup on |Im k_j| = t_o and log 4, random + targeted points
for tt, name in ((to, "t_o=log(17/4)"), (math.log(4), "log 4")):
    worst = (0, None)
    for j in range(4):
        pts = []
        for _ in range(250):
            k = rng.uniform(-math.pi, math.pi, 4).astype(complex)
            pts.append(k)
        for re in np.linspace(-math.pi, math.pi, 25):
            k = np.zeros(4, complex); k[j] = re; pts.append(k)
            k = rng.uniform(-0.05, 0.05, 4).astype(complex); k[j] = re; pts.append(k)
        for k in pts:
            for sgn in (1, -1):
                kk = k.copy(); kk[j] = kk[j].real + 1j*sgn*tt
                v, smax = xnorm(kk)
                if v > worst[0]:
                    worst = (v, np.round(kk, 3), smax)
    print(f"max ||X|| sampled on |Im k_j| = {name}: {worst[0]:.4g} at {worst[1]}, ||S||={worst[2]:.3g}")
# 3. interior of the t_* strip: smallest singular value
mn = (1e9, None)
for _ in range(1500):
    j = rng.integers(4)
    k = rng.uniform(-math.pi, math.pi, 4).astype(complex)
    if rng.random() < 0.3:
        k[[i for i in range(4) if i != j]] *= 0.02
    k[j] = k[j].real + 1j*rng.uniform(-ts, ts)*0.999
    s = np.linalg.svd(mats(S, k, ("S",))["S"], compute_uv=False)[-1]
    if s < mn[0]:
        mn = (s, np.round(k, 3))
print(f"min sigma_min(S) over 1500 points with |Im k_j| < 0.999 t_*: {mn[0]:.3g} at {mn[1]}")
# 4. real torus sup (row 1868 bound 2^30)
worst = 0
for _ in range(1500):
    k = rng.uniform(-math.pi, math.pi, 4)
    if rng.random() < 0.3:
        k *= 0.01
    worst = max(worst, xnorm(k.astype(complex))[0])
print(f"max ||X|| sampled on the real torus: {worst:.4g}")
print(f"seconds {time.time()-t0:.1f}")
