"""Diagnostics for the two marked edges and the quaternion/circle contrast."""

from collections import defaultdict
from itertools import combinations, product
from math import cos, exp, pi, sin
import os
from random import Random
import resource

from word_guide import support


def check_pairs(sizes):
    word = (2, 1, -2, 3, -1, -3)
    bases = list(product(*(range(n) for n in sizes)))
    words = [support(x, steps, sizes) for steps in (word, tuple(-s for s in word))
             for x in bases]
    faces = [support(x, (i, j, -i, -j), sizes)
             for x in bases for i, j in combinations(range(1, 4), 2)]
    touching = defaultdict(set)
    for i, feature in enumerate(words + faces):
        for e in feature:
            touching[e].add(i)
    used = set()
    selected = 0
    for index, x in enumerate(bases):
        y = ((x[0]+1) % sizes[0], x[1], x[2])
        a, b = touching[(x, 1)], touching[(y, 2)]
        assert a & b == {index}
        if used.isdisjoint(a | b):
            used.update(a | b)
            selected += 1
    print(f"sizes={sizes}, unique word and no shared face for all {len(bases)} "
          f"pairs, packed={selected}")


def perpendicular(kappa, dimension):
    nodes = [(j+0.5)*pi/8192 for j in range(8192)]
    weights = [sin(t)**(dimension-2)*exp(kappa*(cos(t)-1)) for t in nodes]
    total = sum(weights)
    mean = sum(w*cos(t) for w, t in zip(weights, nodes)) / total
    radial = sum(w*(cos(t)-mean)**2 for w, t in zip(weights, nodes)) / total
    tangent = sum(w*sin(t)**2 for w, t in zip(weights, nodes)) / (total*(dimension-1))
    # The two axes are orthogonal. Dot product of the two diagonal covariances.
    return ((dimension-2)*tangent**2 + 2*radial*tangent) * (1+kappa)**2


def shift(x, direction, amount, sizes):
    y = list(x)
    y[direction] = (y[direction] + amount) % sizes[direction]
    return tuple(y)


def check_circle_pins():
    sizes = (5, 5, 5, 3)
    sites = list(product(*(range(n) for n in sizes)))
    a = (0, 0, 0, 1)
    b = shift(a, 0, 1, sizes)
    field = {}
    for sign in (-1, 1):
        field[shift(a, 2, sign, sizes), 1] = -1
        field[shift(b, 1, sign, sizes), 2] = -1
        field[shift(b, 3, sign, sizes), 2] = 1j

    def total(x, y):
        field[a, 1] = complex(cos(x), sin(x))
        field[b, 2] = complex(cos(y), sin(y))
        acc = 0.0
        for site in sites:
            for i, j in combinations(range(4), 2):
                loop = (field.get((site, i), 1) * field.get((shift(site, i, 1, sizes), j), 1)
                        * field.get((shift(site, j, 1, sizes), i), 1).conjugate()
                        * field.get((site, j), 1).conjugate())
                acc += loop.real
        return acc

    baseline = total(0, 0)
    error = max(abs(total(x, y) - baseline - 2*(cos(x)-1+sin(y)))
                for x, y in [(0.73, -0.31), (-0.4, 1.7), (1.2, 2.2)])
    assert error < 1e-10
    print(f"U(1) full action increment maximum discrepancy={error:.3g}")


def multiply(left, right):
    z, w = left
    u, v = right
    return z*u - w*v.conjugate(), z*v + w*u.conjugate()


def inverse(q):
    return q[0].conjugate(), -q[1]


def check_spatial_identity():
    sizes = (3, 4, 5)
    sites = list(product(*(range(n) for n in sizes)))
    rng = Random(2261)
    links = {}
    for site in sites:
        for axis in range(3):
            x = [rng.gauss(0, 1) for _ in range(4)]
            scale = sum(t*t for t in x)**-0.5
            links[site, axis] = scale*complex(*x[:2]), scale*complex(*x[2:])

    def trace(a, word):
        current = a
        q = (1+0j, 0j)
        for s in word:
            j = abs(s)-1
            nxt = shift(current, j, 1 if s > 0 else -1, sizes)
            link = links[current, j] if s > 0 else inverse(links[nxt, j])
            q = multiply(q, link)
            current = nxt
        return 2*q[0].real

    def transport(v, j, adjoint):
        result = {}
        for a in sites:
            neighbour = shift(a, j, -1 if adjoint else 1, sizes)
            base = neighbour if adjoint else a
            left, right = links[base, j], links[shift(base, 0, 1, sizes), j]
            if adjoint:
                left = inverse(left)
            else:
                right = inverse(right)
            result[a] = multiply(multiply(left, v[neighbour]), right)
        return result

    word = (2, 1, -2, 3, -1, -3)
    direct = sum(trace(a, word) - trace(a, tuple(-s for s in word)) for a in sites)
    u = {a: links[a, 0] for a in sites}
    first = transport(transport(u, 2, False), 1, True)
    second = transport(transport(u, 1, True), 2, False)
    commutator = 2*sum((u[a][j].conjugate()*(first[a][j] - second[a][j])).real
                       for a in sites for j in (0, 1))
    assert abs(direct) > 1e-3 and abs(direct-commutator) < 1e-10
    print(f"direct signed sum={direct:.8g}, commutator sum={commutator:.8g}, "
          f"discrepancy={abs(direct-commutator):.3g}")


if __name__ == "__main__":
    assert os.getpriority(os.PRIO_PROCESS, 0) > 0
    for sizes in [(3, 3, 3), (8, 8, 8), (9, 8, 7)]:
        check_pairs(sizes)
    for k in [1, 4, 16, 64, 256, 1024]:
        print(f"kappa={k:4}, scaled centered pair variance, "
              f"quaternion={perpendicular(k, 4):.8g}, circle={perpendicular(k, 2):.8g}")
    check_circle_pins()
    check_spatial_identity()
    print("maximum resident set (Darwin bytes)", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
