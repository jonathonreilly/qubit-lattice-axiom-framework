"""DS174i scalar shifts and exact arithmetic of the XR/LT margins."""
from fractions import Fraction as Q

import numpy as np


def shift(x, axis, offset=1):
    return np.roll(x, -offset, axis=axis)


def walk(x, axes, count):
    for _ in range(count):
        x = x + sum(shift(x, i) + shift(x, i, -1) - 2 * x for i in axes) / 20
    return x


def green(x, axes, k):
    out = np.zeros_like(x)
    for _ in range(k):
        out += x / 20
        x = walk(x, axes, 1)
    return out


# One component of d_perp^* and D. Work on a periodic test lattice.
all_axes, transverse = range(4), range(1, 4)
field = np.random.default_rng(1741).normal(size=(9,) * 4)
errors, wrong = [], []
for k in (2, 3, 4):
    m = k**3
    for j in transverse:
        direct = green(shift(field, j, -1) - field, transverse, k)
        u = green(shift(direct, 0) - shift(direct, 0, -1), all_axes, k)
        left = walk(field, all_axes, m // 2)
        left = shift(left, j, -1) - left
        both = walk(left, all_axes, m - m // 2)
        expected_a = green(both, transverse, k)
        both = shift(both, 0) - shift(both, 0, -1)
        expected_u = green(green(both, all_axes, k), transverse, k)
        errors.extend([np.max(abs(walk(direct, all_axes, m) - expected_a)),
                       np.max(abs(walk(u, all_axes, m) - expected_u))])
        wrong.append(np.max(abs(expected_u - green(expected_a, all_axes, k))))
assert max(errors) < 1e-13 and min(wrong) > 1e-7
print("commutations", len(errors), "max error", max(errors),
      "min error dropping D", min(wrong))

finite, volume, late = Q(1, 16), Q(3, 25), Q(1, 8)
for excess in (finite, volume, late):
    j = 18 + excess
    # Avoid rounding powers when rechecking the trace term.
    theta = -18 - j
    r0 = Q("9.1")
    assert j / 2 < r0
    mixed = 2 * excess + r0 - 18 + 4
    op = excess - 18 + 3 + r0
    hs = excess + 2
    assert max(mixed, op) + 2 * hs < 0
    trace = 2 * j + theta - 18 + 3 + hs
    assert trace == excess - 18 + 3 + hs and trace < -12
    nu = Q(3, 4) if excess == finite else Q("0.51")
    eta = max(-18 + j * nu, -18 + 2 * 4)
    assert 2 + eta / 2 + 2 * excess < 0
    print("excess", excess, "first trace exponent", trace, "column", eta)
assert 4 + 3 - 18 + 8 == -3
assert (1 - Q("0.51")) / 2 - 2 * volume == Q("0.005")
assert (1 - Q("0.75")) / 2 == 2 * finite
assert Q(1, 4) == 72 * Q(1, 288)
for p, path in ((Q(150, 151), Q("0.51")), (Q(144, 145), Q("0.509"))):
    margin = Q(7, 20) - (path + Q(5, 6) - p)
    assert margin > 0
    assert p - Q("0.85") > Q("0.14") and p - Q("0.86") > Q("0.13")
    print("AV margin", margin, "at", p)
# The unadjusted path exponent would cross the limiting threshold.
assert Q("0.51") + Q(5, 6) - Q(144, 145) > Q(7, 20)
