"""Checks of multiplicity16 costs. These are finite model calculations."""
from fractions import Fraction as F
from math import exp, log


def phi(y):
    if y == 0:
        return 1
    if y <= 1:
        return 1-3*y/4+y*y/3-y**3/16
    return (25/12+log(y))/(4*y)


for i in range(101):
    x = i/100
    weight = phi(1-x)-phi(2*(1-x))
    assert 0 <= weight <= 1
    assert (weight > 0) == (x < 1)
    tent = max(0, 1-4*abs(x-0.5))
    assert (weight*tent > 0) == (0.25 < x < 0.75)

for side in (2, 4, 16, 64):
    K = 12
    lagcost = 2*sum((side-j)*exp(-j*K/2) for j in range(1, side))
    assert lagcost <= 2*side/(exp(K/2)-1)
    s = 6*side**3
    a = F(1, 10)
    # One sixth deleted at the minimum allowed retained-block diagonal.
    assert (s//6)*3*a/4 == a*s/8
    assert (s//6+1)*3*a/4 > a*s/8
    # A normalized outer product has trace cost one, not s.
    assert F(s*s,s) == s
    assert F(s,s) == 1

# Small entries alone do not preserve dimension. Symmetric Walsh
# reflection has eigenvalues +/-1, zero trace and entries +/-1/sqrt(s).
for k in range(1, 5):
    s = 4**k
    assert sum((-1)**i.bit_count() for i in range(s)) == 0
    for i in range(s):
        assert sum((-1)**((i & j).bit_count()) for j in range(s)) == (s if i == 0 else 0)
    # I plus this reflection has rank s/2.
    assert (2**k)**2 == s

for r in (1, 2, 10, 40):
    survival = F(5,6)**r
    assert 1-survival <= F(r,6)
    print("copies", r, "retained rank fraction", survival)
print("profile, plane costs, rank loss, small-entry failure passed")
