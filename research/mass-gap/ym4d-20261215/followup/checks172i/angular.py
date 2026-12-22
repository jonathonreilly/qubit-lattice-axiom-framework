"""Exact SU(2) square coefficients and a finite exterior-edge multiplier test."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, factorial, exp


@cache
def moment(n):
    if n % 2:
        return Q(0)
    return Q(comb(n, n//2), (n//2+1) * 2**n)


@cache
def insert(poly, m):
    """Integrate Re(u)^m poly(Re(vu)) over Haar u, in powers of Re(v).
    For fixed scalar parts x,y the quaternion product has scalar part
    xy-sqrt((1-x^2)(1-y^2))*c with c uniform on [-1,1].
    """
    result = [Q(0)] * len(poly)
    for n, coefficient in enumerate(poly):
        if not coefficient:
            continue
        for k in range(n//2+1):
            p = n-2*k
            radial = sum((-1)**i * comb(k, i)*moment(m+p+2*i) for i in range(k+1))
            term = coefficient * Q(comb(n, 2*k), 2*k+1) * radial
            for i in range(k+1):
                result[p+2*i] += term * (-1)**i * comb(k, i)
    return tuple(result)


@cache
def character_moment(l, m):
    # Paired with the normalized character U_l/(l+1).
    return sum(Q((-1)**i * comb(l-i, i) * 2**(l-2*i), l+1) * moment(m+l-2*i)
               for i in range(l//2+1))


def square():
    tests = nonzero = 0
    for powers in product(range(7), repeat=4):
        poly = (Q(0),)*powers[0] + (Q(1),)
        for m in powers[1:]:
            poly = insert(poly, m)
        for l in range(1, 7):
            actual = sum(c * character_moment(l, i) for i, c in enumerate(poly))
            expected = Q(1)
            for m in powers:
                expected *= character_moment(l, m)
            assert expected == actual
            if min(powers) < l:
                assert not actual
            if powers == (l,)*4:
                assert actual == Q(1, (2**l*(l+1))**4)
                # A triangular path would already contribute at exterior degree 2l.
                tri = insert(insert((Q(0),)*l+(Q(1),), l), l)
                assert sum(c * character_moment(l, i) for i, c in enumerate(tri)) > 0
            tests += 1
            nonzero += bool(actual)
    print(f"square identities={tests} nonzero={nonzero} shorter paths detected=6")


def edge():
    # Angular cost of restricting the temporal and one exterior slot to the diagonal.
    # Test the exact factorial quotient in CL before larger exponential bounds.
    tests = 0
    for k in range(24):
        for degrees in product(range(4), repeat=4):
            d = sum(degrees)
            price = Q(factorial(k+d+1), factorial(k+1))
            for i in degrees:
                price /= factorial(i+1)
            assert price <= 4**d * comb(k+d+1, d)
            for eps in (0.5, 0.1, 0.001):
                assert comb(k+d+1, d) <= exp(eps*(k+1)) * (2/eps)**d
            tests += 1
    # For exterior degree one, no spare power, the factorial ratio is unbounded.
    prices = [Q(factorial(k+2), 2*factorial(k+1)) for k in (1, 100, 1000)]
    assert prices == [Q(3, 2), 51, 501]
    print(f"collar degree lists={tests} degree-one ratios={[float(x) for x in prices]}")


if __name__ == "__main__":
    square()
    edge()
