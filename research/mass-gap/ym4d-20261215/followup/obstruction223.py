"""Finite diagnostics for OP223. Python 3, NumPy and assertions enabled."""
from math import exp, factorial, log, pi, sqrt
import numpy as np


def degree(n, x):
    """Series of the unnormalized SU(2) edge integral, for nonnegative x."""
    x = np.asarray(x, dtype=float)
    term = np.power(x/2, n)/float(factorial(n+1))
    value = term.copy()
    for j in range(1, 160):
        term = term*(x*x/(4*j*(n+1+j)))
        value = value+term
    return value


def quadrature(a, b):
    z, w = np.polynomial.legendre.leggauss(256)
    return a+(z+1)*(b-a)/2, w*(b-a)/2


def radial():
    radius, w = quadrature(0., 40.)
    weights = w*radius**3*np.exp(-radius**2/2)/2
    assert abs(weights.sum()-1) < 1e-12
    beta, r, C = 4., 1.5, 0.5
    for n in (1, 3, 8, 16, 32, 48, 64):
        def price(t):
            return (t/2)**n/factorial(n+1)
        def check(t):
            measured = weights @ (degree(n, sqrt(t)*radius)**2)
            # Integrate the Gaussian first in the squared SU(2) matrix
            # coefficient. Translating the remaining Haar variable gives
            # exp(t) times the degree n coefficient at t.
            predicted = exp(t)*float(degree(n, t))
            assert abs(measured/predicted - 1) < 1e-10
            assert abs(measured/float(degree(n, t)) - 1) > 0.1
            return measured
        full, weak = check(beta), check(r)
        assert weak/full <= (r/beta)**n*(1+1e-10)
        assert abs((weights @ (radius**(2*n))) /
                   (2.**n*float(factorial(n+1))) - 1) < 1e-10
        low = weights @ (np.exp(-C*radius)*degree(n, sqrt(beta)*radius)**2)
        assert low >= price(beta)*exp(-C*sqrt(2*n+4))*(1-1e-10)
        shifted = weights @ (np.exp(C*radius) *
                             degree(n, sqrt(r)*radius+beta-r)**2)
        assert shifted > weak
        if n >= 4:
            c = C + 2*sqrt(r) + (beta-r)/sqrt(r)
            log_bound = c*c*sqrt(n)/2 - (n+2)*log(1-1/sqrt(n))
            assert log(shifted/price(r)) <= log_bound
    assert shifted/low < 1e-4

    # For a product of four independent unit directions the holonomy is
    # Haar. Test the prescribed character norm against the class angle.
    angle = pi*(np.arange(512)+0.5)/512
    for n in (1, 3, 8, 32, 64):
        character = np.sin((n+1)*angle)/np.sin(angle)
        assert abs(2*np.mean(np.sin(angle)**2*character**2)-1) < 1e-12


def crossover():
    beta = 4.
    y = np.array([0.6, 0., 0.8, 0.])
    g = np.array([0.13, -0.97, 0.41, 1.72])
    edges = (np.eye(4)[0], np.eye(4)[2], -np.eye(4)[0])
    for t in (1.5, beta):
        a = sqrt(t)*g+(beta-t)*y
        differences = []
        for w in edges:
            actual = beta*(y@w)+sqrt(t)*(g@(y+w))-t*np.sum((y+w)**2)/2
            split = sqrt(t)*(g@y)-t+a@w
            assert abs(actual-split) < 1e-12
            differences.append(actual-(sqrt(t)*(g@(y+w))-t))
        assert (max(map(abs, differences)) < 1e-12) == (t == beta)
    # The last edge must occur in the character product for an exponential
    # price in precisely that edge's Fourier integral.
    def ratio(p):
        return np.prod([(1.5/beta)**32 if e == 11 else 1 for e in p])
    assert ratio((2, 4, 7, 11)) < 1e-10 and ratio((2, 4, 7, 8)) == 1


def residual():
    # A=2U with a fair sign U, and E[L|U]=eta U. Under the Gaussian
    # display the conditional mean E[U|g]=tanh(2 sqrt(t) g).
    x, w = quadrature(-14., 14.)
    eta = 0.5
    def information(t):
        mean = np.tanh(2*sqrt(t)*x)
        mass = w*(np.exp(-(x-2*sqrt(t))**2/2)
                  + np.exp(-(x+2*sqrt(t))**2/2))/(2*sqrt(2*pi))
        assert abs(mass.sum()-1) < 1e-12
        v = eta*mean
        I = mass @ (((1+v)*np.log1p(v)+(1-v)*np.log1p(-v))/2)
        R = mass @ (4*eta**2*(1-mean**2)**2/(1-v**2))
        return I, R
    s, t = 0.25, 1.
    I_s, R_s = information(s)
    I_t, _ = information(t)
    assert 0 < R_s <= 2*(1+4*(t-s))/(t-s)*(I_t-I_s)
    assert information(s)[0]-I_s == 0 and R_s > 0


if __name__ == "__main__":
    radial()
    crossover()
    residual()
    print("OP223 finite controls passed")
