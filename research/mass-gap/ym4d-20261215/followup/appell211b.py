"""Finite diagnostics only. Python 3, exact arithmetic and NumPy."""
from itertools import permutations, product
from math import factorial
from fractions import Fraction as Q
import numpy as np


def cycles(s):
    vertices = list(product(range(s), repeat=3))

    def neighbors(x):
        for i in range(3):
            for sign in (-1, 1):
                yield x[:i]+((x[i]+sign) % s,)+x[i+1:]

    adj = {x: set(neighbors(x)) for x in vertices}
    # Count ordered simple four-cycles with specified start and orientation.
    count = sum(len((adj[z] & adj[x])-{y})
                for x in vertices for y in adj[x] for z in adj[y]-{x})
    return count//8


def tensor():
    def mul(x, y):
        return np.array([x[0]*y[0]-x[1:]@y[1:],
                         *(x[0]*y[1:]+y[0]*x[1:]+np.cross(x[1:], y[1:]))])
    a = np.eye(4, dtype=int)
    squares = sum(int(mul(mul(x, y), mul(z, w))[0])**2
                  for x, y, z, w in product(a, repeat=4))
    assert squares == 64
    assert Q(squares, factorial(4))*factorial(4) == 64
    assert Q(squares, 4**4) == Q(1, 4)


def appell():
    # Biased signs, formal coefficients through fifth order.
    p = Q(3, 7)
    def series(x):
        return [Q(x**k, factorial(k)) for k in range(6)]
    u, v = series(1), series(-1)
    z = [p*a+(1-p)*b for a, b in zip(u, v)]
    def divide(t):
        r = []
        for k in range(6):
            r.append(t[k]-sum(z[j]*r[k-j] for j in range(1, k+1)))
        return r
    a, b = divide(u), divide(v)
    for k in range(1, 6):
        assert p*a[k]+(1-p)*b[k] == 0
        der = [Q(0)] + u[:-1]
        assert divide(der)[k] == a[k-1]


if __name__ == "__main__":
    tensor()
    appell()
    for s in (4, 5, 6):
        assert cycles(s) == 3*s**3+3*s**2*(s == 4)
    print("AP211b cycles, tensor norm and Appell identities passed")
