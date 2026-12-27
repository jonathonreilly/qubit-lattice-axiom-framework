"""Exact controls for CF229. Run python3 common229.py. No Wilson sampling."""
from fractions import Fraction as F
from itertools import product
from math import prod

rho, k = F(4, 23), F(1, 100)
a = rho ** 2
assert 2*a / (1-a*a) < F(1, 16)
assert a + (2*a+k)/7 < F(1, 24)
assert (2*a+k)*15/7 < 1+a
assert 1-18*F(1, 24) == F(1, 4)
assert 1-18*2*F(1, 6)**2 == 0  # no margin if both costs are paid in full

# Exactly one innovation in a normalized tensor product of Hermites.
# The generating polynomial for the count has one binomial factor per axis.
count = 0
for r in [(rho, rho, rho), (rho, -rho, F(0)), (rho, F(1, 10), F(1, 12))]:
    for d in product(range(6), repeat=3):
        if sum(d) < 2:
            continue
        p = [F(1)]
        for n, c in zip(d, r):
            for _ in range(n):
                p = [x*c*c + y*(1-c*c) for x, y in zip(p+[0], [0]+p)]
        assert p[0] == prod(c**(2*n) for c, n in zip(r, d))
        assert sum(p) == 1 and p[1]/(1-p[0]) < F(1, 16)
        count += 1
# For equal nonzero degree-two correlations, the variation does not vanish.
assert 2*a/(1+a) > 0
# Failure of a lower by the linear score norm alone on a flat periodic face.
for x, y in product(range(-2, 3), repeat=2):
    z = [x, y, -x, -y]
    diagonal = sum(v*v for v in z)
    mixed = sum(v*w for i, v in enumerate(z) for j, w in enumerate(z) if i != j)
    assert diagonal + mixed == 0
    assert diagonal > 0 or x == y == 0
print("CF229 constants, flat-face cancellation and Hermite cases:", count)
