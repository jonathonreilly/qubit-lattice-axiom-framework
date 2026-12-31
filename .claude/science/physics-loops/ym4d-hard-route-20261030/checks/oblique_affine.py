"""Check the coefficient bound on noisy readings of a reversible chain.

At a site there is a spin x and K independent mean-zero signs e_j.
The sensors are y_j=1+s*x+e_j. Enumerate all wall configurations,
use a backward recursion for the earlier spin, and a forward one
for the future sensors. No gauge field or Wilson rate is assumed.
"""
from fractions import Fraction as F
from itertools import product
from resource import RUSAGE_SELF, getrusage


def check(k, s, r):
    states = list(product((-1, 1), repeat=k+1))
    n = len(states)
    y = {x: [1+s*x[0]+e for e in x[1:]] for x in states}

    def propagate(f, steps):
        for _ in range(steps):
            pos = sum(f[x] for x in states if x[0] > 0)
            neg = sum(f[x] for x in states if x[0] < 0)
            f = {x: ((1+x[0]*r)*pos+(1-x[0]*r)*neg)/n for x in states}
        return f

    def inner(f, g):
        return F(sum(f[x]*g[x] for x in states), n)

    spin = {x: x[0] for x in states}
    a, b = propagate(spin, 4), propagate(spin, 6)
    delta = {x: a[x]-b[x] for x in states}
    trace = 0
    for j in range(k):
        z = {x: y[x][j]-1 for x in states}
        trace += inner(z, propagate(z, 4))+inner(z, propagate(z, 6))
    assert trace == k*s*s*(r**4+r**6)
    readings = []
    for coeff in ([1]*k, [(-1)**j*(j+1) for j in range(k)], [0]*k):
        for d in (0, 1):
            g = {x: sum(t*v for t, v in zip(coeff, y[x]))-sum(coeff)+d for x in states}
            p = inner(g, g)
            assert p >= sum(t*t for t in coeff)
            q = inner(g, delta)**2/p if p else F(0)
            assert q <= 2*trace*inner(spin, a)
            readings.append(q)
    assert max(readings) == readings[0] == inner(delta, delta)*k*s*s/(1+k*s*s)
    assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000
    print(k, s, r, n, trace, readings[0]/inner(delta, delta))


if __name__ == "__main__":
    for size in (1, 2, 4, 8):
        for strength in (F(1, 2), F(1, 8)):
            for rate in (F(2, 3), F(3, 4)):
                check(size, strength, rate)
