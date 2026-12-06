"""Exact Schur-test bounds for the stencil vertices of rows 1880/1883.

For each slot, the Bloch entry is sum_t c_t exp(i k.t)/(DEN*div).
On real k each phase has modulus 1. On a one-coordinate strip
|Im k_j| <= log 4 a displacement of magnitude <= 1 costs at most 4.
The Schur test bounds the operator norm by max(max row sum, max col sum).
"""
import sys
from collections import defaultdict
from fractions import Fraction as F
sys.path.insert(0, sys.argv[1])
from stencil import DEN, build

n, st, length2 = build()
names = ("S", "A", "D", "E", "C", "N")
divs = (1, 3, 9, 54, 81, 81)
maxshift = max(max(abs(x) for x in t) for (t, i, j) in st)
print("matrix size", n, "entries", len(st), "max |displacement| per coordinate", maxshift)
for col, (name, dv) in enumerate(zip(names, divs)):
    for strip in (False, True):
        row = defaultdict(F)
        colsum = defaultdict(F)
        for (t, i, j), v in st.items():
            c = abs(v[col])
            if not c:
                continue
            # worst coordinate for the strip: any nonzero displacement costs 4
            fac = 4 if (strip and any(t)) else 1
            w = F(c * fac, DEN * dv)
            row[i] += w
            colsum[j] += w
        b = max(max(row.values()), max(colsum.values()))
        print(f"{name}: strip={strip} Schur bound {float(b):.4f}")
# S1, S2: t0*s and t0^2 s/2
for name, power, dv in (("S1", 1, 1), ("S2", 2, 2)):
    row = defaultdict(F); colsum = defaultdict(F)
    for (t, i, j), v in st.items():
        c = abs(v[0] * t[0]**power)
        if c:
            w = F(c * 4, DEN * dv)
            row[i] += w; colsum[j] += w
    print(f"{name}: strip=True Schur bound {float(max(max(row.values()), max(colsum.values()))):.4f}")
