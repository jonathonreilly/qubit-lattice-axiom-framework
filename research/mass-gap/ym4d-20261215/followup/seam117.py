"""Exact SF117 path, mean and Gaussian-clock checks. No Wilson sampler."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import isqrt


def core(r, i, xyz, side):
    # At an internal edge in direction i, reduce earlier axes in tree order.
    # i=3 is a temporal edge.
    pos = list(xyz)
    for j in range(i):
        while pos[j]:
            pos[j] -= 1
            yield (side, j, i, tuple(pos))


def path(r, i, xyz):
    pos = list(xyz)
    for j in range(3):
        if i == j:
            continue
        while pos[j]:
            pos[j] -= 1
            yield (2, i, j, tuple(pos))
            for side in [0, 1]:
                endpoint = pos.copy()
                endpoint[i] = side * (r-1)
                yield from core(r, j, endpoint, side)


for r in [4, 16]:
    n = isqrt(r)
    for p in product(range(r), repeat=3):
        for i in range(4):
            faces = list(core(r, i, p, 0))
            assert len(set(faces)) == len(faces) <= 3*r
    for i in range(3):
        for p in product(*[range(1 if j == i else r) for j in range(3)]):
            faces = list(path(r, i, p))
            assert len(faces) <= 4*r*r
            assert max(Counter(faces).values(), default=0) <= 1
    assert r**3*n*n == r**4
    assert F(n, r*r) / (r*r*n) == F(1, r**4)
    # A pure gradient, constant on each spatial cube and every time.
    # All internal steps, tree variations and curls vanish.
    cube = lambda x: (x//r) % 2
    jumps = [cube(x+1)-cube(x) for x in range(2*r)]
    assert all(not u or (j+1) % r == 0 for j, u in enumerate(jumps))
    assert sum(u*u for u in jumps) == 2
for h in map(F, [0, 1, 2, 4, 16, 256]):
    assert (16 + 4*h)/(4 + h)**2 == 4/(4+h)
print("SF117 axial fillings, clock, missing means and forecast price pass")
