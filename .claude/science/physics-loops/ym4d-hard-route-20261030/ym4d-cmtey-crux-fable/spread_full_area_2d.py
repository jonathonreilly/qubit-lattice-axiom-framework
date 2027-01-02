#!/usr/bin/env python3
"""Guide (floating point, mpmath 220 digits; NOT a proof step) for the ARGUED remark after Lemma 3.7 of
cmtey-crux-fable.md: in two dimensions, a spread of the centre twist over all A plaquettes (constants in the tree-gauge
plaquette variables) would give  F_v <= beta * xbar * A * (1 - cos(pi/A)).
The script tests this inequality against the exact two-dimensional model and prints the smallest ratio bound/exact."""
import mpmath as mp
from falsifier_2d import exact

mp.mp.dps = 220
worst = None
viol = 0
n = 0
print("A  beta  F_v(exact)  bound  ratio")
for A in (4, 9, 16, 36, 100):
    for beta in (0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 1024):
        zv, xbar = exact(A, beta)
        fv = -mp.log(zv)
        bound = mp.mpf(beta) * xbar * A * (1 - mp.cos(mp.pi / A))
        n += 1
        if fv > bound:
            viol += 1
        ratio = bound / fv
        if worst is None or ratio < worst[0]:
            worst = (ratio, A, beta)
        print(f"{A:4d} {beta:7.2f}  {mp.nstr(fv, 8):>14s}  {mp.nstr(bound, 8):>12s}  {mp.nstr(ratio, 6)}")
print("points:", n, " violations:", viol, " smallest ratio bound/exact:", mp.nstr(worst[0], 6), "at (A, beta) =", worst[1:])
