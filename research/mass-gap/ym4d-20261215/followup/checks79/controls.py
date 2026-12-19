"""Finite checks for FD79, UC79 and SS79. Python standard library."""

from collections import Counter, defaultdict
from itertools import product
from math import cos, fsum, log, sin, sqrt
import os
import resource
import sys


def close(x, y, tolerance=2e-11):
    assert abs(x - y) < tolerance, (x, y)


def entropy(law, places):
    marginal = defaultdict(float)
    for path, prob in law.items():
        marginal[tuple(path[k] for k in places)] += prob
    return -fsum(p * log(p) for p in marginal.values())


def info(law, i, j):
    return entropy(law, [i]) + entropy(law, [j]) - entropy(law, [i, j])


def path_law(j):
    law = {}
    for path in product(range(2), repeat=j+1):
        prob = pi[path[0]]
        for x, y in zip(path, path[1:]):
            prob *= transition[x][y]
        law[path] = prob
    return law


def prefix(j, k, closed):
    law = path_law(j)
    pair = defaultdict(float)
    prefix_mass = defaultdict(float)
    for path, prob in law.items():
        endpoint = path[0], path[-1]
        pair[endpoint] += prob
        prefix_mass[endpoint, path[1:k+1]] += prob
    trial = {}
    for path, prob in law.items():
        for (ends, copied), mass in prefix_mass.items():
            if ends != (path[0], path[-1]):
                continue
            trial[copied[::-1]+path] = prob * mass / pair[ends]
    close(fsum(trial.values()), 1)
    if closed:
        assert j == k
        raw = {x: p / pi[x[0]] for x, p in path_law(2*j).items() if x[0] == x[-1]}
        heat = fsum(raw.values())
        reference = {x: p / heat for x, p in raw.items()}
        expected = log(heat) - info(law, 0, j)
    else:
        reference = path_law(j+k)
        expected = info(law, k, j) - info(law, 0, j)
    actual = fsum(p * log(p/reference[x]) for x, p in trial.items())
    close(actual, expected)
    assert actual > 1e-7

    # The remote weight must act on the endpoint of both copies.
    def mark(x, y, transpose):
        def kernel(a, b):
            return sqrt(pi[a]/pi[b]) * transition[a][b]

        change = ((0.0, 1.2), (-0.3, 0.0))
        return fsum((change[v][x] if transpose else change[x][v]) *
                    kernel(v, y) for v in range(2)) / kernel(x, y)

    def test(x, transpose):
        return (mark(x[k], x[k+1], False) - mark(x[k], x[k-1], transpose)) * x[-1]

    odd = fsum(p*test(x, False) for x, p in path_law(j+k).items())
    close(fsum(p*test(x, True) for x, p in trial.items()), odd)
    close(fsum(p*test(x, True) for x, p in reference.items()), 0)
    close(fsum(p*test(x, False) for x, p in trial.items()), 0)
    assert abs(odd) > 0.001
    # Forget Y when drawing the short copy. This gives the original open path.
    if not closed:
        for x in trial:
            wrong = law[x[k:]] * path_law_k[x[k::-1]] / pi[x[k]]
            close(wrong, reference[x])
    return actual, odd


def mul(q, r):
    a, b, c, d = q
    e, f, g, h = r
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def diff(q, r):
    return tuple(a-b for a, b in zip(q, r))


def norm2(q):
    return sum(a*a for a in q)


def rot(z, u):
    a = sqrt(norm2(u))
    if not a:
        return (1, 0, 0, 0)
    return (cos(z*a), *(v*sin(z*a)/a for v in u[1:]))


def curvature():
    one = (1, 0, 0, 0)
    missed = count = 0
    for a, b, c, d, z in product((0, 0.2, 1), (0.0, 0.01, 0.7, 2.0),
                                 (0.0, 0.3), (0.0, 0.5, -1.4), (0, 1.2, 4.7)):
        u, v = (0, a, 0, c), (0, a, b, c)
        plaquette = rot(d, (0, 0, 0, 1))

        def probe(t):
            return mul(mul(rot(t, u), plaquette), rot(-t, v))[0]

        # Sample the original cyclic order by finite differences.
        step = 0.001
        raw = (probe(z+step)+probe(z-step)-2*probe(z))/step**2
        delta = norm2(diff(u, v))
        err = (sqrt(norm2(u))+sqrt(norm2(v)))**2 * norm2(diff(one, plaquette))
        assert abs(raw) <= 1.5*delta + 0.5*err + 3e-6
        if abs(raw) > 2*delta + 1e-4:
            missed += 1
        count += 1
    assert missed > 0
    print("SS79 curvature samples", count, "failures without holonomy term", missed)


def triangular():
    group = [tuple(sign*int(i == j) for i in range(4))
             for j in range(4) for sign in (1, -1)]
    i = (0, 1, 0, 0)

    def shift(x):
        a, b, c = x
        return mul(i, a), mul(a, b), mul(mul(a, b), c)

    images = {shift(x) for x in product(group, repeat=3)}
    wrong = {(mul(b, a), mul(a, b), c) for a, b, c in product(group, repeat=3)}
    assert len(images) == 512 and len(wrong) < len(images)
    print("UC79 quaternion group image sizes", len(images), len(wrong))


def paths(n):
    def path(x):
        steps = []
        base = [0]*4
        size = n//2
        while size:
            for axis in range(4):
                if x[axis] & size:
                    steps.append((axis, tuple(base), size))
                    base[axis] += size
            size //= 2
        assert tuple(base) == x
        assert all(axis or start[0]+length <= x[0] for axis, start, length in steps)
        return steps

    counts = Counter()
    for x in product(range(n), repeat=4):
        left = path(x)
        for axis in (1, 2, 3):
            if x[axis] == n-1:
                continue
            y = tuple(v+int(i == axis) for i, v in enumerate(x))
            right = path(y)
            common = 0
            while common < min(len(left), len(right)) and left[common] == right[common]:
                common += 1
            side = 1 << (x[axis] ^ y[axis]).bit_length()
            for _, base, _ in left[common:] + right[common:]:
                assert all(u//side == v//side for u, v in zip(x, base))
            counts[side] += 1
    assert all(side*amount == 3*n**4 for side, amount in counts.items())
    assert sum(counts.values()) == 3*(n-1)*n**3
    print("SS79 dyadic side", n, "transverse edges", sum(counts.values()))


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) > 0
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    pi = (5/7, 2/7)
    transition = ((0.90, 0.10), (0.25, 0.75))
    for j in (2, 3, 4, 5):
        for k in range(1, j+1):
            path_law_k = path_law(k)
            loss, moment = prefix(j, k, j == k)
            print("FD79 j", j, "k", k, "divergence %.10f moment %.10f" % (loss, moment))
    triangular()
    curvature()
    for size in (4, 8, 16):
        paths(size)
    print("nice", os.getpriority(os.PRIO_PROCESS, 0),
          "ru_maxrss", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, file=sys.stderr)
