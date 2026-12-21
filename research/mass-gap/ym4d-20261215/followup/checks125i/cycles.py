"""EX125i checks by exact enumeration and a separate count of matching labels."""

import sys
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

from cuts import budget, power


def direct(k, d):
    # Point masses 1,d^2 before normalization, with the first exterior pinned.
    size = d*d+2
    half = tv = prod_min = 0
    for rest in product(range(3), repeat=k-1):
        labels = (0,) + rest
        rotation = labels[1:]+labels[:1]
        for rows in product(range(3), repeat=k):
            p = [d if x == b else 1 for x, b in zip(rows, labels)]
            q = [d if x == b else 1 for x, b in zip(rows, rotation)]
            left, right = prod(p), prod(q)
            half += left*right
            tv += min(left, right)**2
            prod_min += prod(min(x, y)**2 for x, y in zip(p, q))
    den = size**k*3**(k-1)
    return tuple(F(x, den) for x in (half, tv, prod_min))


def edge_count(n, k, d):
    # For each label cycle count edges whose ends differ, by a polynomial trace.
    size = d*d+n-1
    # Trace of a matrix with diagonal 1 and off diagonal z.
    counts = [1]
    for _ in range(k):
        counts = [x+(n-1)*y for x, y in zip(counts+[0], [0]+counts)]
    signs = [1]
    for _ in range(k):
        signs = [x-y for x, y in zip(signs+[0], [0]+signs)]
    counts = [x+(n-1)*y for x, y in zip(counts, signs)]
    assert sum(counts) == n**k and counts[1] == 0
    # Under P each mismatched edge adds +1, -1, or 0 to log(P/Q)/(2 log d).
    tally = {0: 1}
    tv = 0
    for edges, weight in enumerate(counts):
        total = sum(hits*min(F(1), F(d)**(-2*t)) for t, hits in tally.items())
        tv += F(weight, n**k)*total/size**edges
        nxt = defaultdict(int)
        for t, hits in tally.items():
            nxt[t+1] += hits*d*d
            nxt[t-1] += hits
            nxt[t] += hits*(n-2)
        tally = nxt
    off = F(2*d+n-2, size)
    r = (1+(n-1)*off)/n
    half = r**k+(n-1)*((1-off)/n)**k
    m = F(n, size)
    w = (1+(n-1)*m*m)/n
    # Compute the minimum-kernel trace with matrix multiplication for small n.
    if n == 3:
        gram = [[(F(1) if i == h else m)/n for h in range(n)] for i in range(n)]
        floor = n*power(gram, k)[0][0]
    else:
        floor = ((1+(n-1)*m)/n)**k+(n-1)*((1-m)/n)**k
    assert w**(k-1) <= floor <= tv <= half <= r**(k-1)
    return half, tv, floor


if __name__ == "__main__":
    budget()
    for length, amplitude in product(range(2, 6), (2, 3, 7)):
        assert edge_count(3, length, amplitude) == direct(length, amplitude)
        budget()
    print("12 cyclic errors, affinities and minimum-kernel floors matched exactly")
    for length, exponent in product((2, 3, 8, 16), (8, 16, 32)):
        n = 2**exponent
        _, overlap, _ = edge_count(n, length, n)
        assert overlap >= F(1, n**(length-1))  # all exterior labels equal
        budget()
    print("12 exact cyclic bounds through 16 copies and 2^32 labels")
    print("nice, peak RSS bytes", budget(), file=sys.stderr)
