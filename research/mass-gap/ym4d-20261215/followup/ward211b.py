"""Finite algebra checks for WG211b. No stochastic estimates."""
from fractions import Fraction as Q
from itertools import product
import numpy as np


def mul(x, y):
    return np.array([x[0]*y[0]-x[1:]@y[1:],
                     *(x[0]*y[1:]+y[0]*x[1:]+np.cross(x[1:], y[1:]))])


def generators(right):
    units = np.eye(4, dtype=int)
    return [np.column_stack([mul(x, e) if right else mul(e, x)
                             for x in units]) for e in units[1:]]


def norm2(x):
    return (x*x).sum()


def identities():
    m = np.arange(16).reshape((4, 4))**2
    b = 4*(m+m.T)-2*np.trace(m)*np.eye(4, dtype=int)
    for right in [True, False]:
        a = generators(right)
        assert np.array_equal(sum(g@b@g.T for g in a), -b)
        assert sum(norm2(g@b-b@g) for g in a) == 8*norm2(b)
        x = np.array([1, 2, 3, 4])
        cols = np.column_stack([g@x for g in a])
        assert np.array_equal(cols.T@cols, norm2(x)*np.eye(3))
    # All oriented link repetitions on one axis cycle versus the excluded triangle.
    for length in [3, 4, 5, 6]:
        fewest = min(sum((tr.count(i)+tr.count((i+1) % length)) % 2
                         for i in range(length))
                     for tr in product(range(length), repeat=3))
        assert fewest == (0 if length == 3 else 2)


def constants():
    beta = Q(1, 72)
    assert 2*beta*(25+4*(1+1/beta)) <= 9
    assert 2/(1-36*beta) <= 4
    assert 4*(9+4*4**2) == 292
    assert 192*4**4 == 49152
    assert (57600-49152-292)**2 >= 4*49152*292
    assert Q(57600, 4)/(2-24*beta) == 8640
    t = Q(96, 32768)
    assert 2*t/(1-t) <= Q(1, 128)
    # Independent quaternion axes reproduce the Haar square and centering.
    units = np.vstack([np.eye(4, dtype=int), -np.eye(4, dtype=int)])
    # Average first over Y, multilinearity replaces each midpoint by X/2.
    vals = [mul(mul(a, b), mul(c, d))[0] for a, b, c, d in product(units, repeat=4)]
    assert sum(vals) == 0 and Q(int(sum(v*v for v in vals)), 16*len(vals)) == Q(1, 64)


if __name__ == "__main__":
    identities()
    constants()
    print("WG211b quaternion blocks, odd incidences, constants and Haar moment passed")
