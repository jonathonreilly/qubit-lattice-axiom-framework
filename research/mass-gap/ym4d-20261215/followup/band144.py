"""Finite controls for BN144. No Wilson or uniform limit estimate is sampled."""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def projection_cost():
    # Use log 5 < 2 and a slightly smaller rank allowance.
    for p in (F(1, 2), F(1, 9), F(1, 10000)):
        for cost in (1, 11, 1000):
            h = p / (16 * cost)
            delta = h * p / 128
            assert h * p / 8 - 4 * delta - cost * h**2 == h * p / 32
    # The two sign arrays have the same one-dimensional marginals.
    # Their squared projections on the constant direction are very different.
    n = 6
    h = F(1, 8)
    iid = list(product((-1, 1), repeat=n))
    common = [(-1,) * n, (1,) * n]
    for states, mass in ((iid, 1), (common, n)):
        moment = F(sum(sum(x)**2 for x in states), n * len(states))
        assert moment == mass
        values = [dot(x, y) for x in states for y in states]
        for k in range(n + 1):
            prob = F(values.count(n - 2 * k), len(values))
            target = F(comb(n, k), 2**n) if states is iid else F(k in (0, n), 2)
            assert prob == target
    # Independent signs have log moment at most n*h^2/2 by
    # coefficient comparison between cosh(h) and exp(h^2/2).
    for k in range(1, 16):
        assert factorial(2*k) >= 2**k * factorial(k)
    # Common signs give cosh(512*h) >= exp(512*h)/2. Use log(2) < 1.
    assert h - F(1, 512) > F(9, 10) * h > h**2 / 2
    print("projection cost and common-sign obstruction passed")


def row_projection():
    # A real 2-by-4 column map and the rank-one projection on (3,4)/5.
    rows = [[F(k, 10) for k in row] for row in ((1, -2, 3, 2), (4, 1, 2, -1))]
    assert sum(dot(row, row) for row in rows) < 1
    direction = (F(3, 5), F(4, 5))
    vector = [dot(col, direction) for col in zip(*rows, strict=True)]
    size = dot(vector, vector)
    q = [[x * y / size for x in vector] for y in vector]
    assert sum(q[i][i] for i in range(4)) == 1
    for column in range(4):
        projected = [dot(row, q[column]) for row in rows]
        assert dot(projected, direction) == vector[column]
    assert size <= sum(dot(row, qr)**2 for row in rows for qr in q) < 1
    print("row-to-coordinate projection passed")


def bands():
    def heat(j):
        return F(1, (j + 8)**8)

    j = 128
    assert heat(2*j) <= heat(j) / 100
    assert heat(j//2) <= 500 * heat(j)
    # A single static component invalidates the long-lag ratio.
    assert 1 + heat(2*j) > (1 + heat(j)) / 100
    # Taylor bounds, with a geometric majorant for the omitted terms.
    lo = sum(F(1, factorial(i)) for i in range(10))
    hi = lo + F(11, 10 * factorial(10))
    assert hi / 100 + 500 / lo**10 < F(51, 1000)
    for block in (3, 5, 7):
        j0 = 100
        for u in range(block * j0, block * j0 * 100):
            r = block
            while r * block * j0 <= u:
                r *= block
            lag = u // r
            assert j0 <= lag < block * j0
            ratio = F(u, lag * r)
            assert 1 <= ratio < 1 + F(1, j0)
            assert 5 < F(21, 4) * ratio < F(23, 4) * ratio < 6
    print("tail bound and finite choice of time lags passed")


def moments():
    # Integration by parts for integral x^k exp(-rate*x) dx on [0,infinity).
    def gamma_integral(k, rate):
        value = F(1, rate)
        for i in range(1, k + 1):
            value *= F(i, rate)
        return value

    for n in range(17):
        goal = F(1, (n + 1)**8)
        assert gamma_integral(7, n + 1) / factorial(7) == goal
        # Density E^7 exp(-8E)/7! gives the shifted power model.
        ratios = [F(j + 8, (n + 1) * j + 8)**8 for j in (128, 256, 1024)]
        assert goal <= ratios[2] <= ratios[1] <= ratios[0]
    assert F(1, 8 * factorial(7)) == F(1, 40320)
    print("weighted moments and 1/8! normalization passed")


if __name__ == "__main__":
    projection_cost()
    row_projection()
    bands()
    moments()
