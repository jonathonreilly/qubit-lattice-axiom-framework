"""Float guide: bulk C_3, C_9 and b_1(U(1)) from the reduced trace, which
trace_check.py matched per k to a direct path-enumeration computation.
Midpoint grid of L points per axis on (-pi, pi]^4, reduced by the axis
permutation and reflection symmetry of the 12-pair total.  Also scans the
per-k bounds used in (5)-(7).
Usage: python3 bulk.py L [brute_L]
"""
import itertools as it
import math
import sys
from collections import Counter
import numpy as np
from trace_check import note_formulas, brute, stage_coeffs, d, AX


def orbits(L):
    half = [(-np.pi + (l + 0.5) * 2 * np.pi / L) for l in range(L) if (-np.pi + (l + 0.5) * 2 * np.pi / L) > 0]
    for combo in it.combinations_with_replacement(range(len(half)), d):
        mult = math.factorial(d)
        for c in Counter(combo).values():
            mult //= math.factorial(c)
        yield np.array([half[c] for c in combo]), mult * 2 ** d


def main():
    L = int(sys.argv[1])
    rho = {3: {1: 1 / 9}, 9: {3: 1 / 9, 1: 1 / 729}}
    tot = {(3, 1): 0.0, (9, 3): 0.0, (9, 1): 0.0}
    bounds = dict(smin=0.0, smax=-1.0, s3min=0.0, imax=0.0, imin=1e9, Dr={})
    npts = 0
    for k, m in orbits(L):
        npts += m
        for N in (3, 9):
            r = note_formulas(k, N)
            for n, rr in r.items():
                t12 = rr['straight'].sum() + rr['internal']
                tot[(N, n)] += m * t12
                off = ~np.eye(d, dtype=bool)
                sr = rr['sratio'][off]
                if N == 3:
                    bounds['s3min'] = min(bounds['s3min'], sr.min())
                else:
                    bounds['smin'] = min(bounds['smin'], sr.min())
                bounds['smax'] = max(bounds['smax'], sr.max())
                bounds['imax'] = max(bounds['imax'], rr['iratio'].max())
                bounds['imin'] = min(bounds['imin'], rr['iratio'].min())
                key = (N, n)
                bounds['Dr'][key] = min(bounds['Dr'].get(key, 1e9), (rr['D'] / rr['Dst']).min())
    assert npts == L ** d
    # integral of 12-pair total / 6 = integral of the two active pairs
    I = {key: val / L ** d / 6 for key, val in tot.items()}
    C3 = rho[3][1] * I[(3, 1)]
    C9 = rho[9][3] * I[(9, 3)] + rho[9][1] * I[(9, 1)]
    T3 = (1 - 3 ** -4) / 4
    T9 = (1 - 9 ** -4) / 4
    b1 = T9 + C9 - T3 - C3
    print(f"L={L}: active-pair integrals {dict((k, round(v, 6)) for k, v in I.items())}")
    print(f"C_3={C3:.10f} (claimed [-65/1296,0]=[{-65/1296:.6f},0])")
    print(f"C_9={C9:.10f} (claimed [{-(82/81)*(37/648):.6f},0]); outer part {rho[9][3]*I[(9,3)]:.6f}, inner {rho[9][1]*I[(9,1)]:.2e}")
    print(f"b_0(U1)=T3+C3={T3 + C3:.10f}  b_1(U1)={b1:.10f}  claimed [{-5748/104976:.6f},{5585/104976:.6f}]")
    print("bounds: straight ratio N=3 min", bounds['s3min'], "(claim >= -1/8); N=9 min", bounds['smin'],
          "(claim >= -1/6); max", bounds['smax'], "(claim <= 0)")
    print("internal ratio max", bounds['imax'], "(claim <= 57/16 =", 57 / 16, "); min", bounds['imin'])
    print("D/D_* min per stage", bounds['Dr'], "(claim >=3; >=9 for N=9 inner)")
    if len(sys.argv) > 2:
        Lb = int(sys.argv[2])
        C = stage_coeffs()
        tb = {}
        for k, m in orbits(Lb):
            for N in (3, 9):
                out, *_ = brute(k, N, C)
                for n, o in out.items():
                    tb[(N, n)] = tb.get((N, n), 0) + m * sum(o['tau'][a, b] for a, b in it.permutations(AX, 2)).real
        print(f"brute L={Lb}:", {key: round(v / Lb ** d / 6, 6) for key, v in tb.items()})


if __name__ == '__main__':
    main()
