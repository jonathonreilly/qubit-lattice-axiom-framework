"""Exact rotation tests for the localized sweep bound.

Use rational points on the unit circle. The test computes
the six averages directly as a polynomial in a complex number.
"""
from fractions import Fraction as F


def mul(z, w):
    a, b = z
    c, d = w
    return (a*c-b*d, a*d+b*c)


def check(z):
    a, b = z
    assert a*a+b*b == 1
    eigen = (1+a)/2
    value = F(1)
    total = F()
    left = right = F()
    for k in range(5):
        n = 2**k
        power = (F(1), F(0))
        x = y = F()
        for _ in range(n):
            x += power[0]
            y += power[1]
            power = mul(power, z)
        averaged = ((x*x+y*y)/n**2)**6
        for j in range(0 if k == 0 else (n//2)**2, n*n):
            total += ((j+1)**6-j**6)*value
            value *= eigen
        assert n**12*averaged <= 150*total
        left += n**9*averaged
        right += n**9*value
        assert left <= 150*1024*(1+right)
    print(z, "five scales checked")


if __name__ == "__main__":
    for numerator, denominator in ((1, 1), (-1, 1), (3, 5), (-7, 25), (399, 401)):
        c = F(numerator, denominator)
        s = {1: 0, 5: 4, 25: 24, 401: 40}[denominator]
        check((c, F(s, denominator)))
