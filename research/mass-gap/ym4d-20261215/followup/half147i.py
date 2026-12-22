"""Exact tests of the temporal cut in HF147i, with three interacting spins."""

from fractions import Fraction as Q
from itertools import product
from math import prod

from turn147i import dot, minus, mul, transpose


def solve():
    sites = range(3)
    states = list(product((-1, 1), repeat=3))
    masks = list(product((0, 1), repeat=3))
    unit = [[int(x == y) for y in states] for x in states]
    d = [2 ** sum(x[i] == x[i - 1] for i in sites) for x in states]
    root = [[prod(2 if i == j else 1 for i, j in zip(x, y))
             for y in states] for x in states]
    inv = [[Q(prod(2 if i == j else -1 for i, j in zip(x, y)), 27)
            for y in states] for x in states]
    assert mul(root, inv) == unit
    half = [[v * b for v, b in zip(row, d)] for row in root]
    t = mul(transpose(half), half)
    p = [unit]
    for _ in range(20):
        p.append(mul(t, p[-1]))
    z = [dot(unit, x) for x in p]

    def sign(x, i):
        return [[a * y[i] for a, y in zip(row, states)] for row in x]

    moves = [mul(sign(root, i), inv) for i in sites]
    skew = [minus(x, transpose(x)) for x in moves]

    def change(v, i):
        return sign(mul(skew[i], v), i)

    def apply(v, mask):
        for i in sites:
            if mask[i]:
                v = change(v, i)
        return v

    def paths(n, a, h):
        # Three actual rows. The unsplit temporal matrix is used here.
        return sum(p[a][i][j] * t[j][l] * p[n - 1 - a][l][i] *
                   prod(1 + h * (x[r] - y[r]) * b[r] for r in sites)
                   for i, b in enumerate(states) for j, x in enumerate(states)
                   for l, y in enumerate(states))

    def f(n, l):
        return dot(sign(p[n - l], 0), transpose(sign(p[l], 0)))

    count = 0
    for n, a in ((6, 2), (8, 3), (9, 2), (11, 4), (13, 3), (14, 4)):
        k = n - a - 1
        v = mul(half, p[a])
        w = mul(half, p[k])
        assert dot(w, v) == z[n]
        assert dot(w, w) * dot(v, v) == z[2 * k + 1] * z[2 * a + 1]
        assert dot(w, w) * dot(v, v) < z[2 * a] * z[2 * n - 2 * a]
        terms = [(sum(mask), apply(v, mask)) for mask in masks]
        assert all(dot(w, m) == f(n, a) - f(n, a + 1) > 0
                   for deg, m in terms if deg == 1)
        # The one-spin skew matrix has off-diagonal entries +/-8/3.
        assert all(dot(m, m) == Q(64, 9) ** deg * dot(v, v) for deg, m in terms)
        for h in (Q(-1, 4), Q(1, 9), Q(1, 4)):
            rotated = v
            for r in sites:
                rotated = minus(rotated, [[-h * b for b in row]
                                          for row in change(rotated, r)])
            assert dot(w, rotated) == paths(n, a, h) > 0
            assert dot(rotated, rotated) == sum(
                h ** (2 * deg) * dot(m, m) for deg, m in terms)
            assert dot(w, rotated) ** 2 <= z[2 * a] * z[2 * n - 2 * a] * (
                1 + Q(64, 9) * h * h) ** len(sites)
            count += 1
        assert dot(w, sign(mul(moves[0], v), 0)) != f(n, a) - f(n, a + 1)
    print("split products", count, "norm subsets per geometry", len(masks))


if __name__ == "__main__":
    solve()
