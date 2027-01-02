"""Numerical guide for the six-link support and the affine one-link loss."""

from collections import defaultdict
from itertools import combinations, product
from math import cos, exp, pi, sin, sqrt
import os
import resource


def support(base, steps, sizes):
    x = list(base)
    result = set()
    for step in steps:
        axis = abs(step) - 1
        if step < 0:
            x[axis] = (x[axis] - 1) % sizes[axis]
        result.add((tuple(x), axis))
        if step > 0:
            x[axis] = (x[axis] + 1) % sizes[axis]
    assert tuple(x) == base
    return frozenset(result)


def blocks(sizes):
    bases = list(product(*(range(n) for n in sizes)))
    word = (2, 1, -2, 3, -1, -3)
    positive = [support(x, word, sizes) for x in bases]
    words = positive + [support(x, tuple(-s for s in word), sizes) for x in bases]
    assert len(set(words)) == len(words) and all(len(b) == 6 for b in words)
    faces = [support(x, (i, j, -i, -j), sizes)
             for x in bases for i, j in combinations(range(1, 4), 2)]
    touching = defaultdict(set)
    for i, feature in enumerate(words + faces):
        for edge in feature:
            touching[edge].add(i)
    used = set()
    selected = []
    for block in positive:
        neighbours = set().union(*(touching[e] for e in block))
        if used.isdisjoint(neighbours):
            selected.append(block)
            used.update(neighbours)
    maximum = max(sum(bool(block & feature) for block in selected)
                  for feature in words + faces)
    assert maximum == 1
    print(f"sizes={sizes}, distinct supports={len(set(words))}, "
          f"packed={len(selected)}, maximum blocks per feature={maximum}")


def affine_norm(kappa):
    n = 8192
    nodes = [(j + 0.5)*pi/n for j in range(n)]
    u = [cos(theta) for theta in nodes]
    masses = [sin(theta)**2 * exp(kappa*(v-1)) for theta, v in zip(nodes, u)]
    z = sum(masses)
    mean = sum(w*v for w, v in zip(masses, u)) / z
    variance = sum(w*(v-mean)**2 for w, v in zip(masses, u)) / z
    second = variance + mean**2
    largest = (1 + 4*second + sqrt((1-4*second)**2 + 16*mean**2)) / 2
    parallel = 4 * variance / largest
    transverse = 4 * (1 - second) / 3
    least = min(parallel, transverse)
    print(f"kappa={kappa:4}, least affine Gram ratio={least:.8g}, "
          f"scaled={(1+kappa)**2*least:.8g}")


if __name__ == "__main__":
    assert os.getpriority(os.PRIO_PROCESS, 0) > 0
    for sizes in [(3, 3, 3), (8, 8, 8), (9, 8, 7)]:
        blocks(sizes)
    for k in [0, 1, 4, 16, 64, 256, 1024]:
        affine_norm(k)
    print("maximum resident set (Darwin bytes)", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
