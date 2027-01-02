"""Replay rational enclosures for row 2106. Uses only the Python standard library."""

from fractions import Fraction as Q
from math import ceil, comb, floor
import sys


def positive_series(argument, ratio, terms=40):
    """Enclose a positive series with initial term one and decreasing ratios."""
    term = total = Q(1)
    for k in range(terms):
        term *= ratio(argument, k)
        total += term
    next_term = term * ratio(argument, terms)
    later_ratio = ratio(argument, terms + 1)
    assert 0 <= later_ratio < 1
    return total, total + next_term / (1 - later_ratio)


def exp_bounds(x):
    assert x >= 0
    return positive_series(x, lambda a, k: a / (k + 1))


def haar_bounds(x):
    return positive_series(x * x / 4, lambda a, k: a / ((k + 1) * (k + 2)))


def square(b):
    e_lo, e_hi = exp_bounds(2 * b)
    f_lo, f_hi = haar_bounds(b)
    return 1 - 1 / (e_lo * f_lo**2), 1 - 1 / (e_hi * f_hi**2)


def four_cell(b):
    lo, _ = square(b)
    _, e_hi = exp_bounds(2 * b)
    f2_lo, _ = haar_bounds(2 * b)
    _, f3_hi = haar_bounds(3 * b)
    return lo, 1 - (f2_lo / f3_hi)**2 / e_hi


def decimal_enclosure(bounds, digits):
    scale = 10**digits
    lo, hi = bounds
    a = floor(lo * scale)
    b = ceil(hi * scale)
    return f"[{a}/{scale}, {b}/{scale}]"


def falsifier():
    for beta in (Q(1, 4), Q(2, 5), Q(1, 2)):
        one = square(beta)
        cell = four_cell(beta)
        assert cell[0] > Q(1, 3)
        print(f"beta {beta}: square {decimal_enclosure(one, 6)}, "
              f"unit four-cell {decimal_enclosure(cell, 6)}")


def eighth_mark_moment(b):
    """Signed binomial formula for q_8(b)^8. Enclose each summand first."""
    lo = hi = Q(0)
    for j in range(9):
        f_lo, f_hi = haar_bounds((6 - j) * b)
        e_lo, e_hi = exp_bounds(2 * j * b)
        lower = comb(8, j) * f_lo**2 / e_hi
        upper = comb(8, j) * f_hi**2 / e_lo
        if j % 2:
            lo -= upper
            hi -= lower
        else:
            lo += lower
            hi += upper
    f_lo, f_hi = haar_bounds(6 * b)
    assert 0 <= hi
    return max(Q(0), lo) / f_hi**2, hi / f_lo**2


def enclose_root(function, threshold, scale=10**9):
    """Find adjacent grid points strictly on opposite sides, using rationals."""
    left, right = 0, scale
    assert function(Q(left, scale))[1] < threshold
    assert function(Q(right, scale))[0] > threshold
    while right - left > 1:
        middle = (left + right) // 2
        lo, hi = function(Q(middle, scale))
        if hi < threshold:
            left = middle
        elif lo > threshold:
            right = middle
        else:
            raise ArithmeticError("Increase the series order at the undecided point")
    return f"({left}/{scale}, {right}/{scale})"


def endpoints():
    for label, q in (("printed rate, new count", Q(1, 3108)),
                     ("positive rate, new count", Q(1, 1554))):
        print(f"{label}: uniform {enclose_root(eighth_mark_moment, q**8)}, "
              f"square {enclose_root(square, q)}")
    for q in (Q(1, 6), Q(1, 3)):
        print(f"square ceiling for q={q}: {enclose_root(square, q)}")


if __name__ == "__main__":
    if sys.argv[1:] == ["falsifier"]:
        falsifier()
    elif sys.argv[1:] == ["endpoints"]:
        endpoints()
    else:
        raise SystemExit("Usage: python3 mark_bounds.py falsifier|endpoints")
