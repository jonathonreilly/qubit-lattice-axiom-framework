"""Finite tests of SH127. Standard library only."""
from fractions import Fraction
from itertools import permutations
from math import acosh, ceil, cosh, log1p, sqrt, tanh


def chebyshev(k, x):
    a, b = Fraction(1), x
    for _ in range(1, k):
        a, b = b, 2 * x * b - a
    return b


def chord_checks():
    total = 0
    for n in (2, 3, 5, 9, 20, 64, 100):
        edge = Fraction(n-1, n)
        mesh = [Fraction(j, 64) for j in range(65)]
        mesh.extend(1 - Fraction(j, 16*n) for j in range(17))
        for z in (0.25, 1, acosh(sqrt(3)), 2, 4):
            k = ceil(z * sqrt(n) / 2)
            den = chebyshev(k, 2 / edge - 1)
            assert float(den) + 1e-13 >= cosh(z)
            for x in mesh:
                p = chebyshev(k, 2*x/edge - 1) / den
                exact = 1 - 1 / den**2
                assert 1 - p*p >= exact * min(1, n*(1-x)) >= exact*(1-x**n)
                total += 1
    return total


def colors():
    for order in permutations(range(8)):
        # Colors 6 and 7 are temporal. Immediate repeats are projections.
        steps = order + order[::-1]
        for k in (1, 3):
            sequence = steps * k
            count = sum(c < 6 and (i == 0 or c != sequence[i-1])
                        for i, c in enumerate(sequence))
            assert count <= 12*k
            if order[0] < 6 and order[-1] < 6:
                assert count == 10*k + 1


def rates():
    z0 = acosh(sqrt(3))
    assert abs(tanh(z0)**2 - 2/3) < 1e-14
    for c in (0.01, 0.15, 0.5, 0.95, 1.0):
        rho = sqrt(1-c*c)
        def rate(z):
            return -log1p(-(1-rho) * tanh(z)**2) / z
        trial = max(rate(i/100) for i in range(1, 501))
        assert trial <= 2
        assert trial >= rate(z0) - 1e-5
        assert rate(z0) / 12 > -log1p(-(1-rho)*2/3) / 96


if __name__ == "__main__":
    print("Exact polynomial points", chord_checks())
    colors()
    rates()
    print("SH127 passed all 40320 orders and five rate checks")
