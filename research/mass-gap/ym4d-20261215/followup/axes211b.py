"""Small exact and floating-point tests for AX211b. No field simulation."""
from cmath import exp
from fractions import Fraction as Q
from itertools import permutations
from math import asin, sinh
from collections import Counter


def f(a, d):
    return sum((1-a*(a+s*d))/(1+(a+s*d)**2) for s in [-1, 1])/2


def check_multiplier():
    for i in range(-18, 19):
        for j in range(-18, 19):
            a, d = Q(i, 18), Q(j, 18)
            s, z = a*a+d*d, (a*a-d*d)**2
            assert f(a, d)+f(d, a) == (2+s-z)/(1+2*s+z)
            assert f(a, d)+f(d, a) >= Q(1, 2)
    assert f(Q(1), Q(0)) == 0


def check_paths():
    # Test on arbitrary coordinate-labelled readings, not radial readings.
    for t in (1, 13, 84):
        terms = Counter()
        for i, j, k in permutations(range(3)):
            for sign in (-1, 1):
                x = [t]*3
                x[k] *= sign
                x[j] += 1
                terms[tuple(x)] += 1
                x[j] -= 1
                x[i] += 1
                terms[tuple(x)] -= 1
        assert set(terms.values()) == {0}


def check_tilts():
    def tilt(n, e, x, y):
        r = exp(-e)
        return sum((exp(1j*n*(x+t*y))*(exp(1j*x)-r) /
                    (1-r*exp(1j*(x+t*y)))).real for t in (-1, 1))/2
    tested = 0
    for n in (2, 7, 211, 1000):
        for scale in (1e-2, 1e-3):
            e = scale/n
            pmax = 2*asin(sinh(e/2))
            for i in range(-10, 11):
                for j in range(-10, 11):
                    x, y = pmax*i/10, pmax*j/10
                    a = tilt(n, e, x, y)+tilt(n, e, y, x)
                    b = f(x/e, y/e)+f(y/e, x/e)
                    assert abs(a-b) < 8*scale and a > .4
                    tested += 1
    return tested


if __name__ == "__main__":
    check_multiplier()
    check_paths()
    print("AX211b exact permutations and rational multiplier passed")
    print("small-energy tilts tested", check_tilts())
