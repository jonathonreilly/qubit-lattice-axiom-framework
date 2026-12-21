"""Exact geometric controls for DP138i and HX138i, on the infinite grid."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
import os
import resource
import sys


def budget():
    assert __debug__ and sys.platform == "darwin"
    for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                 "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[name] == "1"
    nice = os.getpriority(os.PRIO_PROCESS, 0)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert nice > 0 and 0 < rss < 1_000_000_000
    return nice, rss


def add(p, q):
    return tuple(a+b for a, b in zip(p, q))


def sub(p, q):
    return tuple(a-b for a, b in zip(p, q))


def move(edges, p):
    return frozenset(frozenset(add(x, p) for x in e) for e in edges)


def vertices(edges):
    return frozenset().union(*edges)


def canonical(edges):
    return move(edges, tuple(-min(coordinate) for coordinate in zip(*vertices(edges))))


zero = (0, 0, 0)
steps = [p for p in product((-1, 0, 1), repeat=3) if sum(map(abs, p)) == 1]


def cycles(path, n):
    p = path[-1]
    if sum(map(abs, p)) > n + 1 - len(path):
        return
    if len(path) == n:
        if p in steps:
            yield frozenset(frozenset(e) for e in zip(path, path[1:] + [zero]))
        return
    for delta in steps:
        q = add(p, delta)
        if q not in path:
            yield from cycles(path + [q], n)


def normal(face):
    return next(i for i, values in enumerate(zip(*vertices(face))) if len(set(values)) == 1)


def center2(face):
    return tuple(min(values) + max(values) for values in zip(*vertices(face)))


def run():
    budget()
    four = set(cycles([zero], 4))
    six = Counter(map(canonical, cycles([zero], 6)))
    assert len(four) == 12 and len(six) == 22 and set(six.values()) == {12}
    base = set(map(canonical, four))
    assert len(base) == 3
    # All pairs containing a reference face, and all unit cubes incident to it.
    perimeters = set()
    rows = Counter()
    curvature = [[0]*3 for _ in range(3)]
    for p in base:
        near = {move(q, x) for x in vertices(p) for q in four}
        adjacent = [q for q in near if q != p and q & p]
        assert len(adjacent) == 12
        perimeters.update(canonical(p ^ q) for q in adjacent)
        cubes = [set(add(t, x) for x in product((0, 1), repeat=3))
                 for t in product((-1, 0), repeat=3)]
        same = [q for cube in cubes if vertices(p) <= cube
                for q in near if q != p and vertices(q) <= cube]
        # Include the opposite cap, which shares no vertex with p.
        for cube in cubes:
            if vertices(p) <= cube:
                cap = next(move(p, d) for d in steps if vertices(move(p, d)) == cube-vertices(p))
                assert cap not in near
                same.append(cap)
        assert len(same) == 10
        for q in adjacent + same:
            rows[normal(p), normal(q)] += 1
            d = sub(center2(q), center2(p))
            for i, j in product(range(3), repeat=2):
                curvature[i][j] += Q(d[i]*d[j], 24)
    assert rows == {(i, j): 6 if i == j else 8 for i, j in product(range(3), repeat=2)}
    assert curvature == [[Q(7, 3) if i == j else 0 for j in range(3)] for i in range(3)]
    planar = {e for e in six if any(len(set(c)) == 1 for c in zip(*vertices(e)))}
    assert planar <= perimeters <= six.keys()
    assert (len(planar), len(perimeters-planar), len(six.keys()-perimeters)) == (6, 12, 4)
    for e in six.keys()-perimeters:
        a, b = set(product((0, 1), repeat=3))-vertices(e)
        assert sum(map(abs, sub(a, b))) == 3
    print("six-link per site: planar 6, two nonparallel faces 12, other 4")
    print("perimeter-only control:", len(perimeters), "rejected by walk count", len(six))
    top = Q(2, 3) + 12 + sum(rows[0, i] for i in range(3))
    assert top == Q(104, 3) and 2-top == -Q(98, 3)
    print("zero-momentum top", top, "quadratic loss", curvature[0][0])
    print("drop one cross path per pair: rejected top", top-8)
    # Direct elimination of the vacuum from the degree-two dense Gram term.
    for n in (12, 14):
        dim = 3*n**3
        raw = 2 + 4*(dim-1)
        centered = raw - 2*2*dim
        assert centered == -2 and raw != centered
        print("side", n, "uncentered uniform mode", raw, "centered", centered)
    print("nice and peak RSS bytes", *budget())


if __name__ == "__main__":
    run()
