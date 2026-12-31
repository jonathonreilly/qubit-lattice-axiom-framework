"""OZ316 finite controls. Exact rationals for algebra, floating point for roots.

These tests do not approximate a Wilson integral or establish a uniform bound.
"""
from fractions import Fraction as F
from math import asin, asinh, exp, fsum, log, pi, sin, sqrt


def product(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col))
                       for col in zip(*b)) for row in a)


def trace(a):
    return a[0][0] + a[1][1]


def matrix(v, gamma):
    u = gamma * (1 - v**2)
    return ((v*v + u*u, u*v), (u*v, v*v))


def exact_checks():
    for g in (F(1, 3), F(3, 5), F(9, 10)):
        for v in (F(0), F(1, 3), F(7, 8)):
            a = matrix(v, g)
            assert a[0][0]*a[1][1] - a[1][0]*a[0][1] == v**4
            k = ((1, 0), (0, 1))
            for b in range(1, 12):
                k = product(k, a)
                assert trace(product(k, k)) == trace(k)**2 - 2*v**(4*b)
    # Rare-state indicator after an exact wait in the stochastic representation.
    p = F(1, 10**18)
    v = F(127, 128)
    lam = v**4*(5 - 4*v)
    assert 1 - lam == (1-v)**2*(1+2*v+3*v*v+4*v**3)
    a = ((1-p+p*lam, p*(1-lam)), ((1-p)*(1-lam), p+(1-p)*lam))
    vector = ((-p,), (1-p,))
    for j in range(75):
        v0, v1 = vector[0][0], vector[1][0]
        assert (1-p)*v0**2 + p*v1**2 == p*(1-p)*lam**(2*j)
        vector = product(a, vector)


def weights(b, g, t, q, verify=False):
    # Evaluate the Green sum at both conjugate imaginary roots directly.
    terms = []
    for j in range(b):
        r = sin(pi*(2*j+1)/(4*b))/g
        if r <= 1:
            continue
        y = 1/(r + sqrt(r*r-1))
        if y >= t:
            continue
        for v in (1j*y, -1j*y):
            if verify:
                # Matrix powers independently of the Chebyshev equation.
                a = matrix(v, g)
                k = ((1, 0), (0, 1))
                for _ in range(b):
                    k = product(k, a)
                assert abs(trace(k)/v**(2*b)) < 2e-10
                assert abs(trace(product(k, k))/v**(4*b)+2) < 2e-9
            w = v/t
            terms.append(log(abs((1-q*w)/(q-w))))
    density = 2*(1 - 2*asin(min(1, g*(t+1/t)/2))/pi)
    assert abs(len(terms) - b*density) <= 1.0000001
    return fsum(terms)/b, len(terms)


def analytic_checks():
    for b in (2, 3, 7, 16):
        for g in (0.4, 0.8, 0.97):
            for t in (0.8, 0.99, 1.0):
                weights(b, g, t, 0.7, verify=True)
    for g in (0.4, 0.8, 0.97):
        q = 0.7
        u = 2*asinh(g*(1-q*q)/(2*q))
        log_top = 2*log(q)+u
        log_ratio = -2*u
        budget, count = weights(16384, g, 1.0, q)
        assert count > 0 and abs(budget + log_top) < 1e-5
        assert abs(4*log(q) + 2*budget - log_ratio) < 2e-5
        assert 4*log(q)+budget < log_ratio-1e-3  # removing one copy fails
    # c=1/2, beta=log m and Delta=log 4, so e^(-2c Delta)=1/4.
    for m in (1000, 10000):
        t = (4*m-1)/(4*m+1)
        x = (m-1)/(m+1)
        q = x/t
        g = 0.8
        cost, n = weights(16384, g, t, q)
        assert n > 0 and cost < log(1/q)
        assert m*4*asinh(g*(1-x*x)/(2*x)) > 6
        # A fixed physical increment preserves the collapsing sign.
        assert m*(-log(x**4*(5-4*x))) < 41/m
    for s in (128, 1024):
        t = (exp(1)*s-1)/(exp(1)*s+1)
        q = (s-1)/((s+1)*t)
        assert abs(s*log(1/q)-2*(1-exp(-1))) < 1/s**2


if __name__ == "__main__":
    exact_checks()
    analytic_checks()
    print("OZ316 finite algebra, rare weights, zero counts, Green weights and scales passed")
