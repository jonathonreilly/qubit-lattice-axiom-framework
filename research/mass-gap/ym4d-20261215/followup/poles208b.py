"""Exact finite controls for the scalar, crossed product and mass packets.

All calculations use integer or rational arithmetic. A compact mass interval
is used only for a finite adverse example. These tests do not verify Wilson
inputs, the diagonal limits or approximation on the unbounded half-line.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod


AXES = tuple(range(4))
PAIRS = tuple(combinations(AXES, 2))
ZERO = (0, 0, 0, 0)


def shift(a, i, n):
    return a[:i] + (a[i] + n,) + a[i + 1:]


def green_series(order):
    # Taylor coefficients of 4 pi^2 G(e_0+y) by triangular inversion
    # of (1 + 2 y_0 + |y|^2) G_scaled = 1.
    values = {ZERO: 1}
    for degree in range(1, order + 1):
        for i in range(degree + 1):
            for j in range(degree + 1 - i):
                for k in range(degree + 1 - i - j):
                    a = (i, j, k, degree - i - j - k)
                    values[a] = -2 * values.get(shift(a, 0, -1), 0)
                    values[a] -= sum(values.get(shift(a, q, -2), 0)
                                     for q in AXES)
    return values


def curl_series(first, second, green, order):
    # Apply the exterior derivatives at opposite ends. Units are pi^2 C.
    out = {}
    for a in green:
        if sum(a) > order:
            continue
        value = 0
        for i, j in product(range(2), repeat=2):
            if first[1-i] != second[1-j]:
                continue
            u, v = first[i], second[j]
            b = shift(a, u, 1)
            c = shift(b, v, 1)
            value -= (-1)**(i+j) * b[u] * c[v] * green[c]
        if value:
            out[a] = F(value, 4)
    return out


def laplace_product_at_zero(column, n, reflected):
    # Explicit polynomial multiplication and differentiation at 0.
    value = 0
    for a in product(range(n + 1), repeat=4):
        if sum(a) != n:
            continue
        target = tuple(2 * k for k in a)
        weight = factorial(n) * prod(factorial(k) for k in target)
        weight //= prod(factorial(k) for k in a)
        for part in column:
            for b, v in part.items():
                c = tuple(k - j for k, j in zip(target, b))
                if c in part:
                    term = weight * v * part[c]
                    value += -term if reflected and sum(c) % 2 else term
    return value


def heat_moment(n):
    # Integrate s^(n+2) first in the 4D heat kernel, then u via y=1/(4u).
    # At unit Euclidean distance this is pi^2 times the moment.
    return F(factorial(n + 2) * 4**(n + 4) * factorial(n + 3), 16)


def maxwell_coefficients():
    order = 8
    green = green_series(order + 2)
    matrix = [[curl_series(i, j, green, order) for j in PAIRS] for i in PAIRS]
    for i, j in product(range(6), repeat=2):
        sign = -1 if 0 in PAIRS[i] else 1
        assert matrix[i][j].get(ZERO, 0) == sign * int(i == j)
    squared = sum(part.get(ZERO, 0)**2 for row in matrix for part in row)
    assert F(16, 3) * 3 * 2 * squared == heat_moment(0)
    assert F(16, 3) * 3 * squared != heat_moment(0)  # missing Wick pairing
    column = [row[PAIRS.index((1, 2))] for row in matrix]
    for n in range(order // 2 + 1):
        direct = laplace_product_at_zero(column, n, False)
        crossed = laplace_product_at_zero(column, n, True)
        assert direct == heat_moment(n) / heat_moment(0)
        assert crossed == (-1)**n * direct
        if n % 2:
            assert crossed != direct


def gaussian_tilt():
    # Condition X and the two exterior coordinates successively on noisy
    # observations with noise variance 1, using only rank-one updates.
    v, r = F(1), F(1, 4)
    d = v + 1
    for a, b in [(F(1, 3), F(1, 5)), (F(-1, 4), F(1, 3))]:
        covariance = [[F(1), a, b], [a, v, r], [b, r, v]]
        for k in (1, 2):
            old = covariance
            covariance = [[old[i][j] - old[i][k]*old[k][j]/(1 + old[k][k])
                           for j in range(3)] for i in range(3)]
        change = covariance[0][0] - 1
        assert change == (2*r*a*b - d*(a*a + b*b))/(d*d - r*r)
        assert change != -d*(a*a + b*b)/(d*d - r*r)


def integrate_power(exponent, sign, degree):
    # Integral from 0 to 1 of s^degree (1+sign*s)^exponent.
    return sum(F(comb(exponent, k) * sign**k, degree + k + 1)
               for k in range(exponent + 1))


def endpoint_and_mixed():
    # Compact control only. P(s)=(1-s)^(2k) and mass weight s^2.
    previous = None
    for k in (1, 2, 4, 8, 16, 32):
        norm2 = integrate_power(4*k, -1, 2)
        mean = integrate_power(4*k, -1, 3) / norm2
        assert norm2 == F(2, (4*k + 1)*(4*k + 2)*(4*k + 3))
        assert mean == F(3, 4*k + 4)
        assert mean != F(1, 4*k + 2)  # omitting the s^2 density
        direct = integrate_power(2*k, -1, 2)
        crossed = integrate_power(2*k, 1, 2)
        assert direct**2 <= norm2/3
        assert crossed >= F(3, 2)**(2*k)/8
        mixed = crossed/4 - 2*direct
        if k >= 2:
            assert mixed > 0
            assert direct/4 - 2*direct < 0  # wrong crossed sign
            if previous is not None:
                assert mixed**2/norm2 > previous
            previous = mixed**2/norm2


def binary_packets():
    # Disjoint words shrink to one mass. The weighted Gram matrix is
    # diagonal at each stage, before normalizing its positive diagonal.
    for base in (F(0), F(5, 3)):
        for depth in (1, 3, 5):
            n = 2**depth
            cells = [(base + F(i, n*n), base + F(i + 1, n*n)) for i in range(n)]
            for i, j in product(range(n), repeat=2):
                a = max(cells[i][0], cells[j][0])
                b = min(cells[i][1], cells[j][1])
                overlap = max(F(0), (b**3 - a**3)/3)
                assert (overlap > 0) == (i == j)
                if overlap:
                    mean = (b**4 - a**4)/(4*overlap)
                    assert base < mean < base + F(1, n)


if __name__ == "__main__":
    maxwell_coefficients()
    gaussian_tilt()
    endpoint_and_mixed()
    binary_packets()
    print("Exact Maxwell, crossed derivatives, tilt, endpoint and packet controls passed.")
