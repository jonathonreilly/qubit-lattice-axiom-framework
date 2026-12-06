"""GUIDE: search for the nearest complex pole of X in one coordinate.
For each varied axis j and a grid of real transverse momenta, scan
k_j = x + i t with x near pi or 0 and t up to t_*; record min sigma_min."""
import itertools, math, sys
import numpy as np
from common_float import load, mats
S = load(sys.argv[1])
ts, to = math.acosh(19/8), math.log(17/4)
vals = [0.0, math.pi/4, math.pi/2, 3*math.pi/4, math.pi]
def smin(k):
    return np.linalg.svd(mats(S, k, ("S",))["S"], compute_uv=False)[-1]
for j in (0, 1):
    res = []
    for kp in itertools.product(vals, repeat=3):
        for x in (math.pi, 0.0):
            for t in (to, ts*0.999):
                k = np.zeros(4, complex)
                others = [i for i in range(4) if i != j]
                for i, v in zip(others, kp):
                    k[i] = v
                k[j] = x + 1j*t
                res.append((1/smin(k), t, x, kp))
    res.sort(reverse=True)
    for r in res[:6]:
        print(f"axis {j}: ||X||={r[0]:.4g} at t={r[1]:.4f} Re k_j={r[2]:.3f} k_perp={np.round(r[3],3)}")
