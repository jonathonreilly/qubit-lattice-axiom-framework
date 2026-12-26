"""Depth-eight comparison with row 2138. Run with python3 -I -B recount.py."""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial
from pathlib import Path
from resource import RUSAGE_SELF, getrusage
from sys import platform


RSS_LIMIT = 2 * 1024**(3 if platform == 'darwin' else 2)


def moments_and_field(a):
    def moment(j):
        return Q(comb(2 * j, j), (j + 1) * 4**j)

    assert moment(1) == Q(1, 4) and moment(5) == Q(21, 512)
    assert Q(4, 6) * moment(1) == Q(1, 6)
    # H and H' from the Haar integral. The tails are bounded termwise
    # by the corresponding exponential tails, whose ratios are below 1/2.
    assert 0 < a <= 6
    h = sum(moment(j) * a**(2*j) / factorial(2*j) for j in range(21))
    hp = sum(moment(j+1) * a**(2*j+1) / factorial(2*j+1) for j in range(20))
    tail_h = 2 * a**42 / factorial(42)
    tail_hp = 2 * a**41 / factorial(41)
    return hp / (h + tail_h), (hp + tail_hp) / h


def shift(z, axis, amount):
    return z[:axis] + (z[axis] + amount,) + z[axis+1:]


def ends(link):
    z, i = link
    return z, shift(z, i, 1)


def colour(link):
    # At the even endpoint the direction enters only as the final XOR.
    z, i = link
    even = shift(z, i, 1) if sum(z) % 2 else z
    parity_sum = 0
    for j, x in enumerate(even):
        if x % 2:
            parity_sum ^= j
    return i ^ (0, 2, 3, 1)[parity_sum]


@lru_cache(maxsize=None)
def adjacent(link):
    z, i = link
    neighbours = []
    for v in ends(link):
        j = i ^ (2 if sum(v) % 2 else 1)
        neighbours.extend([(v, j), (shift(v, j, -1), j)])
    side = i ^ 3
    neighbours.extend((shift(z, side, sign), i) for sign in (-1, 1))
    edges = []
    for other in neighbours:
        points = ends(link) + ends(other)
        base = tuple(map(min, zip(*points)))
        high = tuple(map(max, zip(*points)))
        a, b = [j for j in range(4) if base[j] != high[j]]
        square = [(base, a), (base, b), (shift(base, a, 1), b), (shift(base, b, 1), a)]
        ordered = sorted(square, key=colour)
        assert [colour(l) for l in ordered] == [0, 1, 2, 3]
        assert {link, other} == set(ordered[:2])
        edges.append((other, ordered[2], ordered[3]))
    assert len(set(neighbours)) == 6
    return edges


def recount(direction):
    # Use compact link IDs along each prefix and count tuples at the leaf.
    # One depth-eight traversal also accounts for all shorter walks.
    ids = {}

    def number(link):
        if link not in ids:
            ids[link] = len(ids)
        return ids[link]

    @lru_cache(maxsize=None)
    def choices(link):
        return [(other, number(other), number(a), number(b)) for other, a, b in adjacent(link)]

    hist = Counter()
    root = ((0, 0, 0, 0), direction)

    def visit(link, sites, side2, side3, product):
        depth = len(side2)
        if depth == 4 and getrusage(RUSAGE_SELF).ru_maxrss > RSS_LIMIT:
            raise MemoryError('two GiB resident memory limit')
        if depth:
            d2 = sum(1 for value in set(side2) if side2.count(value) == 1)
            d3 = sum(1 for value in set(side3) if side3.count(value) == 1)
            hist[depth, max(d2, d3), product] += 1
        if depth < 8:
            denominator = product * (1 + sites.count(sites[-1]))
            for other, end, a, b in choices(link):
                visit(other, sites + (end,), side2 + (a,), side3 + (b,), denominator)

    visit(root, (number(root),), (), (), 1)
    assert hist[1, 1, 2] == 6 and hist[2, 0, 4] == 6 and hist[2, 2, 4] == 30
    assert all(sum(v for (m, _, _), v in hist.items() if m == n) == 6**n for n in range(1, 9))
    return hist


def prior_hist(direction):
    prior = Path(__file__).resolve().parents[1] / 'ym4d-consumer-fable'
    result = Counter()
    with (prior / f'w8_r{direction}.txt').open() as records:
        for line in records:
            if not line.startswith('SAW'):
                n, d, p, count = map(int, line.split())
                result[n, d, p] += count
    return result


def outward_pair(x, y, scale=10**9):
    return (x.numerator * scale // x.denominator,
            -((-y.numerator * scale) // y.denominator))


def main():
    betas = (Q(7, 10), Q(4, 5), Q(43, 50), Q(9, 10))
    fields = {b: moments_and_field(6*b) for b in betas}
    print('Normalizations passed. Outward intervals in units of 1e-9.')
    for b, (lo, hi) in fields.items():
        print('beta', b, 'u', *outward_pair(lo, hi))
    for direction in (0, 1):
        hist = recount(direction)
        assert hist == prior_hist(direction)
        print('Root', direction, 'all (n,d,P) counts match row 2138, depths 1..8.')
    for n in range(1, 9):
        coeff = Counter()
        for (depth, d, p), count in hist.items():
            if depth == n:
                coeff[d] += Q(count, p)
        row = []
        for b in betas:
            bounds = [(b/2)**n * sum(c*u**d for d, c in coeff.items()) for u in fields[b]]
            row.append(outward_pair(*bounds))
        print(n, *row)


if __name__ == '__main__':
    main()
