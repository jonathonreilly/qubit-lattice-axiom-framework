"""Decorated line transfer and local concentration checks for rare12."""
from fractions import Fraction as F
from itertools import product
from math import exp, hypot, isclose, sqrt


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


# Assign decoration weights to the departure vertex to stay rational.
for q in (F(1, 2), F(3, 4), F(1)):
    w = [1, q, 1]
    k = [[1+q, (1+q)*q**16], [q**16, 1]]
    power = [[1, 0], [0, 1]]
    for length in range(1, 7):
        power = mul(power, k)
        totals = [0, 0]
        for word in product(range(3), repeat=length):
            weight = 1
            for x, y in zip(word, word[1:] + word[:1]):
                weight *= w[x] * (q**16 if (x == 2) != (y == 2) else 1)
            totals[int(word[0] == 2)] += weight
        assert totals == [power[0][0], power[1][1]]


def spectrum(q):
    b = q**16 * sqrt(1+q)
    delta = hypot(q/2, b)
    top = 1+q/2+delta
    return (1+q/2-delta)/top, b*b/((q/2+delta)**2+b*b)


for n in (8, 32, 128, 512):
    lo, hi = 0., 1.
    for _ in range(60):
        mid = (lo+hi)/2
        if spectrum(mid)[0] > exp(-1/n):
            lo = mid
        else:
            hi = mid
    r, p = spectrum(mid)
    assert isclose(r**n, exp(-1), rel_tol=1e-11)
    assert 0 < p <= (1+1e-14)*mid**30*(1+mid)
    transition = [[1-(1-r)*p, (1-r)*p], [(1-r)*(1-p), r+(1-r)*p]]
    f = [-sqrt(p/(1-p)), sqrt((1-p)/p)]
    for row, value in zip(transition, f):
        assert isclose(sum(a*b for a, b in zip(row, f)), r*value, rel_tol=1e-12)
    assert isclose((1-p)*abs(f[0])+p*abs(f[1]), 2*sqrt(p*(1-p)))
print("Decorated cycles, singleton eigenfunction and rare weight passed")
