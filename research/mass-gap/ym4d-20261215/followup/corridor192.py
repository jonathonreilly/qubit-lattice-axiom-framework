"""Finite algebra and adverse controls for CT192. Run python3 -B -W error."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import cos, exp, log, pi, sin

import numpy as np


def overlap():
    # Distinct conditional block densities. Translation is not an involution.
    laws = [[1, 2, 3, 4, 5, 6], [11, 7, 6, 5, 4, 2]]
    laws = [[Q(t, sum(row)) for t in row] for row in laws]
    splits = []
    for p in laws:
        q = [min(p[x], p[(x + 1) % 6]) for x in range(6)]
        u = [(q[x] + q[x - 1]) / 2 for x in range(6)]
        assert all(0 < a <= z for a, z in zip(u, p))
        assert sum((-1)**x * v for x, v in enumerate(u)) == 0
        assert sum((-1)**x * v for x, v in enumerate(q)) != 0
        splits.append(u)
    before = after = Q(0)
    for x, y in product(range(6), repeat=2):
        p, t = laws[0][x], laws[1][y]
        r = (1 - splits[0][x]/p) * (1 - splits[1][y]/t)
        a = max(0, log(p/laws[0][(x+1) % 6]))
        b = max(0, log(t/laws[1][(y+1) % 6]))
        assert r <= exp(-exp(-(a+b)/2)) + 1e-14
        before += (-1)**(x+y)*p*t
        after += (-1)**(x+y)*p*t*r
    assert before == after != 0
    # Uniform marginals do not suffice when the blocks share a variable.
    assert sum(Q((-1)**(x+x), 6) for x in range(6)) == 1
    print("exact overlap", before, "shared-sign control 1")


def move(v, axis, delta=1):
    w = list(v)
    w[axis] += delta
    return tuple(w)


def multiplicity(d, b):
    # Generate each actual unit strip from its two transverse end paths.
    points = list(product(range(b), repeat=d))
    counts = Counter()
    for u in points:
        for y in points:
            for i in range(d+1):
                if i and y[i-1] == b-1:
                    continue
                here = list(u)
                for j in range(1, d+1):
                    while here[j-1] != y[j-1]:
                        s = 1 if here[j-1] < y[j-1] else -1
                        nxt = move(here, j-1, s)
                        if i < j:
                            counts[i, j, min(nxt, tuple(here))] += 1
                        here = list(nxt)
    assert max(counts.values()) <= b * len(points)
    print("transverse dimension", d, "side", b,
          "largest mean multiplicity", Q(max(counts.values()), len(points)))


def quaternion(a, b, c, d):
    return np.array([[a+b*1j, c+d*1j], [-c+d*1j, a-b*1j]])


def adj(x):
    return x.conj().T


def project(x):
    return x / (np.linalg.norm(x) / np.sqrt(2.0))


def frames():
    # Connections on all edges of an open four-dimensional corridor.
    L, width = 4, 3
    shape = (L+1, width, width, width)
    sites = list(product(*(range(t) for t in shape)))
    edges = [(v, i) for v in sites for i in range(4) if v[i]+1 < shape[i]]
    links = {e: project(quaternion(2, sin(n+1), cos(3*n+2), sin(5*n+3)))
             for n, e in enumerate(edges)}
    unit = np.eye(2)
    root = (1, 0, 0, 0)

    def transport(x, v):
        # The inserted plaquette means the family cannot be tree transports.
        start, p = root, unit
        if v[2] == 1:
            for i, s in [(2, 1), (3, 1), (2, -1), (3, -1)]:
                end = move(start, i, s)
                p = p @ (x[start, i] if s == 1 else adj(x[end, i]))
                start = end
        for i in range(4):
            while start[i] < v[i]:
                p = p @ x[start, i]
                start = move(start, i)
        return p

    def twist(x, sign):
        gauges = {}
        for v in sites:
            k = v[0]
            if k in (0, L):
                gauges[v] = unit if k == 0 else -unit
            else:
                t = transport(x, v)
                z = quaternion(cos(pi*k/L), sign*sin(pi*k/L), 0, 0)
                gauges[v] = adj(t) @ z @ t
        return {(v, i): gauges[v] @ x[v, i] @ adj(gauges[move(v, i)])
                for v, i in edges}

    def smear(x):
        out = {}
        for v, i in edges:
            w = move(v, i)
            a = 9*x[v, i]
            for j in range(4):
                if j == i:
                    continue
                if v[j]+1 < shape[j]:
                    a += x[v, j] @ x[move(v, j), i] @ adj(x[w, j])
                if v[j] > 0:
                    a += adj(x[move(v, j, -1), j]) @ x[move(v, j, -1), i] @ x[move(w, j, -1), j]
            out[v, i] = project(a)
        return out

    def line(x):
        return np.linalg.multi_dot([x[(k, 1, 1, 1), 0] for k in range(L)])

    y = twist(links, 1)
    z = twist(y, -1)
    tol = 2e-11
    assert max(np.linalg.norm(z[e]-links[e]) for e in edges) < tol
    for v, i in edges:
        for j in range(i+1, 4):
            if v[j]+1 == shape[j]:
                continue

            def plaquette(x):
                return np.trace(x[v, i] @ x[move(v, i), j]
                                @ adj(x[move(v, j), i]) @ adj(x[v, j]))

            assert abs(plaquette(y) - plaquette(links)) < tol
    assert np.linalg.norm(line(smear(smear(y))) + line(smear(smear(links)))) < tol
    # A fixed continuation leaving at level 1 and returning at level L-1
    # has last-cut parity but reads incident exterior links.
    def bypass(x):
        return np.trace(x[(0, 0, 0, 0), 0] @ x[(L-1, 0, 0, 0), 0]).real
    assert abs(bypass(y) + bypass(links)) > 1e-4
    print("non-tree frame inverse, interior plaquettes, double smearing, exposed bypass")


def strip():
    # Compute the strip trace directly before changing eigenbasis.
    u = np.array([[4., 1., 2.], [1., 3., 1.], [2., 1., 4.]])
    p = np.array([[.5, 0., .5], [0., 1., 0.], [.5, 0., .5]])
    assert np.linalg.eigvalsh(u).min() > 0 and np.allclose(p @ u, u @ p)
    xs = [np.diag([1., 0., -1.]), np.diag([0., 1., 0.])]
    power = np.linalg.matrix_power
    n = 10
    w = [sum(np.trace(p @ power(u, n-t) @ x @ power(u, t) @ x)
             for x in xs) / np.trace(p @ power(u, n)) for t in range(n)]
    assert abs(w[0]-1) < 1e-13 and all(w[t] >= w[1]**t - 1e-13 for t in range(n))
    assert any(w[t] > w[1]**t + 1e-4 for t in range(2, n))
    print("projected seam and strict strip Jensen control")


if __name__ == "__main__":
    overlap()
    frames()
    for dim in (2, 3):
        multiplicity(dim, 4)
    strip()
