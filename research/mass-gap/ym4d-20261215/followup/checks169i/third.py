"""Rational checks for PA169i and finite noncommuting tests for TC169i."""
from fractions import Fraction as F

import numpy as np

from scale import exp_bounds


def root(a):
    # Rational bounds on 2^(a/2) using the odd series for log 2.
    lo = sum(F(1, j*3**j) for j in range(1, 40, 2))
    hi = lo + F(9, 8*41*3**41)
    g = (exp_bounds(a*lo)[0], exp_bounds(a*hi)[1])
    return g, [5*a*(1-1/t)-1 for t in g]


def exact():
    a = F("0.8138052")
    b = F("0.8138053")
    g, lower = root(a)
    h, upper = root(b)
    assert lower[1] < 0 < upper[0]
    assert g[0] > F(13, 10) and 2 - h[1]**3/(2*a) > F(1, 2)
    assert 1 - 2/(5*b*h[1]) < F(2, 3)  # sum of absolute signed masses at most this
    print("five a times one minus inverse turn, minus one",
          float(lower[1]), float(upper[0]))
    for p, l in [(2, 1), (1, 7), (-3, -1), (-3, 4)]:
        s = F(9*p-6*l, 10)
        assert p-s == F(2*l, 3)+s/9 == F(p+6*l, 10)
    # Separate change-of-variables test. Use squared lengths in lattice units.
    for k in [1, 19, 205]:
        for z in [128, 257, 1103, 8191]:
            for d in (1, 2):
                r = (z.bit_length()-1)//2
                target = (k*z)**2
                m = (int(k*z/d**.5) >> r) << r
                assert d*m*m <= target < d*(m+2**r)**2
                lengths = [d*m*m]
                for _ in range(2*r):
                    if d == 1:
                        assert m%2 == 0
                        m //= 2
                    d = 3-d
                    assert d*m*m*2 == lengths[-1] and m >= 4
                    lengths.append(d*m*m)


def matrix():
    rng = np.random.default_rng(169)
    h = rng.normal(size=(7, 3, 5))
    c = rng.normal(size=(7, 4))
    c = c @ c.T
    lam, v = np.linalg.eigh(c)
    c32 = (v * np.maximum(lam, 0)**1.5) @ v.T

    def phi(y):
        return np.einsum("azx,ab,bzw->xw", h, y, h)

    x = phi(c)
    g = phi(np.eye(7))
    t = phi(c32)
    assert np.linalg.norm(g@x-x@g) > 1
    y, w = np.linalg.eigh(x)
    diagonal = np.diag(w.T@g@w) * np.diag(w.T@t@w)**2
    lhs = np.trace(x@x@x)
    rhs = np.linalg.norm(g) * np.linalg.norm(t@t)
    assert (y**3 <= diagonal).all() and lhs <= diagonal.sum() <= rhs
    # Dropping the hypotenuse factor fails even with a positive map.
    assert lhs > np.linalg.norm(t@t)
    print("third trace / diagonal sum / bound", lhs, diagonal.sum(), rhs)
    # Equality in the first part of TC (2) for a flat spectrum and identity map.
    a = 2*np.eye(5)
    assert np.isclose(np.trace(a@a@a), np.sqrt(5)*np.linalg.norm(a@a@a))


if __name__ == "__main__":
    exact()
    matrix()
