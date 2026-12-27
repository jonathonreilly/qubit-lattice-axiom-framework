#!/usr/bin/env python3
"""Exact stencil and phase controls. No extrapolation or empirical input."""
from fractions import Fraction as F
from itertools import product
from math import prod


def stencil():
    # Build from two literal centered differences in each of four directions.
    out = {}
    for i in range(4):
        for (a, u), (b, v) in product(((-1, 1), (0, -2), (1, 1)), repeat=2):
            key = tuple((a + b) * (i == j) for j in range(4))
            out[key] = out.get(key, 0) + u * v
    assert len(out) == 17 and sum(out.values()) == 0
    return out


def shell():
    # cos(p)=3/4 and r=exp(-E)=1/2 give exactly a massless lattice mode.
    def cosine(n):
        a, b = F(1), F(3, 4)
        for _ in range(abs(n)):
            a, b = b, F(3, 2)*b - a
        return a
    r = F(1, 2)
    for c in (cosine, lambda n: F(1)):
        t = r + 1/r - 2
        x = 2*c(1) - 2
        two_ends = sum(a*b*r**(s[0]-v[0])*c(s[1]-v[1])
                       for s, a in stencil().items() for v, b in stencil().items())
        assert two_ends == (t*t + x*x)**2 > 0
        if c is cosine:
            assert (t + x)**4 == 0
        else:
            assert (t + x)**4 > 0


def transfers():
    # A genuine product uses an energy *difference* at the internal slot.
    r = (F(1), F(1, 7), F(1, 9), F(1, 7))
    chars = ((1, 1, 1), (-1, 1, 1), (1, 1, -1), (1, -1, 1))
    h = ((0, 2, 1, -1), (2, 1, 3, 1), (1, 3, 0, 2), (-1, 1, 2, 0))
    def amp(i, j, shift):
        return h[i][j]*prod((a*b)**(n % 2) for a, b, n in
                             zip(chars[i], chars[j], shift[1:]))
    def q(i, j):
        return ((r[i]/r[j]+r[j]/r[i]-2)**2
                + 16*sum(a != b for a, b in zip(chars[i], chars[j])))
    assert q(1, 3) > 0 and r[1] == r[3]
    assert q(1, 1) == 0
    offsets = stencil()
    for i in range(4):
        def path(s, t):
            return sum(r[i]**(6+s[0])*amp(i, j, s)
                       * r[j]**(9+t[0]-s[0])*amp(j, 0, t) for j in range(4))
        direct = sum(u*v*path(s, t) for s, u in offsets.items()
                     for t, v in offsets.items())
        parts = [r[i]**6*h[i][j]*r[j]**9*h[j][0]*q(j, 0) for j in range(4)]
        assert direct == sum(a*q(i, j) for j, a in enumerate(parts))
        if i == 1:
            assert direct != sum(parts)*q(i, 0)


def phases():
    # Two phases of one stationary sign, amplitudes one and two.
    r = F(1, 3)
    prob = F(1, 5)
    ret = tuple(a*a*r**4 for a in (1, 2))
    mean = prob*ret[0]+(1-prob)*ret[1]
    second = prob*ret[0]**2+(1-prob)*ret[1]**2
    assert second-mean**2 == prob*(1-prob)*(ret[0]-ret[1])**2 > 0
    # The constant and a separated pair span both vacuum coordinates.
    assert ret[1]-ret[0] != 0
    # A single and a separated triple likewise span both sign coordinates.
    assert 1*2**3*r**4 - 2*1**3*r**4 != 0


def missing_axis():
    # Three-state uniform chain, P=rI+(1-r)11^T/3. Spatially constant.
    r = F(1, 2)
    f = (F(-1), F(0), F(1))
    one = (F(1),)*3
    w = (F(1), F(-2), F(1))
    def prop(x, n):
        return tuple(r**n*a+(1-r**n)*sum(x)/3 for a in x)
    def field(x):
        return tuple(a*b for a, b in zip(f, x))
    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))/3
    def derivative(x):
        return tuple(sum(c*y for c, y in zip((1, -4, 6, -4, 1), row))
                     for row in zip(*(prop(field(prop(x, 2-t)), 2+t)
                                      for t in range(-2, 3))))
    assert dot(w, field(prop(field(one), 9))) != 0
    assert dot(f, derivative(one)) != 0
    assert dot(w, derivative(one)) == dot(w, derivative(f)) == 0
    assert dot(w, one) == dot(w, f) == 0


if __name__ == "__main__":
    shell()
    transfers()
    phases()
    missing_axis()
    print("Exact shell, intermediate transfer, phase and missing-axis controls passed.")
