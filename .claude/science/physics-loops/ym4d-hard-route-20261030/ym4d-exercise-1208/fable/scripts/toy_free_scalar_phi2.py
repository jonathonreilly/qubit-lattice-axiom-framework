#!/usr/bin/env python3
"""
Step 3.3 toy (GUIDE only, floating point; decides nothing).

Phi_2(D) = 16 log Z(D^4) - log Z((2D)^4) for a free lattice scalar on the periodic
4-torus, action (1/2) sum_x [ sum_mu (phi(x+mu)-phi(x))^2 + m^2 phi(x)^2 ].
log Z(N^4) = -(1/2) sum_p log(m^2 + phat^2) + (N^4/2) log(2 pi); the last term cancels in Phi_2.
phat^2 = sum_mu 4 sin^2(pi n_mu / N).

Pre-registered reading (written before the first run; the run was at 2026-12-08 20:44 EST.
An earlier copy of this comment carried a mis-estimated clock time 20:55; only the time label was corrected, after the run):
 (a) Massless twin with the zero mode removed: "the wall bites at the level of the
     universal structure" if Phi_2' > 1/100 at every D in {4,6,8,12,16} and the values
     at D=8 and D=16 differ by less than 5 percent. Otherwise it does not bite.
 (b) Massive scalar: record the smallest m*D on the grid {1,2,...,14} with
     Phi_2 <= 1/100 at D = 8, 12, 16. No pass/fail; a guide number for one degree of freedom.
"""
import numpy as np, sys

def sum_log(N, m2, drop_zero=False):
    n = np.arange(N)
    s = 4.0*np.sin(np.pi*n/N)**2
    # build 4D sum in two 2D stages to bound memory
    s2 = (s[:,None] + s[None,:]).ravel()            # N^2
    tot = 0.0
    for a in s2:                                     # N^2 chunks of N^2
        v = a + s2 + m2
        if drop_zero and a == 0.0:
            v = v[1:] if (s2[0] == 0.0) else v
            if m2 == 0.0:
                tot += np.log(v).sum()
                continue
        tot += np.log(v).sum()
    return tot

def phi2(D, m2, drop_zero=False):
    lzD  = -0.5*sum_log(D,   m2, drop_zero)
    lz2D = -0.5*sum_log(2*D, m2, drop_zero)
    return 16.0*lzD - lz2D

if __name__ == "__main__":
    print("# (a) massless, zero mode removed: Phi_2'(D)")
    vals = {}
    for D in (4, 6, 8, 12, 16):
        v = phi2(D, 0.0, drop_zero=True)
        vals[D] = v
        print(f"D={D:3d}  Phi2'={v:.6f}")
    rel = abs(vals[16]-vals[8])/abs(vals[16])
    print(f"relative change D=8 -> D=16: {rel:.4f}")
    bites = all(v > 0.01 for v in vals.values()) and rel < 0.05
    print("READING (a):", "BITES (massless twin stays above 1/100, stable in D)" if bites else "does NOT bite by the pre-registered reading")
    print("# (b) massive scalar: Phi_2(D; m) at fixed m*D")
    for D in (8, 12, 16):
        first = None
        row = []
        for mD in range(1, 15):
            m = mD/float(D)
            v = phi2(D, m*m)
            row.append(f"{mD}:{v:.4g}")
            if first is None and v <= 0.01:
                first = mD
        print(f"D={D:3d}  first m*D with Phi2<=1/100: {first}   values: " + " ".join(row))
