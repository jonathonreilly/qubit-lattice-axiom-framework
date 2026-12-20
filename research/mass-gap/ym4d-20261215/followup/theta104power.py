"""Finite arithmetic for TP104, without simulation."""
from fractions import Fraction as F
from math import sqrt, isclose


def expansion(c, bound, u, n=400):
    # Product of the two Taylor series in TP104, tested away from u=1.
    x = bound*u/(4+bound)
    y = bound*u/(c*c+bound)
    a = [1.]
    b = [1.]
    for j in range(1, n):
        a.append(a[-1]*x*(j-1.5)/j)
        b.append(b[-1]*y*(j-.5)/j)
    value = sum(sum(a[k]*b[j-k] for k in range(j+1)) for j in range(n))
    return value*sqrt((1+bound/4)/(c*c+bound))


for c in (1., .1, .001):
    for u in (0., .3, .7, .9):
        x = 64*(1-u)
        assert isclose(expansion(c, 64, u), sqrt((1+x/4)/(x+c*c)), rel_tol=1e-11)
print("Taylor factors and their product agree at 12 test arguments.")

# q is the lower cutoff, b >= c^-11.
assert 11 + F(1,2)-10 == F(3,2)
assert 11 - F(7,2) > 0
assert F(1,4)-F(1,10) == F(1,10)*F(3,2) == F(3,20)
assert F(3,20)*F(1,11)*F(1,3) == F(1,220)
assert F(1,3)*(1+F(1,88)) == F(89,264)
print("Exponents: q^(3/20), beta^(-1/220) when s >= beta^(89/264).")
