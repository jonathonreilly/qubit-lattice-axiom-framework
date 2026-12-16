"""Exact exponent and recursion diagnostics for q16.md, no Wilson data."""
from fractions import Fraction as F
from math import ceil
from itertools import product


def check(l, a, e):
    eta = e / 2
    t = l * a
    g = t / 2                  # G=m^(-g)
    p = g + e / 8              # P=m^p
    M, R, lam = l + eta, 1 + eta, l + e
    D = l / 2
    N, B = ceil(10 / e), ceil(g / eta)
    assert t <= R <= M <= 2 * R
    assert g < D and D + g <= lam
    assert M + D + t <= 4 * R
    assert M + t <= lam + R
    assert M + 2 * t <= 4 * R
    assert M + g <= 2 * R
    assert M + g <= N * eta
    assert g * e <= eta
    assert p < t and p + g <= M
    assert (g + e / 8) * (1 - e / 8) >= g
    assert t + M + eta <= 2 * lam and t + eta <= lam
    assert t / 2 + g <= lam
    for k in range(1, B + 1):
        assert min(g, (k - 1) * eta) + eta >= min(g, k * eta)
        n_max = 2 * N + B - k
        assert N <= n_max + 1
        for j in (0, 1, max(0, k - 1), k, N - 1):
            assert n_max - 2 + j <= 2 * N + B - (k - j)
            assert j * eta + min(g, max(0, k - j) * eta) >= min(g, k * eta)
    return t + g - lam        # failed T/lambda <= G shortcut if positive


if __name__ == "__main__":
    grid = product([F(1), F(8, 7), F(6, 5)],
                   [F(2, 3), F(3, 4), F(4, 5), F(7, 8), F(99, 100)],
                   [F(1, 100), F(1, 500)])
    errors = [check(*args) for args in grid if args[0] * args[1] <= 1]
    assert min(errors) < 0 < max(errors)
    print("passed", len(errors), "triples, worst old excess exponent", max(errors))
