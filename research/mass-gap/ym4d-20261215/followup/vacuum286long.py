"""LV286. Rational geometry, thresholds and pressure controls."""
from fractions import Fraction as F
from itertools import product


def secant_factor(a):
    d = F(0)
    for _ in range(3):
        d = (d+a)/(1-a)
    assert d == (1-a)**(-3)-1
    return d


def main():
    a, L = F(13, 64), 128
    assert a * L == 26 and F(1, L) <= F(1, 8)
    assert F(1, 4) - F(1, L) >= F(1, 8)
    assert 0 < secant_factor(a) == F(64**3, 51**3)-1 < 1
    assert secant_factor(F(1, 2)) == 7
    assert secant_factor(F(211, 1024)) < 1 < secant_factor(F(212, 1024))
    print("cell geometry and ordinary pressure factors verified")

    for h_exp, count in product((F(1, 2), F(2, 3), F(9, 10)), range(27)):
        good, bad = h_exp**count, h_exp**(26-count)
        assert good+bad <= 1+h_exp**26
    # A constant quarter coefficient gives the wrong monotonicity.
    assert F(1, 4) < 1 and F(1, 4)**2 < F(1, 4)
    # Symmetric twist table at each choice of the reference direction.
    eps = F(1, 16)
    ordinary = 8-7*eps
    assert (ordinary+7*eps)/8 == 1 and ordinary > 2
    # At b>1 use z=exp(a*C/b), (5) becomes z+z**(-b).
    assert F(3, 2)+F(3, 2)**(-7) < 2
    print("penalties and three adverse threshold controls verified")


    a = F(29, 128)
    assert a * 256 == 58 and 2*a < 1
    A = a / ((1 - 2*a) * (1-a)**2)
    B, b = (1-a)**(-2)-1, secant_factor(a)
    def H(d, x):
        return 1-d + (1+d)*x/2 - d*x*x/3
    x = F(13, 80)
    assert H(b, x) > 0 and H(B, x)-4*A*x > 0
    assert b < 3 and (1+B)/2 < 4*A
    print("later long-axis period and crossed square sum verified")

if __name__ == "__main__":
    main()
