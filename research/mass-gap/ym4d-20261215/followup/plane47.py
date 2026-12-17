"""CP47. Finite scalar checks only. Common denominators keep arithmetic exact."""
from fractions import Fraction
from math import comb


def stencils():
    for order in range(0, 9, 2):
        trial = sum(c * (i**order - (2*i)**order)
                    for c, i in zip((4096, -1344, 84, -1), (1, 2, 4, 8)))
        raw = sum((-1 if i % 2 else 1) * comb(8, i+4) * i**order
                  for i in range(-4, 5))
        assert (trial != 0) == (raw != 0) == (order == 8)
    # Changing the last sign spoils the quadratic cancellation.
    assert sum(c*(i**2-(2*i)**2)
               for c, i in zip((4096, -1344, 84, 1), (1, 2, 4, 8))) != 0
    print("Both symmetric stencils have exact order eight. Last-sign error caught.")


def mode(d, n, a):
    h = 8*d
    numerator, denominator = a.as_integer_ratio()
    # Values below all have the common clearing factor denominator**(2*n-2*d).
    N = 2*n-2*d
    powers = [numerator**i * denominator**(N-i) for i in range(N+1)]

    def corr(s):
        return powers[s-d]+powers[N-(s-d)]

    def diff(i):
        return corr(i*h) - corr(2*i*h)

    d1 = diff(1)
    assert d1 >= 0 and 4096*d1-1344*diff(2)+84*diff(4)-diff(8) >= 1400*d1
    assert all(0 <= diff(2*i) <= 2*diff(i) for i in (1, 2, 4))
    odd = -2*sum((-1)**i * comb(8, 4+i) * corr(i*h) for i in range(1, 5))
    assert odd >= 0
    # Reversing the sign of odd off-contact correlations invalidates the bound.
    if a > 0:
        assert -odd < 0
    for s in range(d, n+1):
        assert h*(corr(h)-corr(s)) <= max(h, s-h)*d1
    return n-d+1


def check():
    stencils()
    count = 0
    for d in (2, 4, 6):
        h = 8*d
        for n in (18*h+3, 21*h+8):
            for a in (Fraction(0), Fraction(1, 2), Fraction(99, 100),
                      Fraction(1), Fraction(99999, 100000)):
                count += mode(d, n, a)
    assert count == 18795
    print("Exact lag comparisons", count)
    print("Lower bound 1400, odd sign and contact endpoint passed. Reversed sign caught.")


if __name__ == "__main__":
    check()
