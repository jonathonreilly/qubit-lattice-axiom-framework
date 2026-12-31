"""Enumerate whole rings for the four-state obstruction in ContrastLimit.

Compute each conditional mean from counts on the retained arc.
No transfer powers or grouped endpoint matrices are used.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from resource import RUSAGE_SELF, getrusage


def check(r, half, a, b):
    shift = b-a
    unit = 4*r.denominator
    mark = [1, 1, -1, -1]
    total = first = last = 0
    counts, sums = defaultdict(int), defaultdict(int)

    def step(x, y):
        contrast = 0 if x//2 != y//2 else (1 if x == y else -1)
        return r.denominator + 2*r.numerator*contrast

    weights = [[step(x, y) for y in range(4)] for x in range(4)]
    for ring in product(range(4), repeat=2*half):
        weight = 1
        for i, label in enumerate(ring):
            weight *= weights[ring[i-1]][label]
        total += weight
        first += weight*mark[ring[0]]*mark[ring[2*a]]
        last += weight*mark[ring[0]]*mark[ring[2*b]]
        arc = ring[b:half+a+1]
        counts[arc] += weight
        sums[arc] += weight*mark[ring[0]]

    kept = sum(F(sums[x]**2, counts[x]) for x in counts)
    assert F(total, unit**(2*half)) == 1 + 2*r**(2*half)
    assert first == last and F(last, unit**(2*half)) == 2*r**(2*half)
    assert kept/last == r**(2*shift)*(1-4*r**(2*half))/(1-4*r**(2*(half+shift)))
    assert 0 < kept < r**(2*shift)*last
    print(r, half, a, b, F(last, total), 1-kept/last)
    assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000


if __name__ == "__main__":
    for rate in (F(1, 4), F(2, 5)):
        for length, early, late in ((3, 1, 2), (4, 1, 2), (4, 1, 3), (5, 1, 2), (5, 2, 4)):
            check(rate, length, early, late)
