"""Rational enclosures for the two-frame comparison. Run with assertions."""
from fractions import Fraction as F
from math import factorial


def exp_power(x, a):
    """Enclose x**a for 1/36 <= x <= 36 and 0 < a <= 1."""
    assert F(1, 36) <= x <= 36 and 0 < a <= 1
    # Use reciprocal symmetry. log(x) = 2 atanh((x-1)/(x+1)).
    if x < 1:
        lo, hi = exp_power(1 / x, a)
        return 1 / hi, 1 / lo
    z = (x - 1) / (x + 1)
    partial = F(0)
    t = z
    for j in range(1, 601, 2):
        term = t / j
        partial += term
        t *= z * z
    error = t / (601 * (1 - z * z))
    scale = 10**20
    u = (scale * 2 * a * partial).__floor__()
    v = (scale * 2 * a * (partial + error)).__ceil__()
    assert 0 <= u <= v <= 4 * scale

    def poly(y):
        value = 1
        for k in range(48, 0, -1):
            value = 1 + value * F(y, scale * k)
        return value

    return poly(u), poly(v) + F(81 * 4**49, factorial(49))


def coefficient(p, t):
    # Absorb the conversion into each base before any rounding.
    a = 1 - p
    r = (1 - 2*t) / (4*t) + 1 / (2*a)
    terms = [(F(1, 2), t), (F(1, 2), 1-t), (r/3, 2*t)]
    sides = [F(0), F(0)]
    for weight, x in terms:
        lo, hi = exp_power(2*x*x, a/2)
        sides[0] += weight * lo
        sides[1] += weight * hi
    return sides


def certify():
    assert __debug__
    tests = [
        (F("0.14852032"), F(1, 6), -1),
        (F("0.14852033"), F(1, 6), 1),
        (F(7, 50), F(1, 2), 1),
        (F(7, 50), F(1, 6), -1),
        # Dropping the rotation length would incorrectly admit this larger power.
        (F(1, 5), F(1, 6), 1),
    ]
    for p, t, sign in tests:
        lo, hi = coefficient(p, t)
        assert hi - lo < F(1, 10**15)
        assert lo > 1 if sign > 0 else hi < 1
        if p == F(1, 5):
            assert hi**5 < 4
        scale = 10**10
        lower = ((lo - 1) * scale).__floor__()
        upper = ((hi - 1) * scale).__ceil__()
        print(p, t, "10^10 times excess in", lower, upper)


if __name__ == "__main__":
    certify()
