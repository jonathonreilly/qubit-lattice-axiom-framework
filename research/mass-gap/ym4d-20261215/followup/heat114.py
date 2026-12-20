"""WH114. Deterministic algebra controls. No Wilson sampling."""
from itertools import product
from collections import defaultdict
from math import prod, sqrt, pi, exp, acos, sin, cosh, cos, sinh, tanh
from fractions import Fraction as F

import sympy as sp


def bridge_control():
    # Gaussian endpoint base laws N(0,a) and N(0,b), k=1/(2 beta).
    a, b, k, t = sp.symbols('a b k t', positive=True)
    # Start from the two endpoint precision and an independent bridge noise.
    precision = sp.Matrix([[1/a + 1/k, -1/k], [-1/k, 1/b + 1/k]])
    covariance = precision.inv()
    d = sp.Matrix([1-t, t])
    vx = covariance[0, 0]
    vz = sp.factor(d.dot(covariance*d) + t*(1-t)*k)
    cxz = (covariance*d)[0]
    slope = sp.cancel(cxz/vz)
    var = sp.cancel(vx-cxz**2/vz)
    assert sp.cancel(slope-a/(a+k*t)) == 0
    assert sp.cancel(var-a*k*t/(a+k*t)) == 0
    # For f=X^2 the posterior variance uses E[X^4]=3 Var(X)^2.
    error = 3*vx**2 - (var**2+2*var*slope**2*vz+3*slope**4*vz**2)
    loss = sp.diff(error, t)
    gradient = 4*slope**4*vz
    assert sp.cancel(loss-k*gradient) == 0
    assert sp.cancel(error.subs(t, 0)) == 0
    # Dropping the terminal factor in the gradient average changes Var(Z).
    wrong = 4*k*slope**4*(a+k*t)
    test = {a: 1, b: 2, k: 1, t: sp.Rational(1, 2)}
    assert loss.subs(test) == sp.Rational(20, 27)
    assert wrong.subs(test) == sp.Rational(32, 27)
    w = (1-t)**2+13*t**2/2
    assert sp.integrate(w, (t, sp.Rational(1, 4), sp.Rational(3, 4))) < sp.Rational(5, 4)
    print("bridge derivative and wrong terminal weight", loss.subs(test), wrong.subs(test))


def transfer_control():
    # Rank two, Perron vector (3,4)/5. Closed paths are counted unnormalized.
    T = 12
    r = F(4, 5)
    def kernel(p, i, j):
        proj = F((3+i)*(3+j), 25)
        return proj + (int(i == j)-proj)*r**p
    row = defaultdict(F)
    pair = defaultdict(F)
    for v in product((0, 1), repeat=T):
        w = prod(kernel(1, v[j-1], v[j]) for j in range(T))
        row[v[0]] += w
        for h in (2, 4):
            pair[h, v[0], v[h]] += w
    z = sum(row.values())
    assert z == 1+r**T
    assert all(row[i] == kernel(T, i, i) for i in (0, 1))
    assert row[0]/z != F(9, 25)
    def vector(p, i):
        return [float(kernel(p//2, i, j))/sqrt(kernel(p, i, i)) for j in (0, 1)]
    def distance2(x, y):
        return sum((s-t)**2 for s, t in zip(x, y))
    for h in (2, 4):
        j = T-h
        d = (1+r**j)/z-1
        a = b = c = 0.0
        for i, l in product((0, 1), repeat=2):
            w = pair[h, i, l]
            assert w == kernel(h, i, l)*kernel(j, i, l)
            a += float(w/z)*distance2(vector(j, i), vector(j, l))
            b += float(w/z)*distance2(vector(j, i), vector(T, i))
            c += float(w/z)*distance2(vector(T, i), vector(T, l))
        assert 0 < a < 2*d and 0 < b < 2*d and 0 < c < 18*d
    print("periodic path count, unequal stationary and periodic rows", 2**T)


def oscillator_control():
    # Derive the variance from the Fourier inverse precision.
    for T in (12, 20, 64):
        x = 1/T
        beta = 7
        terms = [1/(2*beta*T*(cosh(x)-cos(2*pi*q/T))) for q in range(T)]
        v = 1/(2*beta*sinh(x)*tanh(T*x/2))
        assert abs(sum(terms)/v-1) < 1e-11
        c1 = sum(a*cos(2*pi*q/T) for q, a in enumerate(terms))
        assert abs(c1/v-cosh((T/2-1)*x)/cosh(T*x/2)) < 1e-11
        # 1-rho=2 sinh(x/2) sinh((1-x)/2)/cosh(1/2) is between
        # .35/T and .5/T for T>=12. Apply 2r^2/pi^2 <= 1-cos r <= r^2/2.
        assert 0.26 < acos(c1/v)*sqrt(T)/pi < 0.51
        for n in range(1, T//4+1):
            coeff = [sum(complex(cos(4*pi*j*q/T), sin(4*pi*j*q/T))
                         for j in range(n))/n for q in range(T)]
            variance = sum(a*abs(b)**2 for a,b in zip(terms, coeff))
            assert terms[0] <= variance <= sum(terms)*(1+1e-12)
            area = 1/sqrt(2*pi*n*variance)
            assert 0.3 < area*sqrt(n*T/beta) < 0.5
    assert (sqrt(.3)-sqrt(576/2**18))**2 > .2
    assert 2*(sqrt(2/pi)/5-4*exp(-8)/sqrt(2*pi)-16/256) > 1/8
    assert 8*sqrt(2880) < 500
    print("Fourier covariance, zero-level area, projection and window constants agree")


if __name__ == "__main__":
    bridge_control()
    transfer_control()
    oscillator_control()
