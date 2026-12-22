"""Root enclosure and independent finite checks of US and AS169i."""
from fractions import Fraction as F
from math import isqrt

import numpy as np

from scale import exp_bounds


def power(x, p):
    # Return an enclosure of x^p, 1 < x <= 3, 0 < p log(x) < 1.
    y = (x-1)/(x+1)
    assert 0 < y <= F(1, 2)
    low = 2*sum(y**j/j for j in range(1, 69, 2))
    high = low + 2*y**69/(69*(1-y*y))
    scale = 10**20
    return (exp_bounds(F(int(p*low*scale), scale))[0],
            exp_bounds(F(1+int(p*high*scale), scale))[1])


def value(a, u):
    p = 1-a
    g, h = power(F(2), a/2)
    i, j = power(1/u, p)
    k, l = power(2/(1+u), p)
    z = 9-u+2*u/a
    return (z*i+2/(a*(h-1))-18*l, z*j+2/(a*(g-1))-18*k)


def derivative(a, u):
    p = 1-a
    # derivative of the difference multiplied by u^(1+p)
    x = 2*u/(1+u)
    i, j = power(1/x, p)
    return [(2-a)*u-9*p+9*p*x/v for v in (j, i)]


def certificate():
    lo, hi = F("0.798192394"), F("0.798192395")
    x, y = F("0.5336887"), F("0.5336889")
    u = (x+y)/2
    for a in [lo, hi]:
        dx = derivative(a, x)[0], derivative(a, x)[1]
        dy = derivative(a, y)[0], derivative(a, y)[1]
        assert -F(1, 10000) < dx[0] <= dx[1] < 0 < dy[0] <= dy[1] < F(1, 10000)
    assert x*x > F(1, 4)
    lb = value(lo, u)[0]-4*(y-x)/10000
    ub = value(hi, u)[1]
    assert lb > 0 > ub
    print("minimum difference signs", float(lb), float(ub))
    ga = power(F(2), hi/2)[1]
    assert 2-ga**3/(2*lo) > F(1, 2)
    assert (2/(1+x))**2 < 2
    # Exact lattice checks via integer square root, including the tilted frame.
    c, d = 2/(1+u), 2*u/(1+u)
    for z in [128, 193, 512, 1023, 2048]:
        R = (z.bit_length()-1)//2
        for K in [1, 17, 120]:
            for h2 in [1, 2]:
                def steps(t):
                    return isqrt(int(t*t*K*K*z*z/h2))

                m = steps(F(1))
                w = ((steps(c)-2) >> R) << R
                r = steps(d)
                assert w >= r >= 4 and w >> R >= 4
                assert 0 <= 2*m-w-r <= 4+2**R
                assert 4*w*w < 2*(w+r)**2
                assert ((w >> R) << R) == w


def folding():
    # Four independent corner lists are frozen. Use asymmetric signed matrices.
    rng = np.random.default_rng(2387)
    t = rng.uniform(.1, 1, size=(3, 4, 3, 4))
    a, b = rng.normal(size=(2, 4, 2))
    y = np.einsum("ijkl,jp,lq->ipkq", t, a, b)
    cylinder = np.einsum("ijkl,ixkz->jxlz", t, t).reshape(16, 16)
    g, h = a@a.T, b@b.T
    cost = g.ravel()@cylinder@h.ravel()
    assert np.isclose(cost, np.linalg.norm(y)**2)
    assert cost <= np.linalg.norm(cylinder, 2)*np.linalg.norm(g)*np.linalg.norm(h)
    assert cost <= (np.linalg.norm(t)*np.linalg.norm(a, 2)*np.linalg.norm(b, 2))**2
    wrong = g.ravel()@cylinder@h[:, ::-1].ravel()
    assert abs(wrong-cost) > .01*cost
    print("fold, reversed single list", cost, wrong)
    for P, U in [(9, 1), (1, 7), (-1, -1)]:
        t0 = P-U
        for j in [F(0), F(7, 3), F(19)]:
            s = t0+j
            assert F(s, 18)+F(P-s, 2) == F(P+8*U, 18)-4*j/9


if __name__ == "__main__":
    certificate()
    folding()
