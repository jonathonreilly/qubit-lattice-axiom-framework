#!/usr/bin/env python3
"""Exact polarizations and transfer diagnostics, without a Wilson extrapolation."""
from fractions import Fraction as F
from itertools import product
from math import prod

axes = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
frames = (axes, ((-1, 0, 0), (0, 1, 0), (0, 0, -1)),
          (axes[1], axes[2], axes[0]),
          ((F(3, 5), F(4, 5), 0), (-F(4, 5), F(3, 5), 0), axes[2]),
          ((F(1, 3), F(2, 3), F(2, 3)),
           (F(2, 3), F(1, 3), -F(2, 3)),
           (-F(2, 3), F(2, 3), -F(1, 3))))
pairs = ((2, 3), (3, 1), (1, 2), (0, 1), (0, 2), (0, 3))
sign = (1, 1, 1, -1, -1, -1)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def curl(u):
    # Direct exterior derivatives at the continuum pole (i,u). Factor i
    # out of each electric index, so a contracted temporal index carries -1.
    p = (1,) + u
    def co(i, j):
        return [p[i]*(a == j) - p[j]*(a == i) for a in range(4)]
    c = [co(*pair) for pair in pairs]
    return [[dot(x[1:], y[1:])-x[0]*y[0] for y in c] for x in c]


def pol(u, a):
    return a + tuple(-u[(j+1) % 3]*a[(j+2) % 3]
                     + u[(j+2) % 3]*a[(j+1) % 3] for j in range(3))


def angle():
    for U, V in product(frames, repeat=2):
        u, a, b = U
        v, c, d = V
        for i, j in product(range(3), repeat=2):
            assert dot(U[i], U[j]) == (i == j)
        k, h = curl(u), curl(v)
        x, y = pol(u, a), pol(u, b)
        for i, j in product(range(6), repeat=2):
            assert k[i][j] == x[i]*x[j]+y[i]*y[j]
        z = dot(u, v)
        # Full two-letter contraction and magnetic triangle, independently.
        full = sum(sign[i]*sign[j]*k[i][j]*h[i][j]
                   for i, j in product(range(6), repeat=2))
        tri = sum(sign[j]*k[i][j]*h[j][i]
                  for i, j in product(range(3), range(6)))
        assert full == 2*(1-z)**2 and tri == (1-z)**2
        for q in (a, b):
            f = pol(u, q)
            val = sum((sum(s*t*w for s, t, w in zip(sign, f, pol(v, g))))**2
                      for g in (c, d))
            assert val == (1-z)**2
        if z > 0:
            wrong = sum(k[i][j]*h[j][i]
                        for i, j in product(range(3), range(6)))
            assert wrong != tri  # Conjugating an internal line changes it.


def transfers():
    for U, V in product(frames, repeat=2):
        u, v = U[0], V[0]
        r, l = F(13, 11), F(8, 9)
        for s in (-1, 1):
            w = tuple(r*x+s*l*y for x, y in zip(u, v))
            invariant = (r+s*l)**2 - dot(w, w)
            assert invariant == 2*s*r*l*(1-dot(u, v))
            if u != v:
                assert s*invariant > 0
                assert 3*sum(x**4 for x in w) >= dot(w, w)**2
    # The polynomial with real-positive roots dominates at negative arguments.
    # This finite control does not replace the analytic existence argument.
    def before(x):
        return (x+1)*((x-3)**2+16)
    def after(x):
        return (x-1)*(x-5)**2
    for z in map(F, (0, 1, 2, 3, 5, 9)):
        assert abs(after(z)) <= abs(before(z))
        assert abs(after(-z)) >= abs(before(-z))
        assert abs(after(-z)) < abs(after(-z-1))
    for r, l in product((F(99, 100), F(101, 100)), (F(1, 20), F(3), F(10))):
        bad = 2*r*l*F(1, 2)
        good = 2*r*(l/2)*F(3, 2)
        assert abs(after(-bad)) <= abs(after(-good))
        assert abs(after(-bad)) > abs(after(-good/4))


if __name__ == "__main__":
    angle()
    transfers()
    print("Exact curl, reflected polarization, angular and transfer controls passed.")
