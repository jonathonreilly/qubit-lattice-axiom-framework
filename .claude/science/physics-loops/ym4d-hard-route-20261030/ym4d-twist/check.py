"""Exact diagnostics for the first Wilson centre-twist coefficient.

Each directed positive bond is labelled by its source and direction. In
particular the two parallel bonds of a period-two line remain distinct.
Only aggregate counts and exact fractions are printed.
"""

from fractions import Fraction
from itertools import product
from math import comb


def spherical_moment(order):
    # Integration by parts against (2/pi) sqrt(1-u^2) du.
    value = Fraction(1)
    for power in range(2, order + 1, 2):
        value *= Fraction(power - 1, power + 2)
    return value if order % 2 == 0 else Fraction(0)


def least_sheets(periods):
    length, width, depth, time = periods
    fibres = list(product(range(depth), range(time)))
    edges = {}

    def bit(site, axis):
        label = site, axis
        if label not in edges:
            edges[label] = len(edges)
        return 1 << edges[label]

    choices = []
    for i, j in product(range(length), range(width)):
        boundaries = []
        for k, t in fibres:
            here = i, j, k, t
            along_i = (i + 1) % length, j, k, t
            along_j = i, (j + 1) % width, k, t
            boundaries.append(bit(here, 0) ^ bit(along_i, 1)
                              ^ bit(along_j, 0) ^ bit(here, 1))
        choices.append(boundaries)
    count = 0
    for faces in product(*choices):
        boundary = 0
        for face in faces:
            boundary ^= face
        count += boundary == 0
    return count


def check_temporal_projection():
    even = (Fraction(1), Fraction(1, 2))
    odd = (Fraction(1, 3),)

    def traces(time):
        even_trace = sum(x ** time for x in even)
        odd_trace = sum(x ** time for x in odd)
        return even_trace + odd_trace, even_trace - odd_trace

    short, short_twist = traces(2)
    long, long_twist = traces(4)
    projected = (short + short_twist) / 2
    projected_long = (long + long_twist) / 2
    ratio = projected ** 2 / projected_long
    assert projected == Fraction(5, 4)
    assert projected_long == Fraction(17, 16)
    assert ratio == Fraction(25, 17)
    assert Fraction(1, 2) ** 2 <= ratio - 1
    spectator = Fraction(3, 5)
    factor_short = 1 + spectator ** 2
    factor_long = 1 + spectator ** 4
    assert (short_twist * factor_short) / (short * factor_short) == short_twist / short
    assert (projected * factor_short) ** 2 / (projected_long * factor_long) > ratio
    print(f"Projected traces={projected},{projected_long}; exp(two-time defect)={ratio}")


if __name__ == "__main__":
    assert spherical_moment(2) == Fraction(1, 4)
    assert spherical_moment(10) == Fraction(21, 512)
    # Independent form from the difference of adjacent binomial coefficients.
    for h in range(1, 6):
        catalan = comb(2 * h, h) - comb(2 * h, h - 1)
        assert spherical_moment(2 * h) == Fraction(catalan, 4 ** h)
    print("S^3 moments at orders 2 and 10:", spherical_moment(2), spherical_moment(10))
    cases = [
        ((2, 2, 2, 2), Fraction(-1, 32)),
        ((2, 2, 2, 4), Fraction(-1, 16)),
        ((2, 4, 2, 2), Fraction(-1, 8192)),
    ]
    for periods, expected in cases:
        area = periods[0] * periods[1]
        count = least_sheets(periods)
        euler_integral = Fraction(2 ** area, 2 ** (area + 2 * area))
        coefficient = -2 * count * euler_integral
        assert count == periods[2] * periods[3]
        assert coefficient == expected
        print(f"{periods}: sheets={count}, order={area}, ratio coefficient={coefficient}")
    check_temporal_projection()
