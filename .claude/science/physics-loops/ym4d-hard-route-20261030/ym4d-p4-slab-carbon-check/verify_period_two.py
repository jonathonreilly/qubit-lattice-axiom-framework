"""Exact checks of the period-two Hessian and the finite witness in row 2074."""

from fractions import Fraction
from itertools import product


def multiply(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g,
            a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e)


def trace(*factors):
    result = (1, 0, 0, 0)
    for factor in factors:
        result = multiply(result, factor)
    return result[0]


def variations(x, y, upper, lower):
    y_star = (y[0], -y[1], -y[2], -y[3])
    axis = (0, 1, 0, 0)
    score = upper * trace(x, axis, y_star) - lower * trace(x, y_star, axis)
    curvature = (upper**2 + lower**2) * trace(x, y_star)
    curvature += 2 * upper * lower * trace(x, axis, y_star, axis)
    return score, curvature


def main():
    height = transverse_period = 128
    volume = 2 * transverse_period**2
    beta = Fraction(1, 12)
    basis = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    angular_sum = 0

    for layer in range(height):
        lower = layer - height // 2
        upper = lower + 1
        angular_sum += (upper + lower)**2
        for x, y in product(basis, repeat=2):
            score, curvature = variations(x, y, upper, lower)
            reverse_score, _ = variations(y, x, upper, lower)
            assert score + reverse_score == 0
            plane = x[0]*y[0] + x[1]*y[1]
            orthogonal = x[2]*y[2] + x[3]*y[3]
            assert curvature == plane + (upper + lower)**2 * orthogonal

    assert 3 * angular_sum == height * (height**2 - 1)
    # The hand proof uses exp(12 beta) = e < 3.
    correlation_floor = beta / (16 * 3)
    stiffness_floor = Fraction(volume - 2, volume) * correlation_floor
    stiffness_floor *= Fraction(angular_sum, height)
    sharp_upper = 1 + Fraction(height**2 - 1, 2 * volume)
    stated_upper = 1 + Fraction(5 * height**2 + 7, 3 * volume)
    assert stiffness_floor > 4 > 3 == 1 + Fraction(4 * height**2, volume)
    assert sharp_upper < Fraction(5, 4) and stated_upper < 2
    print("Period-two score, curvature, layer sum and bound comparisons passed.")


if __name__ == "__main__":
    main()
