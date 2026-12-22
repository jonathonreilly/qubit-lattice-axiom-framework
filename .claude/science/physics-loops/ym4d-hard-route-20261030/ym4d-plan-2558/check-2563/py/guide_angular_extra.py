#!/usr/bin/env python3
"""Guide 3, supplementary run (written AFTER the first run of guide_angular.py).

Why. The coarse scan of part B found its largest value, 5.52 at beta = 1024,
at |a| = 0.9, |b| = 5, not at |a| = 1, and that row was still rising in beta.
Hand estimate (mine, ARGUED): for a = -alpha e0, b = gamma e0 the z-marginal
concentrates where |w| = max(1 - alpha, alpha/gamma), and R_lin tends to about
1/|w|.  The smallest such |w| is 1/(gamma + 1) at alpha = gamma/(gamma + 1),
so the largest limit should be about gamma + 1 = 6 at gamma = 5.

Direction and failure criterion, fixed before this run.
 ADVERSE to (J4) (one site, linear class) if, on the exteriors below
 (alpha from 0.75 to 1.0, gamma = 5), R_lin exceeds 50 at some beta <= 65536,
 or R_lin at beta = 65536 is more than twice its value at beta = 1024.
 Also printed: Galerkin values at alpha = 5/6 and 0.9 (same rule as part C).
A one-dimensional quadrature in r is used (the exterior is axially symmetric),
so that beta up to 65536 is resolved; it is cross-checked against the
two-dimensional routine of guide_angular.py at beta = 256.
"""
import numpy as np
from guide_angular import cgl, logZ, sigma2, rlin, galerkin


def rlin_axial(alpha, gamma, beta):
    r, wr = cgl(4000, 6, 1e-12, np.pi - 1e-12)
    wn2 = np.maximum(alpha ** 2 + 1 - 2 * alpha * np.cos(r), 1e-300)
    wn = np.sqrt(wn2)
    kap = beta * wn
    logd = beta * gamma * np.cos(r) + logZ(kap) + 2 * np.log(np.sin(r))
    logd -= logd.max()
    wgt = np.exp(logd) * wr
    wgt /= wgt.sum()
    s2 = sigma2(kap)
    out = []
    # v = e0: (v.w)^2 = (cos r - alpha)^2 ; v = e1: average over the direction of z: sin^2 r / 3
    for c2 in ((np.cos(r) - alpha) ** 2 / wn2, np.sin(r) ** 2 / (3 * wn2)):
        num = (wgt * s2 * (1 - c2)).sum()
        den = (wgt * ((1 - s2) * (1 - c2) + 3 * s2 * c2)).sum()
        out.append(beta * num / den)
    return out, float((wgt * wn).sum())


if __name__ == "__main__":
    gamma = 5.0
    # cross-check of the 1D routine against the 2D routine
    v2, _ = rlin(np.array([-0.9, 0.0]), np.array([gamma, 0.0]), 256)
    v1, _ = rlin_axial(0.9, gamma, 256)
    chk = max(abs(v1[0] - v2[0]), abs(v1[1] - v2[1]))
    print(f"code check, alpha=0.9, beta=256: 1D {v1[0]:.5f} {v1[1]:.5f}; 2D {v2[0]:.5f} {v2[1]:.5f}; max diff {chk:.2e}")
    betas = (64, 1024, 4096, 16384, 65536)
    print("alpha    " + "".join(f"beta={b:<8d}" for b in betas) + "mean|w| at 65536   max(1-alpha, alpha/gamma)")
    top = {b: 0.0 for b in betas}
    for alpha in (0.75, 0.8, 5 / 6, 0.85, 0.9, 0.95, 1.0):
        row = []
        for b in betas:
            vals, mw = rlin_axial(alpha, gamma, b)
            row.append(max(vals))
            top[b] = max(top[b], max(vals))
        print(f"{alpha:6.4f}   " + "".join(f"{v:<13.4f}" for v in row) + f"{mw:.5f}             {max(1-alpha, alpha/gamma):.5f}")
    print("largest by beta: " + ", ".join(f"{b}: {top[b]:.4f}" for b in betas))
    adverse = max(top.values()) > 50 or top[65536] > 2 * top[1024]
    void = chk > 1e-3
    print("Galerkin (zonal, l=1) at alpha = 5/6 and 0.9, gamma = 5:")
    gbest = {64: 0.0, 1024: 0.0}
    for alpha in (5 / 6, 0.9):
        for b in (64, 256, 1024):
            lz, l1, ez, e1 = galerkin(alpha, gamma, b)
            va, _ = rlin_axial(alpha, gamma, b)
            ok = abs(lz - va[0]) <= 0.02 * va[0] and abs(l1 - va[1]) <= 0.02 * va[1]
            void |= not ok
            if b in gbest:
                gbest[b] = max(gbest[b], ez, e1)
            print(f"   alpha={alpha:.4f} beta={b:5d}: linear {lz:.4f}/{l1:.4f} (1D: {va[0]:.4f}/{va[1]:.4f}); sup zonal {ez:.4f}; sup l=1 {e1:.4f}; {'ok' if ok else 'VOID'}")
    adverse |= gbest[1024] > 2 * gbest[64] and gbest[1024] > 50
    print("criterion: " + ("VOID" if void else ("ADVERSE" if adverse else "not adverse")))
