"""Exact arithmetic accompanying the written proof for FINISH row 2137."""

from fractions import Fraction
from math import comb


def partial_normalizer(u, degree):
    """Sum (-u)^k / (k! (k+1)!) through the given degree."""
    term = Fraction(1)
    total = term
    for k in range(1, degree + 1):
        term *= -u / (k * (k + 1))
        total += term
    return total


def main():
    moments = [Fraction(comb(2 * k, k), (k + 1) * 4**k) for k in range(6)]
    assert moments[0] == 1 and moments[1] == Fraction(1, 4)
    assert moments[5] == Fraction(21, 512)
    assert 4 * moments[1] == 1
    print("Haar M2, M10, squared fundamental character norm:",
          moments[1], moments[5], 4 * moments[1])

    # F(u) = H(-4u). The note proves decrease up to u = 15/4.
    lower_alpha, upper_alpha = 14, 15
    lower_sign = partial_normalizer(Fraction(lower_alpha, 4), 5)
    upper_sign = partial_normalizer(Fraction(upper_alpha, 4), 4)
    assert lower_sign > 0 and upper_sign == Fraction(-11, 16384)
    print("F(7/2) >= S5(7/2) =", lower_sign)
    print("F(15/4) <= S4(15/4) =", upper_sign)
    print("beta     strict lower L     strict upper L     test")
    for beta in (Fraction(7, 10), Fraction(4, 5), Fraction(9, 10)):
        square = beta**2
        lower = 30 * square / (6 * square + upper_alpha)
        upper = 30 * square / (6 * square + lower_alpha)
        assert lower < upper
        if beta == Fraction(7, 10):
            assert upper < 1
            decision = "pass"
        else:
            assert lower > 1
            decision = "fail"
        print(f"{str(beta):8} {str(lower):18} {str(upper):18} {decision}")


if __name__ == "__main__":
    main()
