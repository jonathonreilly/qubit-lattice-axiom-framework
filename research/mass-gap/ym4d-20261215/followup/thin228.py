"""Finite diagnostics for TS228. Run with Python 3, no external packages."""
import math
from fractions import Fraction as Q

for l in (Q(0), Q(1,3), Q(99,100), Q(1)):
    for c in (Q(-1), Q(-1,5), Q(0), Q(9,10), Q(999,1000)):
        d = 1 - 2*l*c+l*l
        diff = (c-l)/d + 1/(1+l)
        assert diff == (1-l)*(1+c)/((1+l)*d) >= 0
# A full-cell shift uses lambda^(k-1), not lambda^k.
l, c = Q(1,2), Q(1,3)
assert (c-l)/(1-2*l*c+l*l) != l*(c-l)/(1-2*l*c+l*l)
# The logarithm in the scalar sheet example already appears on the central
# tangential square. Integrate the transverse upper and lower envelopes.
for mass in (0, 1):
    vals = []
    for m in (64, 1024, 16384):
        n = 2048
        def density(p, a):
            z = (mass/m)**2 + 8*math.sin(a/2)**2 + 4*math.sin(p/2)**2
            return 1/math.sqrt(z*(4+z))
        def integral(lo, hi, a):
            step = math.log(hi/lo)/n
            grid = (lo*math.exp((j+.5)*step) for j in range(n))
            return step*sum(p*density(p,a) for p in grid)
        lower, upper = [integral(1/m,1,a) for a in (1/m,0)]
        band = integral(1/m,2/m,1/m)
        assert .25*math.log(m) < lower <= upper < .7*math.log(m)
        assert .1 < band < .5
        vals.append(round(band/upper,6))
    assert vals[0] > vals[1] > vals[2]
    print("physical mass",mass,"central band / upper envelope",vals)
