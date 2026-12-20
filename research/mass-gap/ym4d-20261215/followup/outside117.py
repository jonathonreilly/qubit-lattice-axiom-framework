"""Exact algebra checks for OR117. No field samples or analytic verification."""
from fractions import Fraction as Q
from math import prod


def moment(k):
    return prod(3 + 2 * j for j in range(k))


def weighted(k):
    return Q(moment(k + 2) - 6 * moment(k + 1) + 9 * moment(k), 6)


assert [weighted(i) for i in range(3)] == [1, 7, 75]
for a in [Q(3, 5), Q(4, 5), Q(9, 10)]:
    def radial(fn):
        return (a * fn(1) - 3 * fn(0),
                a * a * fn(2) - 10 * a * fn(1) + 15 * fn(0))
    g, h = radial(moment), radial(weighted)
    alpha = -(h[0] - g[0]) / g[0]
    z = [h[i] - g[i] + alpha * g[i] for i in range(2)]
    assert z == [0, 20 * a * (2 * a - 1)]
    assert h[0] - g[0] - alpha * g[0] != 0

# The two half-plane lists have different lower corners, equal center levels.
for side in range(64, 132, 2):
    b = 2 * (side // 16)
    for delta in range(1, side // 2 + 1):
        h = Q(delta, 2)
        if delta % 2:
            assert (h - Q(1, 2)).denominator == (h + Q(1, 2)).denominator == 1
            radius = Q(1, 2)
        else:
            assert h.denominator == 1
            radius = 1
        assert 0 <= h - radius <= h + radius < side // 2 - b
    # A full axial period is a normal shift plus the nontrivial tangent shift.
    assert (side // 2 + side // 2, -side // 2 + side // 2) == (side, 0)
    assert (side // 2, -side // 2) != (side, 0)
    j = side // 4
    for k in [j, (j + side // 2) % side]:
        assert min(k, side - k) >= side // 5

# One negative reflection component.  All entries of the empty kernel are
# positive.  The marked kernel is dominated entrywise by the empty one.
for b in [Q(1, 9), Q(1, 2), Q(9, 10)]:
    # Empty buffer [[1,b],[b,1]], far shift swaps columns.
    plain, shifted = 2 + 2 * b * b, 4 * b
    # A = [1,-1], A_empty = [1,1].
    v = [1 - b, b - 1]
    signed = 2 * v[0] * v[1]
    assert -2 * (plain - shifted) <= signed < 0
    assert sum(x * x for x in v) == -signed
print("OR117 radial, plane parity and shifted-kernel controls pass")

# Fractional padding and translation parity. Include sides 2 mod 4.
for side in range(64, 256, 2):
    p = 1 << ((side // 2).bit_length() - 1)
    for delta in range(1, side // 2 + 1):
        w = 1 if delta % 2 else 2
        left = (delta - w) // 2
        right = side // 2 - left - w
        pad = Q(side, p) - w
        assert 0 <= pad < 4 and right >= pad and left >= 0
        assert Q(left, side) + Q(1, p) + (right - pad) / side == Q(1, 2)
        assert (2 * (left + right - pad) / side) >= 1 - Q(8, side)
        # In turns, the two equal grid frequencies give an integral phase.
        a = Q(side // 4, side)
        assert (2 * a * (side // 2)).denominator == 1
        assert (a * (side // 2)).denominator != 1 or (side // 4) % 2 == 0

# For one geometric occupation, the shift sign is (-1)^occupation.
for x in [Q(1, 4), Q(1, 2), Q(3, 4)]:
    even_sum = 1 / (1 - x*x)
    odd_sum = x * even_sum
    twisted_ratio = (even_sum - odd_sum) / (even_sum + odd_sum)
    assert (1 - twisted_ratio) / 2 == x / (1 + x)
    assert twisted_ratio != 1
print("OR117 full-length padding and odd occupation controls pass")
