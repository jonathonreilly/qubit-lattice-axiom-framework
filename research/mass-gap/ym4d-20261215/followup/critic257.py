"""LV257. Finite spectral diagnostics only. Run with python3 -B -W error."""
from fractions import Fraction
from math import e, exp, log, log1p, pi, prod, sqrt


def cost(entries, aspect):
    return sum(x**aspect for x in entries)


def loss(entries):
    return sum(-x * log(x) for x in entries)


def extremum(s):
    return log(log(1 / s) / log1p(s)) / log1p(1 / s) - 1


def ordinary():
    # Locator only. The analytic result uses a supremum, not a rounded maximizer.
    q = max(extremum(i / 100000) for i in range(1, 100000))
    assert 0.73914 < 1 / (1 + q) < 0.73915
    assert cost([1 / 4, 1 / 4], .5) == 1
    assert cost([1 / 4, 1 / 4], .73) < .74
    assert cost([1], .73) == 1
    for alpha in (.5, .73, e / (1 + e), .73914):
        for i in range(1, 100):
            for d in (1, 3, 11, 63):
                entries = [(i / 101)**(1 / alpha)]
                entries += [((100 - i) / (101 * d))**(1 / alpha)] * d
                gamma = -log(max(entries))
                v = cost(entries, alpha)
                assert abs(v - 100 / 101) < 1e-13
                margin = (1 + sum(entries)) * gamma - loss(entries)
                assert margin >= (1 - v) * gamma - 1e-13
    # Deliberately beyond the endpoint with strict input below two.
    s, alpha = .043, .75
    t = (1 + s)**(-1 / alpha) * .9999
    entries = [t, t * s**(1 / alpha)]
    assert cost(entries, alpha) < 1
    assert loss(entries) / (1 + sum(entries)) > -log(t)
    return 1 / (1 + q)


def crossed():
    trials = 0
    for alpha in (.5, .55, 4 / 7):
        d = 1 - alpha
        for i in range(1, 100):
            x = [i / 100, i / 5000]
            z, v, gamma = 1 + sum(x), cost(x, alpha), -log(max(x))
            if z >= 2:
                continue
            for count in (6, 7, 8, 12):
                y = [3 * z / count] * count
                assert abs(sum(y) - 3 * z) < 1e-13 and max(y) <= 1
                k = (1 + v + cost(y, alpha)) / 4
                if k >= 2:
                    continue
                mean = (7 * loss(x) + 3 * loss(y)) / (16 * z)
                t = max(x)
                lower = 7 * d * gamma + 9 + 12 * t - 21 * t**d
                assert lower >= -1e-13
                lower += 12 * (2 - k) * t**d
                assert 16 * d * z * (gamma - mean) >= lower - 1e-12
                trials += 1
    assert trials > 100
    # The lower function in (2) can change sign beyond 4/7.
    g, d = .001, .4
    assert 7 * d * g + 9 + 12 * exp(-g) - 21 * exp(-d * g) < 0
    return trials


def full_period():
    # Compare the predecessor quotient to the exact entropy on two-value lists.
    for count, x in ((1, 1.0), (1, .9), (10**6, 1e-8), (32, .0001)):
        z = 1 + count * x
        h = log(z) - count * x * log(x) / z
        for n in (12, 120, 1200):
            upper = n * log1p(count * x**(1 - 1 / n)) - (n - 1) * log(z)
            assert upper >= h - 1e-12
            if count == 10**6:
                assert upper < log(2) and count * x**.73 > 1
        if x == 1:
            assert h == log(2)
    # Fourfold scaling contributes log(4), and common Perron powers cancel.
    for n in (8, 32):
        def weight(k):
            return 3**k + 2**k + 1
        base = Fraction(weight(n - 1)**n, weight(n)**(n - 1))
        scaled = Fraction((4 * 5**(n - 1) * weight(n - 1))**n,
                          (4 * 5**n * weight(n))**(n - 1))
        assert scaled == 4 * base
    # The fourth factor matters against a cubic upper.
    j0, r, w = 9, 7, 24
    for degree in (3, 4):
        a = prod(Fraction(j + degree, j) for j in range(j0 * r, j0 * w))
        b = prod(Fraction(j0 * w + k, j0 * r + k) for k in range(degree))
        assert a == b
        assert (a > Fraction(w, r)**3) == (degree == 4)
        if degree == 4:
            assert a >= Fraction(w, r + 3)**4
    w = 10**8
    assert w**4 > (r + 3)**4 * (15 * (2 * w - 1)**3 + 2)
    assert w**3 < (r + 3)**3 * 15 * (2 * w - 1)**3


def pressure_ratio():
    for ell in (2, 3, 10, 100, 1000):
        factor = (1 - Fraction(1, 2 * ell)) * (1 - Fraction(1, ell))**3
        ratios = [Fraction(1, 2 * ell)] + [Fraction(1, ell)] * 3
        assert factor == prod(1 - x for x in ratios)
        static = 1 - Fraction(1, 2 * ell**4)
        assert factor < static < 1
        # The partition 1 + exp(-V/256) has a unique dominant label.
        n = 8
        delta = log1p(exp(-n**4 / 512)) - log1p(exp(-(ell * n)**4 / 256)) / (2 * ell**4)
        assert delta < factor * log(2) / 2


def controls():
    # WV256's late massless majorant and an early lower from the inner cube.
    z = exp(-4 * pi / sqrt(3))
    assert ((1 + z) / (1 - z))**3 - 1 < log(2)
    for side in (10**6, 10**9, 10**12):
        radius = int(side / (160 * log(side)))
        count = (2 * radius + 1)**3 - 1
        soft = 8 * pi * sqrt(3) * radius / side
        early = count * log1p(exp(-soft * log(side)))
        massive = (2 * side + 1)**3 * exp(-4 * log(side))
        assert early > 1e-8 * (side / log(side))**3
        assert massive < 9 / side


if __name__ == "__main__":
    endpoint = ordinary()
    trials = crossed()
    full_period()
    pressure_ratio()
    controls()
    print(f"LV257 locator {endpoint:.8f}, {trials} crossed lists, controls passed")
