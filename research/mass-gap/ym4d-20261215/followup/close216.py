#!/usr/bin/env python3
"""CL216. Exact finite incidence and pressure controls."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def shift(x, axis, by, s):
    y = list(x)
    y[axis] = (x[axis] + by) % s
    return tuple(y)


def tree(d, s):
    """Remove each nonroot vertex before its parent."""
    vertices = product(range(s), repeat=d)
    for child in sorted(vertices, key=sum, reverse=True):
        if sum(child):
            axis = next(i for i, v in enumerate(child) if v)
            yield child, shift(child, axis, -1, s), axis


def order(d, s, prefix=()):
    """Pairs of a link to integrate and the one face it should remove."""
    if d == 1:
        return
    first = len(prefix)
    base = prefix + (s-1,)
    for child, parent, j in tree(d-1, s):
        yield (base + child, first), (base + parent, first, first+1+j)
    for h in reversed(range(1, s)):
        for y in product(range(s), repeat=d-1):
            for j in range(first+1, first+d):
                yield (prefix + (h,) + y, j), (prefix + (h-1,) + y, first, j)
    yield from order(d-1, s, prefix + (0,))


def edges(face, s):
    x, a, b = face
    return ((x, a), (x, b), (shift(x, a, 1, s), b), (shift(x, b, 1, s), a))


def check_geometry():
    for d in (1, 2, 3, 4):
        for s in (3, 4, 5, 7):
            plan = list(order(d, s))
            assert len(set(face for _, face in plan)) == len(plan) == (d-1)*(s**d-1)
            incidence = Counter(edge for _, f in plan for edge in edges(f, s))
            for edge, f in plan:
                assert edge in edges(f, s) and incidence[edge] == 1
                incidence.subtract(edges(f, s))
            assert not any(incidence.values())
            spanning = list(tree(d, s))
            assert len(spanning) == s**d-1
            degree = Counter(x for u, v, _ in spanning for x in (u, v))
            for child, parent, _ in spanning:
                assert degree[child] == 1
                degree.subtract([child, parent])
            assert not any(degree.values())
            if d == 3:
                vol = s**d
                # Difference of cap counts is three; each contributes 3/2.
                trial = (d*vol-len(spanning)) + len(spanning)
                trace = len(plan) + len(spanning)
                assert (trial-trace)*Q(3, 2) == Q(9, 2)


def check_heat():
    for levels in ((1, Q(1, 2), Q(1, 8)), (1, Q(999, 1000), Q(7, 11), 0)):
        heat = lambda n: sum(x**n for x in levels)
        for B in (4, 5, 8, 16, 31, 48):
            # Clear denominators and exponentiate the convexity inequality.
            assert heat(B-3)**(B-1) <= heat(1)**3 * heat(B)**(B-4)


if __name__ == "__main__":
    check_geometry()
    check_heat()
    print("CL216 exact checks passed (wrap trees, pivots, cap counts, convexity)")
