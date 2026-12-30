"""Check the finite brackets by a separate sum on a sign ring.

The source averages three sites. Its reflected pair comes from
the two transfer eigenvalues. Sum over the arc containing the
source, including its ends, to evaluate the alternating updates.
This is a diagnostic for the identities, with no gauge fields.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod
from resource import RUSAGE_SELF, getrusage


def check(half, cut, same, opposite):
    size = 2*half
    p, q = same+opposite, same-opposite
    norm = p**size + q**size

    def corr(d):
        return F(p**d*q**(size-d) + q**d*p**(size-d), norm)

    marks = (-1, 0, 0, 1)
    pair = sum(corr(2*cut+j-i) for i in marks for j in marks)/16
    origin = half-cut
    mass = {}
    for z in product((-1, 1), repeat=half+1):
        other = F(p**half + z[0]*z[-1]*q**half, 2)
        path = prod(same if a == b else opposite for a, b in zip(z, z[1:]))
        mass[z] = path*other/norm
    assert sum(mass.values()) == 1

    def update(f, n, flat=False):
        num, den = defaultdict(F), defaultdict(F)
        take = [i for i in range(half+1)
                if i in (0, half) or (i-origin-n) % 2 == 0]
        keys = {z: tuple(z[i] for i in take) for z in mass}
        for z, key in keys.items():
            w = 1 if flat else mass[z]
            num[key] += w*f[z]
            den[key] += w
        return {z: num[key]/den[key] for z, key in keys.items()}

    def square(f):
        return sum(mass[z]*f[z]**2 for z in mass)

    d = F(min(same, opposite), max(same, opposite))**size
    f = {z: F(sum(z[origin+i] for i in marks), 4) for z in mass}
    f = update(f, 0)
    for n in range(10):
        v = update(f, n+1, flat=True)
        g = update(f, n+1)
        width = square({z: f[z]-v[z] for z in mass})
        top = square(f)
        assert top-width <= pair <= square(g)
        assert d*width <= top-square(g)
        if n == 0:
            start = top-pair
        assert d*width <= (1-d)**n*start
        assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000
        f = g
    print(half, cut, same, opposite, pair, top-pair, width)


if __name__ == "__main__":
    for h, a in ((6, 3), (7, 3), (8, 4), (9, 6)):
        for x, y in ((1, 1), (2, 1), (8, 1), (1, 3)):
            check(h, a, x, y)
