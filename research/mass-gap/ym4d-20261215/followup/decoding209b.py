"""Exact small control for DC209b. Run with Python 3, no dependencies."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def square(matrix):
    columns = list(zip(*matrix))
    return [[sum(a * b for a, b in zip(row, col)) for col in columns]
            for row in matrix]


def check():
    # The nonzero vectors are already projective representatives over F_2.
    vectors = list(product(range(2), repeat=3))[1:]
    n, degree = 7, 3
    points = range(n)
    adj = [[int(sum(x * y for x, y in zip(u, v)) % 2 == 0)
            for v in vectors] for u in vectors]
    assert all(sum(row) == degree for row in adj)
    assert square(adj) == [[1 + 2 * (i == j) for j in points] for i in points]
    nbrs = [[j for j in points if row[j]] for row in adj]
    edges = [(i, j) for i in points for j in range(i, n) if adj[i][j]]
    assert len(edges) == 12

    # b=2, so P(negative)=1/4. Compute the moment by all signings.
    weighted, mass, best = 0, 0, None
    for signs in product((-1, 1), repeat=len(edges)):
        matrix = [[0] * n for _ in points]
        for (i, j), sign in zip(edges, signs):
            matrix[i][j] = matrix[j][i] = 2 * sign - 1  # twice the deviation
        fourth = square(square(matrix))
        trace = sum(x * x for row in fourth for x in row)
        weight = 3 ** signs.count(1)
        mass += weight
        weighted += weight * trace
        if best is None or trace < best[0]:
            best = trace, signs
    assert mass == 4 ** len(edges)
    mean8 = F(weighted, mass * 2**8)
    assert F(best[0], 2**8) <= mean8 <= 2**40 * degree**6

    # A separate computation uses closed walks and one moment per unordered edge.
    centered = [F(3 + (-3)**k, 4 * 2**k) for k in range(9)]
    total = F(0)
    for start in points:
        for choices in product(range(degree), repeat=8):
            multiplicity = Counter()
            i = start
            for choice in choices:
                j = nbrs[i][choice]
                multiplicity[min(i, j), max(i, j)] += 1
                i = j
            if i == start:
                total += prod(centered[k] for k in multiplicity.values())
    assert total == mean8

    signed = [[0] * n for _ in points]
    for (i, j), sign in zip(edges, best[1]):
        signed[i][j] = signed[j][i] = sign
    states = list(product(points, (-1, 1)))
    size = len(states)
    ids = range(size)
    walk = [[F(s * signed[x][y] == t, degree) for y, t in states]
            for x, s in states]
    # Small instance only. Holding above 1/2 makes every eigenvalue positive.
    hold = F(3, 5)
    transfer = [[(1 - F(1, degree)) *
                 ((1 - hold) * walk[i][j] + hold * (i == j)) +
                 F(1, degree * size) for j in ids] for i in ids]
    assert all(sum(row) == 1 and min(row) > 0 for row in transfer)
    assert all(transfer[i][j] == transfer[j][i] for i in ids for j in ids)

    def predict(left, right):
        y, t = states[left]
        z, _ = states[right]
        if y == z:
            return 0
        x, = set(nbrs[y]) & set(nbrs[z])
        return t * signed[y][x]

    spin = [s for x, s in states]
    waited = [sum(p * s for p, s in zip(row, spin)) for row in transfer]
    assert sum(spin) == sum(waited) == 0
    assert 0 < sum(s * s for s in waited) < size
    for i, (x, s) in enumerate(states):
        for y, z in product(nbrs[x], repeat=2):
            if y != z:
                left = states.index((y, s * signed[x][y]))
                right = states.index((z, s * signed[x][z]))
                assert predict(left, right) == s

    returns = [F(0), F(0)]
    error = F(0)
    for i, k in product(ids, repeat=2):
        joint = [transfer[i][j] * transfer[j][k] / size for j in ids]
        for ix, observable in enumerate((spin, waited)):
            returns[ix] += sum(p * v for p, v in zip(joint, observable))**2 / sum(joint)
        error += sum(p * (s - predict(i, k))**2 for p, s in zip(joint, spin))
    good = ((1 - F(1, degree)) * (1 - hold))**2 * (1 - F(1, degree))
    assert 0 < 1 - returns[0] <= error <= 4 * (1 - good)
    assert 0 < returns[1] <= sum(x * x for x in waited) / size
    print("signings", 2**len(edges), "mean eighth trace", mean8)
    print("unfiltered deficit", 1 - returns[0])
    print("one-step filtered deficit", 1 - returns[1])


if __name__ == "__main__":
    check()
