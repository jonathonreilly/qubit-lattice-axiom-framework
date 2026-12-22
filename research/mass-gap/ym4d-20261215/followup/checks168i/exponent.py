"""Rational interval check of the two-turn exponent with adverse controls."""
from fractions import Fraction as F


def growth(a):
    """Enclose 2**(a/2) with integer roots, independently of the log series."""
    # 2**(j/2**k) by iterated square roots with outward rounding.
    from math import isqrt
    scale = 10**24
    bits = 50
    num = (a.numerator << bits) // (2 * a.denominator)

    def approx(q, up):
        prod = scale
        rad = 2 * scale
        for k in range(bits - 1, -1, -1):
            rad = isqrt(rad * scale) + int(up)
            if (q >> k) & 1:
                prod = (prod * rad) // scale + int(up)
        return F(prod, scale)

    assert 0 < a < 1
    return approx(num, False), approx(num + 1, True)


def test(a, weight=4):
    lo, hi = growth(a)
    f = lambda x, y: 5*x*x - 4 - 2*y - weight*y/(3*a)
    return f(lo, hi), f(hi, lo)


def main():
    assert __debug__
    left, right = F(8187022, 10**7), F(8187023, 10**7)
    assert test(left)[1] < 0 < test(right)[0]
    assert test(F(3, 4))[1] < 0
    assert 5*growth(F(3, 4))[0]**2 > 4 + 2*growth(F(3, 4))[1]
    lo, hi = growth(F(1, 2))
    assert 5*lo**2 > 4 + 2*hi
    assert F(5, 8) < F(3, 4) and right-F(1, 4) < F(3, 4)
    assert growth(right)[1] < F(4, 3)
    # Dropping half the P term would incorrectly certify p=1/4.
    assert test(F(3, 4), weight=2)[0] > 0
    # Bulk degrees in TM: C and D each cost F, H costs F/2, X costs 2F.
    # The sum after cubing and dividing by sqrt(Y) must be 5/2 times log Y.
    for g_power in (2, 4):
        assert (4 + g_power + 4 == F(5, 2)*4) == (g_power == 2)
    # A flat nonzero list saturates one-turn moment interpolation.
    for spectrum in ([1, 1, 1, 0], [2, 1, 1, 0]):
        t, y, w = [sum(x**k for x in spectrum) for k in (1, 2, 4)]
        assert (t*t*w == y**3) == (spectrum[0] == 1)
        assert t*t*w >= y**3
    print("Endpoint intervals", *(tuple(float(y) for y in test(x)) for x in (left, right)))
    print("Transient, strict correction, half-cost and bulk controls passed.")


if __name__ == "__main__":
    main()
