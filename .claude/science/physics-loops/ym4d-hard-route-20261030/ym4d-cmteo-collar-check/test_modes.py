import numpy as np
from modes import *
rng = np.random.default_rng(1)
worst = 0
for D in [8, 11, 16, 24, 33]:
    w = max(1, D // 8)
    for om in [0.05, 0.3, 1.1]:
        for (s, t) in [(0, 0), (0.1, 0.9), (0.5, 0.2), (0.97, 0.03), (0.33, 0.61)]:
            v0, v1, cv = per_mode(D, w, om, s, t)
            bv0, bv1, bcv, ex, used = brute(D, w, om, s, t)
            r = max(abs(v0 - bv0) / abs(bv0), abs(v1 - bv1) / abs(bv1), abs(cv - bcv) / (abs(bcv) + 1e-300), abs(ex - bcv) / (abs(ex) + 1e-300))
            worst = max(worst, r)
            assert used == sorted([(-w) % D, (1 + w) % D]), used
print("max rel discrepancy (collar vs brute; Cov(m0,m1) vs exact Cov):", worst)
# Cauchy-Schwarz and per-mode corner identity for the integrated covariance
from numpy.polynomial.legendre import leggauss
x, wt = leggauss(60); x = (x + 1) / 2; wt = wt / 2
for D, om in [(16, 0.4), (17, 0.25), (24, 0.9)]:
    w = D // 8; h = D // 2
    tot = 0
    for si, ws in zip(x, wt):
        for ti, wt_ in zip(x, wt):
            G = np.linalg.inv(chain_prec(D, om, si, ti))
            tot += ws * wt_ * 4 * (G[0, h] * G[1, (h + 1) % D] + G[0, (h + 1) % D] * G[1, h])
    print(D, om, "int Cov =", tot, " 2 log coth^2(D om/2)/... target 2*log coth(D om/2) =", 2 * np.log(1 / np.tanh(D * om / 2)))
