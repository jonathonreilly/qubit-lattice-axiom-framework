"""BC241. Exact algebra and seeded finite crossing diagnostics. Python 3, NumPy."""
from fractions import Fraction as F
from itertools import product
from math import ceil, log
import numpy as np


def check():
    for U, V, r, s in product((F(1, 100), F(1), F(7)), (F(1), F(3)),
                              (F(-1), F(0), F(1)), (F(-1), F(1, 3), F(1))):
        u, v = U*r, V*s
        g = (u*V + v*U)/(U+V)
        assert g*g <= U*V and abs(g-u) <= abs(v-u)
    assert F(7)**2 > F(7)*F(1)  # the first prediction alone can exceed UV
    for m, L in product((10, 100, 10000), (1, 100, 1000)):
        k = F(1, m*L)
        r, v = 1/(1+k), (1+k)/(k*(2+k))
        for t in (F(1, 4), F(1, 2), F(3, 4)):
            w = v*((1-t)**2+t*t+2*r*t*(1-t)) + t*(1-t)
            assert w == v+t*(1-t)*(1-r)/(1+r)
            assert w/(1+k*t) == v*(1-t+r*t)
            assert 1/L <= float(m/w) <= 2.1/L
        # Integrated square of d_z E[X/sqrt(v)|Z] = 1/[(1+k*t)*sqrt(v)]
        assert 1/((1+k)*v) == 1-r*r
    rng = np.random.default_rng(241)
    x, y, g = rng.normal(size=(3, 1000, 4))
    for a in (x, y):
        a /= np.linalg.norm(a, axis=1, keepdims=True)
    for t, beta in product((.02, .25, .5, .77, .98), (2., 100.)):
        z = (1-t)*x + t*y + (t*(1-t)/beta)**.5*g
        C = beta/2*np.sum((z-x)**2/t + (z-y)**2/(1-t), axis=1)
        assert np.allclose(C, .5*np.sum(beta*(x-y)**2+g**2, axis=1))
        assert np.all(beta/2*(np.linalg.norm(z, axis=1)-1)**2 <= C*t*(1-t)+1.e-10)
    for m in (64, 8192):
        n, delta, beta = 3*m**6, .25, 20*log(m)
        k = ceil(576*log(2*n*m**3)/(beta*delta**2))
        assert log(2*n)-beta*delta**2*k/576 <= -3*log(m)+1.e-12
    print("BC241 finite controls passed")


if __name__ == "__main__":
    check()
