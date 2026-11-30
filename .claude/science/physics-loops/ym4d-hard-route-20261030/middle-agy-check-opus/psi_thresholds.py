"""Largest integer beta at which the exact upper bound of psi_cap_independent
certifies (a) 1 - Psi^14 > 1/64 (agy's cell test) and (b) 1 - Psi > 1/256
(the k = 1 term of row 1860's budget B with weight 4 per mark). Bisection
uses Part 1(a) monotonicity in beta; every reported point is an exact check."""
from fractions import Fraction as F
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from psi_cap_independent import psi_upper

def certified(beta, s, test):
    for t in (F(4), F(3), F(5), F(6)):
        try:
            P = psi_upper(beta, s, t)
        except AssertionError:
            continue
        if test(P):
            return True
    return False

def largest(s, test, hi):
    lo = 1
    assert certified(lo, s, test)
    while certified(hi, s, test):
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if certified(mid, s, test):
            lo = mid
        else:
            hi = mid
    return lo

cell = lambda P: 1 - P ** 14 > F(1, 64)
plaq = lambda P: 1 - P > F(1, 256)
for s in (F(1, 64), F(1, 40), F(1, 16)):
    bc = largest(s, cell, 1000)
    bp = largest(s, plaq, 100)
    print(f"s={s}: cell test certified up to beta={bc} (= {bc*s*s:.3f}/s^2); "
          f"plaquette 1/256 test up to beta={bp} (= {bp*s*s:.3f}/s^2); CURV-L Gaussian price 25/s^2 = {25/s/s}")
