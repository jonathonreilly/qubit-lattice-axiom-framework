"""Exact normalisation checks and the small-length series terms.  python3 -I norm_and_series.py"""
import sys, os
from fractions import Fraction as Q
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from block_rowsum import r_bracket
# S^3 moments of one coordinate: M_{2k}/M_{2k-2} = (2k-1)/(2k+2)
M = [Q(1)]
for k in range(1, 6):
    M.append(M[-1] * Q(2 * k - 1, 2 * k + 2))
assert M[1] == Q(1, 4) and M[5] == Q(21, 512)
print("S^3 moments M2, M10:", M[1], M[5])
lo, hi = r_bracket(Q(1), 14)
assert Q(6, 25) < lo <= hi < Q(245, 204)/5 + 1    # row 2120's bracket 6/25 < r(1); loose upper sanity
print("r(1) in [%.15f, %.15f]; width %.2e" % (float(lo), float(hi), float(hi - lo)))
assert 5 * lo > 1, "5 r(1) > 1 (row 2120)"
print("5 r(1) >", float(5 * lo), "; 1/r(1) <", float(1 / lo), "; 1/r + 5 r ~", float(1 / lo + 5 * lo))
# beta_* : 5 r = 1 between 0.822 and 0.8226 (row 2120)
a = r_bracket(Q(822, 1000)); b = r_bracket(Q(8226, 10000))
assert 5 * a[1] < 1 < 5 * b[0]
print("5 r(0.822) < 1 < 5 r(0.8226): Bethe point of the O(4) tree of degree 6 in (0.822, 0.8226)")
C0 = {6: 24, 8: 4, 10: 360, 12: 2808, 14: 22008, 16: 184724, 18: 1622976}
simple = {6: 24, 8: 0, 10: 360, 12: 192, 14: 6328, 16: 6624, 18: 125496}
allw = {6: 168, 8: 1428, 10: 29440, 12: 536620, 14: 10214792, 16: 201791412, 18: 4074316800}
print("cube check: 24 zero-mark 6-words at a node = 12 cubes x 2 directions; term 4 r^6 per cube (CITED rows 2109/2117)")
print("m | 4 C0_m r^m (upper) | ratio to previous | (C0_m)^(1/m) | (all_m)^(1/m) | simple^(1/m)")
prev = None
for m in sorted(C0):
    t = 4 * C0[m] * hi ** m
    print(m, "| %.4e | %s | %.3f | %.3f | %s" % (float(t), ("%.3f" % float(t / prev)) if prev else "-", C0[m] ** (1 / m),
          allw[m] ** (1 / m), ("%.3f" % (simple[m] ** (1 / m))) if simple[m] else "-"))
    prev = t
print("sum of the listed terms m=6..18: %.6e" % float(sum(4 * C0[m] * hi ** m for m in C0)))
