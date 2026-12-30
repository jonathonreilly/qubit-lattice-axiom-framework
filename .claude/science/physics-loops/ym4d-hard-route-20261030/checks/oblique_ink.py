"""Sum over closed hidden paths, using integer label histograms.

This checks the bounded ring control, including the eighth difference
with the returning path. It has no Yang-Mills interactions.
"""
from fractions import Fraction
from itertools import product
from math import prod
from resource import RUSAGE_SELF, getrusage


def convolve(edges):
    counts = [1]
    for triple in edges:
        new = [0]*(len(counts)+2)
        for i, value in enumerate(counts):
            for k, multiplicity in enumerate(triple):
                new[i+k] += multiplicity*value
        counts = new
    return counts


def check(p, q, n):
    # Integers after a common factor 32q at each site.
    a, b = q+p, q-p
    table = {
        (0, 0): (5*a-4*b, 6*a, 5*a+4*b),
        (1, 1): (5*a+4*b, 6*a, 5*a-4*b),
        (0, 1): (3*b, 10*b, 3*b),
        (1, 0): (3*b, 10*b, 3*b),
    }
    hist = [0]*(2*n+1)
    pair = [0]*n
    for path in product(range(2), repeat=n):
        edges = [table[x, y] for x, y in zip(path, path[1:]+path[:1])]
        for k, count in enumerate(convolve(edges)):
            hist[k] += count
        sizes = list(map(sum, edges))
        first = [right-left for left, _, right in edges]
        for t in range(1, n):
            pair[t] += first[0]*first[t]*prod(sizes[1:t])*prod(sizes[t+1:])
        assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000

    law = convolve([(5, 6, 5)]*n)
    total = sum(hist)
    assert total > 0 and all(x*sum(law) == total*y for x, y in zip(hist, law))
    r = Fraction(p, q)
    c = ((1-r)/4)**2/(1+r**n)
    for t in range(1, n):
        assert Fraction(pair[t], total) == c*(r**(t-1)+r**(n-t-1))
    fine = [Fraction(x, total) for x in pair[1:]]
    for _ in range(8):
        fine = [x-y for x, y in zip(fine, fine[1:])]
    for j, value in enumerate(fine):
        assert value == c*(1-r)**8*(r**j+r**(n-j-10))
    print(p, q, n, 2**n, len(hist), len(fine))


if __name__ == "__main__":
    for fraction in ((1, 2), (2, 3), (9, 10), (1, 1)):
        for size in (4, 6, 8, 10, 12):
            check(*fraction, size)
