"""Finite checks of the graph bounds, a private switch and integer smoothing."""
import math
import os
import resource
from collections import Counter
from fractions import Fraction as Q
from itertools import product

assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
            "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    assert os.environ[key] == "1"
import numpy as np


def graph_check():
    x = np.array([[0, 0], [0, 0], [0, 2], [3, 1], [3, 3]])
    a = np.array([1., 3., 1., 2., 4.])
    a /= np.linalg.norm(a)
    kernel = (1.+np.max(abs(x[:, None]-x[None, :]), axis=2))**-3.5
    matrix = np.sqrt(np.outer(a, a))*kernel
    row = max(kernel @ a)
    hs = np.sum(matrix**2)
    assert np.linalg.norm(matrix, 2) <= row
    order = 5
    vertices = range(order)
    assignments = np.array(list(product(range(len(a)), repeat=order)))
    weights = np.prod(a[assignments], axis=1)
    overlaps = kernel[assignments[:, :, None], assignments[:, None, :]]
    overlaps[:, vertices, vertices] = 0
    nearest = weights @ overlaps.max(axis=2).prod(axis=1)
    all_choices = weights @ overlaps.sum(axis=2).prod(axis=1)
    direct = 0.
    graph_types = Counter()
    for edges in product(*[[j for j in vertices if i != j] for i in vertices]):
        cost = weights @ overlaps[:, vertices, edges].prod(axis=1)
        direct += cost
        # Follow the map order times to remove trees. Count residual cycles.
        cycle = set(vertices)
        for _ in vertices:
            cycle = {edges[i] for i in cycle}
        lengths = []
        while cycle:
            i = start = cycle.pop()
            length = 1
            while edges[i] != start:
                i = edges[i]
                cycle.remove(i)
                length += 1
            lengths.append(length)
        assert min(lengths) >= 2
        graph_types[tuple(sorted(lengths))] += 1
        assert cost <= hs**len(lengths)*row**(order-2*len(lengths)) + 1e-11
    assert abs(direct/all_choices-1) < 1e-12 and nearest <= all_choices
    print("graphs", sum(graph_types.values()), sorted(graph_types.items()),
          "relative sum error", abs(direct/all_choices-1))


def switch():
    rng = np.random.default_rng(162)
    beta = 100.
    radius = .1

    def draw(n):
        v = rng.normal(size=(n, 3))
        return v/np.linalg.norm(v, axis=1, keepdims=True)

    # Use spherical coordinates in a great two-sphere in the quaternion sphere.
    centers = draw(10)
    centers[:, 1:] /= math.sqrt(beta)
    centers[:, 0] = np.sqrt(1.-np.sum(centers[:, 1:]**2, axis=1))
    y = np.array([1., 0., 0.])
    delta = .004
    margin = 0.
    for t in np.arange(128)*(2*math.pi/128):
        tangent = np.array([0., math.cos(t), math.sin(t)])
        xs = np.array([math.cos(u)*y + math.sin(u)*tangent
                       for u in (radius-delta/2, radius+delta/2)])
        touched = np.column_stack((np.arccos(xs @ centers[:5].T),
                                   np.tile(np.arccos(centers[5:] @ y), (2, 1))))
        if np.array_equal(*(touched < radius)):
            margin = max(margin, np.min(abs(touched-radius)))
        assert np.array_equal(np.arccos(xs @ y) < radius, [True, False])
    assert margin > delta/10
    print("private step neighboring margin", margin)


def smooth():
    # Two lattices with matching moments of every order up to 31.
    n = 32
    even = [Q(math.comb(n, j) if j % 2 == 0 else 0, 2**(n-1)) for j in range(n+1)]
    odd = [Q(math.comb(n, j)*(j % 2), 2**(n-1))
           for j in range(n+1)]
    for p in range(n):
        assert sum((u-v)*j**p for j, (u, v) in enumerate(zip(even, odd))) == 0

    def tv(a, b):
        return sum(abs(u-v) for u, v in zip(a, b))/2

    assert tv(even, odd) == 1
    fair = [Q(math.comb(n, j), 2**n) for j in range(n+1)]
    assert tv([0]+fair, fair+[0]) == max(fair)
    gap = tv(np.convolve(even, fair), np.convolve(odd, fair))
    assert gap == Q(1, 2**n)
    print("integer variation before and after smoothing", 1, gap)


if __name__ == "__main__":
    graph_check()
    switch()
    smooth()
    print("peak bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
