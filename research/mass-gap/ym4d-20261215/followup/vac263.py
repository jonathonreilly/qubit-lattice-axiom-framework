"""Finite controls for VP263, run with python3 vac263.py. No Wilson data."""

from fractions import Fraction as Q
from itertools import permutations, product
from math import exp, log, pi, sqrt


def coefficients():
    a = Q(9, 32)
    # Recurrence (4) on the two formal log columns log(1+x^2), log(1+x).
    cols = [Q(0), Q(0)]
    for p in (2 * a, a, a):
        assert (64 * p).denominator == 1 and int(64 * p) % 2 == 0
        cols[int(p == a)] += 1
        cols = [c / (1 - p) for c in cols]
    A, B = (a * c for c in cols)
    assert A == a / ((1 - 2 * a) * (1 - a) ** 2)
    assert B == a * (2 - a) / (1 - a) ** 2
    b = A - (1 + B) / 2
    assert 1 - B >= Q(1, 16)
    assert 0 < b <= Q(7, 25)
    assert (1 + B + 2 * A) / 4 - b / 3 >= 1
    assert Q(7, 75) < Q(1, 9) and Q(1, 16) - Q(14, 225) > 0
    # Mutant with the shorter comparison in all axes fails at x = 1/8.
    loss = sum((1 - a) ** (-j) for j in range(1, 4))
    assert a * loss * log(9 / 8) > -log(7 / 8)
    assert sum(2**j for j in range(1, 4)) == 14
    C = 7 * log(7) / 4
    cutoff = 8 / 7 ** (7 / 8)
    assert abs(exp(C / 14) + exp(-C / 2) - cutoff) < 2e-15
    assert abs(exp(C / 14) / 14 - exp(-C / 2) / 2) < 2e-15
    assert (cutoff - 1) * cutoff**7 > 1  # separate from WV256 single side
    print("pressure coefficients", A, B, "half-period threshold", cutoff)


def cube_images():
    # Side 5 in units of one stride. Trim both end cells in every axis.
    # A signed image is the corresponding ordered pair of opposite corners.
    corners = tuple(product((0, 1), repeat=4))
    group = tuple(product(permutations(range(4)), corners))
    cells = tuple(product(range(1, 4), repeat=4))

    def image(g, p, side):
        perm, signs = g
        return tuple(side - p[i] if s else p[i] for i, s in zip(perm, signs))

    def mark(x):
        return sum((i + 1) * u**2 for i, u in enumerate(x))

    def values(move):
        def read(x):
            return mark(image(move, x, 5))

        # Precompute all corner readings before applying the orientation group.
        def value(a):
            b = tuple(1 - v for v in a)
            return sum(
                read(tuple(x + v for x, v in zip(c, a)))
                - read(tuple(x + v for x, v in zip(c, b)))
                for c in cells
            )

        by_corner = {a: value(a) for a in corners}
        return [by_corner[image(g, (0,) * 4, 1)] for g in group]

    original = values(group[0])
    for g in (group[1], group[45], group[237], group[-1]):
        assert sorted(original) == sorted(values(g))
    assert original[0] != values(group[1])[0]  # omitting the other orientations
    print("cube images", len(group), "trimmed grid", len(cells))


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]


def trpow(a, k):
    p = [[1, 0], [0, 1]]
    for _ in range(k):
        p = mul(p, a)
    return p[0][0] + p[1][1]


def column():
    # Reversible reset in symmetric coordinates. Rare-to-rare slab mark.
    z, d = Q(3, 4), Q(1, 1000000)
    for m in (6, 60, 600):
        u = [Q(m * m - 1, m * m + 1), Q(2 * m, m * m + 1)]
        assert sum(x * x for x in u) == 1
        t = [[z * (i == j) + (1 - z) * u[i] * u[j]
              for j in range(2)] for i in range(2)]
        kappa = t[1][1]
        a = [row[:] for row in t]
        a[1][1] *= d
        prob = u[1] ** 2 * kappa
        assert prob < 4 / Q(m * m)
        ray = sum(u[i] * a[i][j] * u[j] for i in range(2) for j in range(2))
        assert ray == 1 - (1 - d) * prob
        for k in (18, 32):
            assert trpow(t, k) == 1 + z**k
            assert trpow(a, k) <= trpow(t, k) - (1 - d**k) * kappa**k
            assert kappa**k >= z**k > 0
        if m == 6:
            assert a[0][0] * a[1][1] < a[0][1] ** 2
        # Off-diagonal mask has norms of both signs. Odd-power claim fails.
        off = [[0, t[0][1]], [t[0][1], 0]]
        assert trpow(off, 17) == 0 < t[0][1]**17
        assert trpow(off, 18) == 2 * t[0][1]**18
    print("rare column, negative eigenvalue and odd-power control passed")


def comparisons():
    assert trpow([[1, 0], [0, 1]], 18) == 2
    assert 1 + exp(-10 * 9 / 32) < 2
    assert 1 + exp(-10 / 2) < 8 / 7 ** (7 / 8)
    z = exp(-4 * pi / sqrt(3))
    assert ((1 + z) / (1 - z))**3 - 1 < log(8 / 7 ** (7 / 8))
    print("static, gapped and faster massless comparisons passed")


if __name__ == "__main__":
    coefficients()
    cube_images()
    column()
    comparisons()
