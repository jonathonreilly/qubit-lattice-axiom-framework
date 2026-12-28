"""Finite diagnostics for HM248, no sampling or physical inputs."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, prod, sqrt

# Four private faces determine four relative signs. The common face then
# has one forced sign. Relabel over the whole domain, including bad tuples.
for exterior in product((-1, 1), repeat=5):
    private = exterior[:4]
    common = exterior[4]
    reference = common * prod(private)
    actual = []
    renamed = []
    for x in product((-1, 1), repeat=4):
        y = tuple(a*b for a, b in zip(x, private))
        actual.append(sum(y) + common*prod(x))
        renamed.append(sum(x) + reference*prod(x))
        if min(y) == 1:
            assert common*prod(x) == reference
    assert sorted(actual) == sorted(renamed)
    assert sorted(renamed) != sorted(sum(x) - reference*prod(x)
                                     for x in product((-1, 1), repeat=4))

# Sign patterns on and off hyperplanes, including every lower-dimensional face.
for d in range(1, 5):
    for n in range(d, 12):
        direct = sum(comb(n,j)*sum(comb(n-j,i) for i in range(d-j+1))
                     for j in range(d+1))
        assert direct == sum(2**i*comb(n,i) for i in range(d+1))

# A uniform mixture of M disjoint atoms recovers the original uniform law.
# An individual affinity of 1/sqrt(M) alone proves no mixture bound.
for m in (4, 16, 100):
    p = [F(1, m)]*m
    mix = [sum(F(i == j, m) for j in range(m)) for i in range(m)]
    assert p == mix and sum(sqrt(a*b) for a,b in zip(p,mix)) > 0.9999
    assert sqrt(p[0]) <= 0.5
for m in (1000, 10000):
    for g in (1, 1/m):
        t = (m-16)/m
        p = (1+exp(-g*t))/2
        v = p*(1-p)
        assert abs(v-(1-exp(-2*g*t))/4) < 1e-15
        assert (v > .1) == (g == 1)
print("HM248 sign, arrangement, hidden mixture and rate checks passed")
