"""Check both signs and the gain from overlapping vs separated moves.

Enumerate open binary Markov chains. Form predictions by grouping
full paths by suffix. At each interior time resample one coordinate
conditional on all others. Two chains use alternating coordinates.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from resource import RUSAGE_SELF, getrusage


def check(n, d, r):
    weights = {}
    size = (n+2)*d
    for x in product((-1, 1), repeat=size):
        w = 1
        for i in range(d, size):
            w *= r.denominator + r.numerator*x[i]*x[i-d]
        weights[x] = w
    total = sum(weights.values())

    def project(f, drop):
        num, den = defaultdict(int), defaultdict(int)
        for x, w in weights.items():
            den[drop(x)] += w
            num[drop(x)] += w*f[x]
        return {x: F(num[drop(x)], den[drop(x)]) for x in weights}

    def norm(f):
        return sum(weights[x]*val**2 for x, val in f.items())/total

    mark = {x: sum(x[:d]) for x in weights}
    fields = [project(mark, lambda x: x[i*d:]) for i in range(n+2)]
    powers = [norm(f) for f in fields]
    assert powers == [d*r**(2*i) for i in range(n+2)]
    v = []
    for i in range(n):
        j = (i+1)*d + i % d
        f = fields[i+1]
        g = project(f, lambda x: x[:j]+x[j+1:])
        v.append({x: (f[x]-g[x])/r**i for x in weights})
    y = {x: sum((-r)**(-i)*(fields[i][x]-fields[i+1][x]) for i in range(n+1))
         for x in weights}
    a = {x: sum((-1)**(i+1)*v[i][x] for i in range(n)) for x in weights}
    b = {x: sum(h[x] for h in v) for x in weights}
    gain = sum(map(norm, v))
    price = norm(y)
    mixed = sum(weights[x]*a[x]*y[x] for x in weights)/total
    assert norm(a)+norm(b) == 2*gain and mixed == (1+1/r)*gain
    assert price == (n+1)*d*(1-r**2)
    assert gain == n*r**2*(1-r**2)/(1+r**2)
    assert 4*gain**2 < price*(2*gain-norm(b))
    if d == 2:
        assert norm(b) == gain and 4*gain < price
    if d == 1 and n >= 4 and r > F(9, 10):
        assert norm(b) < gain and 4*gain > price
    print(n, d, r, len(weights), gain, norm(b), price)
    assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000


if __name__ == "__main__":
    for rate in (F(2, 3), F(15, 16)):
        for dim in (1, 2):
            for planes in (1, 3, 4):
                check(planes, dim, rate)
