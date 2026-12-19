"""Finite checks on common projections, square packing and label normalization."""

from itertools import combinations, product
from math import exp, fsum, log, sqrt
import os
import resource
import sys

from future import close, divergence, joint, project


def projections():
    n = 7
    paths = joint(n)
    pi = project(paths, lambda row: row[0])
    first = project(paths, lambda row: row[:2])
    ref = {}
    for row in paths:
        # Subprobability with a terminal tilt and a nontrivial normalizer.
        p = pi[row[0]]*(0.83 if row[-1] else 0.66)
        for x, y in zip(row, row[1:]):
            p *= first[x, y]/pi[x]
        ref[row] = p
    logs, p_logs = {}, {}
    for length in range(1, n+1):
        for ids in combinations(range(n), length):
            def key(row):
                return tuple(row[i] for i in ids)

            p, q = project(paths, key), project(ref, key)
            logs[ids] = {x: log(p[key(x)]/q[key(x)]) for x in paths}
            p_logs[ids] = {x: log(p[key(x)]) for x in paths}
            close(fsum(ref[x]*exp(logs[ids][x]) for x in paths), 1)
    largest = fsum(prob*max(abs(z[x]) for z in logs.values()) for x, prob in paths.items())
    assert largest <= divergence(paths, ref)+2*log(len(logs))+3

    upward = 0
    for a, b in combinations(range(n-1), 2):
        end = n-1
        full = tuple(range(a, b+1))
        for x in paths:
            def predict(idx, table):
                return table[idx+(end,)][x]-table[idx][x]

            f, g = predict((a,), p_logs), predict((b,), p_logs)
            prefix = predict(full, p_logs)-f
            e = predict(full, logs)-predict((b,), logs)
            close(f+prefix-g, e)
            upward += f > g+1e-6
    assert upward > 0
    print("CE79 projected ratios", len(logs), "pathwise increases", upward,
          "mean maximum %.9f" % largest)


def squares(length):
    def translate(x, i):
        return tuple((a+int(k == i)) % length for k, a in enumerate(x))

    def grid(i, j, offset):
        for v in product(range(0, length, 4), repeat=3):
            x = tuple(a+b for a, b in zip(v, offset))
            yield frozenset(((x, i), (x, j), (translate(x, i), j), (translate(x, j), i)))

    base = list(grid(0, 1, (0, 0, 0)))
    union = set().union(*base)
    different = 0
    for i, j in combinations(range(3), 2):
        for offset in product(range(4), repeat=3):
            other = list(grid(i, j, offset))
            if set(base) == set(other):
                continue
            different += 1
            other_union = set().union(*other)
            assert all(len(square & union) <= 1 for square in other)
            assert all(len(square & other_union) <= 1 for square in base)
    assert different == 191
    print("NC79 side", length, "squares", len(base), "other grids", different)


def multiply(a, b):
    return [[fsum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def labels():
    # Different nonuniform output densities. Check the label and row powers
    # directly and retain the real Perron amplitude in the endpoint test.
    p = [[0.61, 0.21, 0.14, 0.04],
         [0.06, 0.82, 0.03, 0.09],
         [0.02, 0.01, 0.28, 0.69]]
    m = len(p)
    pi = [fsum(col)/m for col in zip(*p)]
    v = [[x/sqrt(m*mu) for x, mu in zip(row, pi)] for row in p]
    d = multiply(v, list(zip(*v)))
    for row in d:
        close(fsum(row), 1)
    r = multiply(list(zip(*v)), v)
    gram = [[int(i == j) for j in range(m)] for i in range(m)]
    power = r
    for j in range(1, 6):
        prob = multiply(multiply(list(zip(*p)), gram), p)
        heat = fsum(x*x for row in power for x in row)
        pair, circle, base = {}, {}, {}
        for a, b in product(range(len(pi)), repeat=2):
            pair[a, b] = prob[a][b]/m
            base[a, b] = pi[a]*pi[b]
            circle[a, b] = power[a][b]**2/heat
            close(pair[a, b], power[a][b]*sqrt(base[a, b]))
            assert pair[a, b] <= m*base[a, b]
        close(fsum(pair.values()), 1)
        close(divergence(pair, circle)+divergence(pair, base), log(heat))
        gram, power = multiply(gram, d), multiply(power, r)
    print("NC79 label and row powers agree for lags 1 through 5")


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) > 0
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    projections()
    for size in (8, 12, 16):
        squares(size)
    labels()
    print("nice", os.getpriority(os.PRIO_PROCESS, 0),
          "ru_maxrss", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, file=sys.stderr)
