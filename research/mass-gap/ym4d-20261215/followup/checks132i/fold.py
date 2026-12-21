"""Exact finite spin controls for the contractions in CT, PW and UP132i."""

from collections import Counter
from itertools import product
from math import prod
import os
import resource
import sys


def budget():
    assert __debug__ and sys.platform == "darwin"
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[var] == "1"
    nice = os.getpriority(os.PRIO_PROCESS, 0)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert nice > 0 and 0 < rss < 1_000_000_000
    return nice, rss


def words(n):
    return list(product((0, 1), repeat=n))


def rectangle(x, y):
    # Direct enumeration on a closed rectangle, with counting measure.
    # Equal bonds cost 4, occupied vertices 16, both reduced on the boundary.
    out = Counter()
    sites = list(product(range(x+1), range(y+1)))
    charge = [2**((0 < i < x)+(0 < j < y)) for i, j in sites]
    edges = [(k, k+y+1, 1+(0 < j < y)) for k, (i, j) in enumerate(sites) if i < x]
    edges += [(k, k+1, 1+(0 < i < x)) for k, (i, j) in enumerate(sites) if j < y]
    for bits in product((0, 1), repeat=len(sites)):
        value = sum(b*c for b, c in zip(bits, charge))
        value += sum(w for i, j, w in edges if bits[i] == bits[j])
        a = bits[::y+1]
        c = bits[y::y+1]
        pins = a[0], a[-1], c[-1], c[0]  # southwest then counterclockwise
        out[pins, a[1:-1], bits[-y:-1], c[1:-1], bits[1:y]] += 1 << value
    return out


def step(left, right):
    return 4**sum(a == b for a, b in zip(left, right))


def folded(x, y, pins, wrong=False):
    # A different enumeration along x on a periodic 2y-row.
    def end(row, i, j):
        return (row[0] == pins[i] and row[y] == pins[j]
                and row[1:y] == row[:y:-1])

    def half(row):
        k = sum(a == b for a, b in zip(row, row[1:]+row[:1]))
        return 2**k * 4**sum(row)

    rows = words(2*y)
    state = {r: half(r) for r in rows if end(r, 0, 3)}
    for i in range(x):
        state = {r: half(r)**(1 if i == x-1 else 2) *
                 sum(v*step(s, r) for s, v in state.items())
                 for r in rows if i < x-1 or end(r, 1, 2)}
    return sum(v * (2**(r[0]+r[y]) if wrong else 1) for r, v in state.items())


def midpoints():
    short, long = rectangle(2, 2), rectangle(2, 4)
    erased = Counter()
    for (pins, a, b, c, d), val in long.items():
        s, l, h, k = pins
        below, above = (s, l, b[1], d[1]), (d[1], b[1], h, k)
        assert val == sum(short[below, a, b[:1], m, d[:1]] *
                          short[above, m, b[-1:], c, d[-1:]] for m in words(1))
        erased[pins, a, b[:1]+b[-1:], c, d[:1]+d[-1:]] += val
    # Integrating the two outer midpoint pins independently across replicas
    # gives an extra cross term, even with probability normalization.
    assert 4*sum(v*v for v in long.values()) > sum(v*v for v in erased.values())
    print(len(long), "midpoint identities, independent endpoint sums detected")


def fourth(matrix):
    return sum(sum(matrix[a, d]*matrix[c, d] for d in words(2))**2
               for a, c in product(words(2), repeat=2))


def outer(pins, factors, wrong=False):
    # Direct row sum on one open 6 by 6 square.
    s, l, h, k = pins
    assert l == k
    grid = ((h, k, h), (l, s, l), (h, k, h))
    side = (1, *factors[::-1], 1, *factors, 1)
    if wrong:
        side = (1, *factors, 1, *factors, 1)

    def weight(t, row):
        def point(i):
            boundary = (i in (0, 6)) + (t in (0, 6))
            v = (1 << (4 >> boundary))**row[i]
            if boundary == 1:
                v *= side[i if t in (0, 6) else t]**row[i]
            return v
        bonds = 4 if t not in (0, 6) else 2
        return prod(point(i) for i in range(7))*bonds**sum(
            x == y for x, y in zip(row, row[1:]))

    state = {}
    for t in range(7):
        new = {}
        for row in words(7):
            if t % 3 == 0 and row[::3] != grid[t//3]:
                continue
            total = 1 if not t else sum(
                v*step(z[1:-1], row[1:-1])*2**((z[0] == row[0])+(z[6] == row[6]))
                for z, v in state.items())
            new[row] = total*weight(t, row)
        state = new
    return sum(state.values())


def four_tiles(square):
    def v(fac, side):
        return prod(z**bit for z, bit in zip(fac, side))

    def adjacent(pins, fac):
        mat = Counter()
        for (p, a, b, c, d), val in square.items():
            if p == pins:
                mat[a, d] += val*v(fac, b)*v(fac, c)
        return mat

    for pins in ((0, 1, 0, 1), (1, 0, 1, 0), (1, 1, 0, 1)):
        for fac in ((2, 3), (5, 1)):
            exact = fourth(adjacent(pins, fac))
            assert exact == outer(pins, fac)
            assert exact != outer(pins, fac, wrong=True)

    for pins in words(4):
        s, l, h, k = pins
        f, g = (2, 5), (3, 1)
        opposite = Counter()
        for (p, a, b, c, d), val in square.items():
            if p == pins:
                opposite[a, c] += val*v(f, b)*v(g, d)
        m = adjacent((s, l, h, l), f)
        n = adjacent((h, k, s, k), g[::-1])
        assert fourth(opposite)**2 <= fourth(m)*fourth(n)
    print("6 exact four-tile fourth traces, 6 missing reversals detected")
    print("16 mixed-pin Schatten comparisons with unequal side tests")


if __name__ == "__main__":
    budget()
    midpoints()
    square = rectangle(3, 3)
    for fixed in words(4):
        norm = sum(v*v for (p, *_), v in square.items() if p == fixed)
        assert norm == folded(3, 3, fixed)
        if fixed[1] or fixed[2]:
            assert norm != folded(3, 3, fixed, wrong=True)
    print("16 doubled cylinders matched, 12 extra end charges detected")
    four_tiles(square)
    print("nice, peak RSS bytes", budget(), file=sys.stderr)
