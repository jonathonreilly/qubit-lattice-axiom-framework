"""Two-turn angular bound, its derivative, and the optimized comparison."""
from fractions import Fraction as F
from math import isqrt

import numpy as np

from arcscale import power


def derivative(a, v):
    p = 1-a
    x = 2*v/(1+v)
    i, j = power(1/x, p)
    return [(2-a)*v-6*p+6*p*x/y for y in (j, i)]


def value(a, v):
    g, h = power(F(2), a/2)
    i, j = power(1/v, 1-a)
    k, l = power(2/(1+v), 1-a)
    z = 6-v+2*v/a
    return z*i+8/(5*a*h*(h-1))-12*l, z*j+8/(5*a*g*(g-1))-12*k


def enclose():
    lo, hi = F("0.7880194029"), F("0.7880194030")
    x, y = F("0.45511385"), F("0.45511387")
    for a in [lo, hi]:
        dx, dy = derivative(a, x), derivative(a, y)
        assert -F(1, 100000) < dx[0] <= dx[1] < 0 < dy[0] <= dy[1] < F(1, 100000)
    v = (x+y)/2
    assert x > F(2, 5)
    lower = value(lo, v)[0]-7*(y-x)/100000
    upper = value(hi, v)[1]
    assert lower > 0 > upper
    print("minimum difference signs", float(lower), float(upper))
    g = power(F(2), hi/2)[1]
    assert 2-g**3/(2*lo) > F(1, 2)
    assert (2/(1+x))**2 < 2
    # The fourth norm skips the first angular cost in the scale sum.
    assert value(hi, v)[0]+8/(5*hi*g) > 0
    for z in [128, 512, 917, 1024, 2005, 55555]:
        R = (z.bit_length()-1)//2
        for h2 in [1, 2]:
            for K in [1, 11, 107]:
                def steps(t):
                    return isqrt(int(t*t*K*K*z*z/h2))
                m = steps(F(1))
                w = ((steps(2/(1+v))-2) >> R) << R
                r = steps(2*v/(1+v))
                assert w >= r >= 4 and w >> R >= 4
                assert 0 <= 2*m-w-r <= 4+2**R
                assert 4*w*w < 2*(w+r)**2


def check():
    rng = np.random.default_rng(438)
    h = rng.normal(size=(5, 4, 7))
    c = rng.normal(size=(5, 3))
    c = c@c.T
    e, v = np.linalg.eigh(c)
    c32 = (v*np.maximum(e, 0)**1.5)@v.T

    def phi(y):
        return np.einsum("azx,ab,bzw->xw", h, y, h)

    x = phi(c)
    g, t, u = phi(np.eye(5)), phi(c32), phi(c@c)
    d = np.einsum("azx,bzx->ab", h, h)
    assert np.isclose(np.trace(u), np.trace(d@c@c))
    lam, w = np.linalg.eigh(x)
    b, r, s = (np.diag(w.T@y@w) for y in (g, t, u))
    assert (lam**5 <= b*b*r*r*s*(1+1e-12)).all()
    cost = np.linalg.norm(g)**.4*np.linalg.norm(t@t)**.2*np.trace(u)**.2
    assert np.linalg.norm(x) <= cost
    print("second norm, three factors", np.linalg.norm(x), cost)
    # The same estimate with a missing trace factor fails.
    assert np.linalg.norm(x) > cost/np.trace(u)**.2
    for P, Q, U in [(-2, 0, 1), (3, -1, -2), (2, 4, 1)]:
        for k in [F(0), F(1, 7), F(13)]:
            s = P-U+k
            assert F(Q, 6)+s/12+(P-s)/2 == F(2*Q+P+5*U, 12)-5*k/12


if __name__ == "__main__":
    enclose()
    check()
