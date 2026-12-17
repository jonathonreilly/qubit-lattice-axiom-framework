"""TH46 deterministic checks. Finite sign controls and scalar margins only."""

from fractions import Fraction as Q
from itertools import product
from math import cos, exp, log, pi, sin


def sign(a, e):
    return (-1) ** ((a & e).bit_count())


def arc(x, y, r, j):
    return (1 + (-1) ** (x ^ y) * r**j) / 2


def fourier_swap():
    # Three commuting flip bits and a neutral bit. Counting measure.
    t = 4
    rates = (Q(7, 8), Q(5, 6), Q(9, 10), Q(2, 3))

    def kernel(x, y, j):
        ans = Q(1)
        for i, r in enumerate(rates):
            ans *= arc((x >> i) & 1, (y >> i) & 1, r, j)
        return ans

    chars = range(8)
    states = range(16)
    twists = [sum(kernel(x, x ^ a, t) for x in states) for a in chars]
    heat = [sum(sign(a, e) * twists[a] for a in chars) / 8 for e in chars]
    for e in chars:
        expected = 1 + rates[-1] ** t
        for i, r in enumerate(rates[:3]):
            if e & (1 << i):
                expected *= r**t
        assert heat[e] == expected
        assert heat[0] - heat[e] == sum(
            twists[a] for a in chars if sign(a, e) < 0
        ) / 4
    # A common draw with an independently uniform second endpoint flip.
    mass = Q(0)
    for x, y in product(states, repeat=2):
        k = arc(x >> 3, y >> 3, rates[-1], t // 2) / 8
        joint = sum(kernel(x, y ^ a, t // 2) * k for a in chars) / 8
        assert joint == k**2
        mass += joint
    assert mass == heat[0]
    # After projection the eight sign choices at each endpoint cancel.
    swap = Q(0)
    for x, y, w, z in product(range(2), repeat=4):
        k = lambda a, b: arc(a, b, rates[-1], t // 2)
        u, v = k(x, y) * k(w, z), k(x, z) * k(w, y)
        swap += u**2 * (2 * u * v) / (u**2 + v**2)
    p = swap / mass**2
    assert p == (1 + rates[-1] ** (2 * t)) / heat[0] ** 2
    assert 1 / mass**2 < p < 1 / mass
    # A duplicated circle has swap one regardless of this deficit.
    print("Fourier and independently randomized endpoints, neutral swap =", p)


def bootstrap():
    # A tiny neutral excess plus nearly frozen charge bits. Their deviations
    # from one enter the measured total. Exercise the quadratic branch.
    for k in range(8, 32):
        u = Q(1, 2**k)
        r = 1 - u**2 / 8
        total = (1 + u) * (1 + r) ** 3
        delta = total / 8 - 1
        assert 0 < delta < u
        assert u <= 8 * delta + 7 * u**2
        assert u <= 16 * delta
        assert all((1 + u**2) * r ** (2 * e) >= 1 - u**2 for e in range(4))
    # Without the preliminary small branch an extra neutral bit passes
    # u <= 8 delta + 7 u^2 even when delta vanishes.
    assert 1 <= 7 * 1**2
    count = [0, 0]
    s = 16
    for n in range(s, 510, 2):
        for b in range(s // 4, 2 * n + 1):
            v = s
            while 2 * v <= min(n, 4 * b):
                v *= 2
            assert 4 * b >= v
            late = 2 * b > v
            if late:
                assert n < 2 * v
                assert 128 ** (2 * b / v) * (128.0**-2) ** (4 * b / v) <= 1
            else:
                assert 4 * b <= 2 * v and 8 * (n / v) ** 3 <= (n / b) ** 3
            count[late] += 1
    print("Quadratic absorption, period cases =", *count)


def calibration():
    # Quadrature independent of the closed expression. Grid for diagnostics.
    def spherical(x):
        return (sin(x) - x * cos(x)) / x**2

    for x in (0.2, 1.1, 2.1, 3.0, 8.2):
        n = 10000
        mean = sum((i + 0.5) / n * sin(x * (i + 0.5) / n) for i in range(n)) / n
        assert abs(mean - spherical(x)) < 1e-7
    a = max(spherical(i / 10000) ** 2 for i in range(1, 70001))
    assert 0.19 < a < (1 + 1 / pi) / 6
    sigma, x = 1 / 8, 0.43
    limit = (x**sigma - 1) / (sigma * log(x))
    vals = []
    for m in (64, 256, 1024):
        j = int(sigma * m)
        vals.append(sum(x ** (i / m) for i in range(j + 1)) / (j + 1))
    assert 1 > vals[0] > vals[1] > vals[2] > limit
    print("Spherical maximum on grid, time average limit = %.8f %.8f" % (a, limit))


def controls():
    # Fixed mass, lowest massless oscillator, hidden bit and extra invariant.
    for length in (64, 256, 1024):
        tau = 4 * log(length)
        assert -log(1 - exp(-tau)) < 2 * length**-4
        assert -log(1 - exp(-pi / 2)) > 0.2
        e = exp(-tau / length**2)
        assert log(1 + e) > 0.69
        z = Q(3, 5)
        for bit in (Q(1), Q(9999, 10000)):
            assert ((1 - z) * (1 + bit)) / ((1 + z) * (1 + bit)) == (1 - z) / (1 + z)
    print("Massive, massless, hidden slow, static controls passed")


if __name__ == "__main__":
    fourier_swap()
    bootstrap()
    calibration()
    controls()
