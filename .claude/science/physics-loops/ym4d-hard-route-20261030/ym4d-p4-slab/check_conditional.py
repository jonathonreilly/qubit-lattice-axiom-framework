"""Exact check of the three-free-edge conditional at the identity exterior.

The plaquette coupling is one. Each of the other five staples per edge is
one. Compute with integer SU(2) character coefficients. No samples or
floating-point operations are used.
"""
from fractions import Fraction
from math import ceil, factorial, floor


def twice_one_plus_x(coefficients):
    """Multiply a character expansion by 2(1+x), x = half trace."""
    padded = [0, *coefficients, 0, 0]
    return [
        padded[index] + 2 * padded[index + 1] + padded[index + 2]
        for index in range(len(coefficients) + 1)
    ]


def scaled_taylor(strength, degree):
    """Return coefficients of 2^d d! times T_d(strength*(1+x))."""
    power = [1]
    total = [1]
    for order in range(1, degree + 1):
        power = [strength * entry for entry in twice_one_plus_x(power)]
        total = [2 * order * old + new for old, new in zip([*total, 0], power)]
    return total


def conditional_mean(degree):
    edge = scaled_taylor(5, degree)
    plate = scaled_taylor(1, degree)
    padded_plate = [0, *plate, 0]
    common = factorial(degree + 1)
    mass, twice_marked = 0, 0
    for index, coefficient in enumerate(edge):
        weight = coefficient ** 3 * (common // (index + 1)) ** 2
        mass += weight * plate[index]
        twice_marked += weight * (padded_plate[index] + padded_plate[index + 2])
    return Fraction(twice_marked, 2 * mass)


def main():
    degree = 31
    assert scaled_taylor(1, 2) == [21, 8, 1]
    mean = conditional_mean(degree)
    order = degree + 1
    error = 2 * Fraction(3 * 10 ** order + 2 ** order, factorial(order))
    lower, upper = mean - error, mean + error
    # Report an outward-rounded interval in units of 1/1000.
    left = floor(1000 * lower)
    right = ceil(1000 * upper)
    assert Fraction(left, 1000) < lower and upper < Fraction(right, 1000)
    assert 0 < lower <= upper and 17 * upper ** 2 < 8
    print(f"At beta=1 with identity exterior, {left}/1000 < mean plaquette < {right}/1000.")
    print("The upper endpoint before display rounding passes 17 * upper^2 < 8.")


if __name__ == "__main__":
    main()
