"""Finite self-tests for KB190. Pure Python, exact integer and rational arithmetic."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product


def shift(x, axis, sign=1):
    return tuple(t + (sign if i == axis else 0) for i, t in enumerate(x))


def square(x, i, j):
    """Cochain on positive links for oriented plaquette ij."""
    return {(x, i): 1, (shift(x, i), j): 1, (shift(x, j), i): -1, (x, j): -1}


def incident(edge):
    x, i = edge
    for j in range(4):
        if j != i:
            for y in (x, shift(x, j, -1)):
                yield y, min(i, j), max(i, j)


def edge_types(n):
    # Compute full overlap from the actual internal edges, using axis symmetry
    # only to put the first direction at zero and the second at zero or one.
    def weights(i):
        out = {}
        for x in product(range(1, n + 1), repeat=4):
            w = 1
            for j, k in enumerate(x):
                w *= k * (n + 1 - (i == j) - k)
            if w:
                out[x] = w
        return out

    w0 = weights(0)
    norm = sum(a * a for a in w0.values())
    proposed = F(625 * n * (n + 1)**4 * (n + 2)**3,
                 1296 * (n*n + 1) * (n*n + 2*n + 2)**3)
    assert F(sum(w0.values())**2, len(w0) * norm) == proposed
    o = (0, 0, 0, 0)
    neighbors = set()
    for p in incident((o, 0)):
        neighbors.update(square(*p))
    neighbors.remove((o, 0))
    assert len(neighbors) == 18
    r = F((n - 1) * (n + 3), n*n + 2*n + 2)
    u = F((n - 1) * (n + 2) * (2*n + 1)**2,
          4 * (n*n + 1) * (n*n + 2*n + 2))
    omission = False
    for i in [0, 1]:
        overlaps = defaultdict(int)
        wi = weights(i)
        for x, a in w0.items():
            for y, b in wi.items():
                overlaps[tuple(y[j] - x[j] for j in range(4))] += a*b
        touched = set()
        for d, total in overlaps.items():
            if (d, i) == (o, 0):
                assert total == norm
                continue
            bare = F(total, norm)
            mixed = bare * (r / u if i else 1)
            if (d, i) in neighbors:
                assert mixed == r
                touched.add((d, i))
                omission |= bare > r
            else:
                assert mixed <= r
        assert touched == {e for e in neighbors if e[1] == i}
    assert omission
    return (1-r) * u / (r*proposed)


def sign_patterns():
    # Positive exterior leakage gives an upper bound, including noncentral
    # inward links. Orientations are recovered from explicit cube coordinates.
    origin = (2, 2, 0, 0)
    base = (origin, 0, 1)
    raw = square(*base)
    pts = [origin, shift(origin, 0), shift(shift(origin, 0), 1), shift(origin, 1)]
    gauge_worst = -100
    for signs in product((-1, 1), repeat=4):
        if -1 not in signs:
            continue
        i = signs.index(-1)
        speeds = dict(zip(pts[i:] + pts[:i], (1, -1, F(-1, 4), F(1, 4))))
        total = 0
        for j, x in enumerate(pts):
            total += 2*signs[j]*(speeds[x]-speeds[pts[(j+1) % 4]])**2
            total += 2*speeds[x]**2
        gauge_worst = max(gauge_worst, total)
    assert gauge_worst < 0

    tops = [(shift(origin, axis), 0, 1) for axis in (2, 3)]
    sides = []
    for top in tops:
        possible = set(p for e in raw for p in incident(e))
        possible.intersection_update(p for e in square(*top) for p in incident(e))
        assert len(possible) == 4
        sides.append(sorted(possible))
    vertices = {e for p in [base]+tops+sides[0]+sides[1] for e in square(*p)}
    assert len(vertices) == 20
    assert all(x[2] == 0 or x[3] == 0 for x, _ in vertices)

    def cost(s, w):
        # Each remaining incident plaquette costs at most the square of
        # the speed of its sole varied link. Fail on unaccounted cross terms.
        total = 0
        for p in {p for e in w for p in incident(e)}:
            coeff = square(*p)
            if p not in s:
                assert len(w.keys() & coeff.keys()) == 1
            total += s.get(p, 1) * sum(w.get(e, 0)*v for e, v in coeff.items())**2
        return total

    worst = defaultdict(lambda: -100)
    no_top = no_single = False
    for seq in product((-1, 1), repeat=8):
        s = {base: -1}
        clear = []
        for top, ring, signs in zip(tops, sides, (seq[:4], seq[4:])):
            s.update(zip(ring, signs))
            s[top] = (-1)**(1 + signs.count(-1))
            if min(signs) == 1:
                clear.append(top)
        w = raw.copy()
        if clear:
            no_top |= cost(s, w) >= 0
            for top in clear:
                w.update(square(*top))
        else:
            no_single |= cost(s, w) >= 0
            p = next(p for p in sides[0] if s[p] < 0)
            top = square(*tops[0])
            added, = top.keys() & square(*p).keys()
            w[added] = -F(top[added], 6)
        q = cost(s, w)
        assert q < 0
        worst[len(clear)] = max(worst[len(clear)], q)
    assert no_top and no_single
    return gauge_worst, sorted(worst.items())


if __name__ == "__main__":
    for n in (3, 4, 5):
        print("L", n, "threshold", edge_types(n))
    print("gauge and curl worst upper bounds", sign_patterns())
