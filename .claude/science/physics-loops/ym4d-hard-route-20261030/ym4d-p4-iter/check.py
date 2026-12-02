"""Exact diagnostics for row 2071. The analytic proof does not call this file."""

from fractions import Fraction
from itertools import product


# Products of 1, i, j, k in signed one-based basis indices.
BASIS_PRODUCTS = (
    (1, 2, 3, 4),
    (2, -1, 4, -3),
    (3, -4, -1, 2),
    (4, 3, -2, -1),
)


def product_coefficients(left, right):
    result = [0, 0, 0, 0]
    for i, j in product(range(4), repeat=2):
        code = BASIS_PRODUCTS[i][j]
        result[abs(code) - 1] += left[i] * right[j] * (1 if code > 0 else -1)
    return tuple(result)


def check_rotation():
    for u, v in ((3, 4), (5, -12), (0, 1), (-1, 0)):
        norm = u*u + v*v
        cosine = u*u - v*v
        sine = 2*u*v
        expected = ((norm, 0, 0, 0), (0, norm, 0, 0),
                    (0, 0, cosine, sine), (0, 0, -sine, cosine))
        for i, row in enumerate(expected):
            unit = tuple(int(j == i) for j in range(4))
            left = product_coefficients((u, v, 0, 0), unit)
            assert product_coefficients(left, (u, -v, 0, 0)) == row


def check_stack():
    for parents in range(1, 129):
        for height in (1, 2, 4, 9):
            time_links = 2 * parents * height
            indices = range(height, time_links, 2 * height)
            speed_sum = sum((index - time_links // 2)**2 for index in indices)
            gain = Fraction(speed_sum, time_links)
            assert gain == Fraction(height * (parents**2 - 1), 6)
            if parents >= 2:
                assert gain >= Fraction(time_links, 8)
                assert gain / time_links**2 >= Fraction(1, 32 * height)


def check_dilations():
    for dilation in range(2, 10):
        for parents in range(1, 33):
            for height in (1, 2, 5):
                intervals = dilation * parents
                released = (k for k in range(1, intervals) if k % dilation)
                # Twice the speed also covers a half-integral time origin.
                squares = sum((height * (2*k - intervals))**2 for k in released)
                gain = Fraction(squares, 4 * height * intervals)
                expected = Fraction(height * (dilation-1) * (dilation*parents**2 - 2), 12)
                assert gain == expected
                if parents >= 2:
                    side = height * intervals
                    assert gain / side**2 >= Fraction(dilation-1, 16*dilation*height)


def check_six_rotations():
    basis = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    pairs = [tuple(a+b for a, b in zip(left, right))
             for i, left in enumerate(basis) for right in basis[:i]]
    for q in basis + pairs:
        norm_squared = sum(x*x for x in q)
        for cosine, sine in ((1, 0), (0, 1), (1, 1)):
            products = []
            for axis, sign in product(range(1, 4), (-1, 1)):
                rotation = [cosine, 0, 0, 0]
                rotation[axis] = sign * sine
                products.append(product_coefficients(rotation, q))
            for i, j in product(range(1, 4), repeat=2):
                observed = sum(v[i]*v[j] for v in products)
                expected = (6*cosine**2*q[i]*q[j]
                            + 2*sine**2*(int(i == j)*norm_squared - q[i]*q[j]))
                assert observed == expected


if __name__ == "__main__":
    check_rotation()
    check_six_rotations()
    check_stack()
    check_dilations()
    print("Quaternion harmonics, six-axis moments and integer-dilation stack factors passed in exact arithmetic.")
