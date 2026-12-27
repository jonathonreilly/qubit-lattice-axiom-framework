"""Exact finite controls for the kinetic tilt and the long prefixes."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, isqrt


def multiply(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def conj(p):
    a, b, c, d = p
    return a, -b, -c, -d


def dot(p, q):
    return sum(a*b for a, b in zip(p, q))


def rotate():
    units = [tuple(F(x, 2) for x in t) for t in product((-1, 1), repeat=4)]
    wrong = 0
    for x, y in product(units, repeat=2):
        for a, b in [(3, 4), (8, 15), (20, 21)]:
            v = (0, F(a, b), 0, 0)
            d = F(isqrt(a*a + b*b), b)
            o = (1/d, v[1]/d, 0, 0)
            z = multiply(o, y)
            assert dot(z, z) == 1
            marked = dot(x, y) + dot(v, multiply(x, conj(y)))
            assert marked == d*dot(x, z)
            assert marked <= dot(x, z) + dot(v, v)/2
            wrong += marked > dot(x, multiply(y, o)) + dot(v, v)/2
    assert wrong > 0
    print("Quaternion tilt: exact rotations, reversed side fails")


def density():
    # Compare convolution and Haar pairing coefficients, before normalization.
    for l in range(9):
        for j in range(9):
            n = l + j
            pairs = comb(l+2*j, l)*factorial(l)*factorial(2*j)//(2**j*factorial(j))
            moment = F(pairs, factorial(l+2*j)*2**n*factorial(n+1))
            assert moment == F(1, 2**(l+2*j)*factorial(j)*factorial(n+1))
    # Exact truncated Fourier convolution and monotonicity of successive ratios.
    for t in [F(1, 2), F(1), F(4)]:
        a = [t**k/factorial(k) for k in range(23)]
        b = [sum(x*y for x, y in zip(a, a[k:])) for k in range(len(a))]
        assert all(x*z <= y*y for x, y, z in zip(b, b[1:], b[2:]))
        assert all(b[k+1]/b[1] <= (b[2]/b[1])**k for k in range(1, 22))
    print("Prefix: spherical coefficients and truncated log concavity")


if __name__ == "__main__":
    rotate()
    density()
