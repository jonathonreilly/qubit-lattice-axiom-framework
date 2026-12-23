"""Test the variable shift and the signed difference on a finite heat trace."""
from itertools import product
from math import exp, expm1, log
import numpy as np

p = .21512987125
energies = np.array([.0023, .018, .044, .19])
ratios = np.exp(-np.array(list(product([0, 1], repeat=4))) @ energies)
n = np.arange(1, 4097)
heat = np.log(np.sum(ratios[:, None]**n, axis=0))
np.testing.assert_allclose(heat, np.log1p(np.exp(-n[:, None]*energies)).sum(axis=1),
                           atol=3e-14)
y = np.arange(8, 1030, 2)
Y = y**p * (2*heat[y-1]-heat[2*y-1])
# Each independent two-state factor gives a two-draw collision probability.
w = np.exp(-y[:, None]*energies)
direct = -y**p * np.log(np.prod((1+w*w)/(1+w)**2, axis=1))
np.testing.assert_allclose(Y, direct, atol=2e-13)
signed = y[:-1]*np.diff(Y)
assert signed.min() < 0 < signed.max()

# Integral of g'^2 on the log of each linear interpolation segment.
# Cross-check its analytic primitive with Gauss quadrature in log time.
nodes, weights = np.polynomial.legendre.leggauss(10)
integral = quadrature = 0.
derivative_bound = 0.
for i in range(8, 1024):
    b = heat[i]-heat[i-1]
    a = heat[i-1]-i*b
    t, h = log(i/2), log(1+1/i)
    A, B = p*a, 2*(p+1)*b
    for power, coef in enumerate([A*A, 2*A*B, B*B]):
        q = 2*p+power
        integral += coef*exp(q*t)*expm1(q*h)/q
    v = t+h*(nodes+1)/2
    slope = np.exp(p*v)*(A+B*np.exp(v))
    quadrature += h/2*(weights @ (slope*slope))
    derivative_bound = max(derivative_bound, i*(heat[i]-heat[i-1])**2)
np.testing.assert_allclose(integral, quadrature, rtol=1e-12)
assert derivative_bound > 0


def evaluate(t):
    x = 2*np.exp(t)
    i = np.floor(x).astype(int)
    b = heat[i]-heat[i-1]
    a = heat[i-1]+(x-i)*b
    return np.exp(p*t)*a, np.exp(p*t)*(p*a+x*b)


# Include both one-sided readings at every derivative jump.
knots = np.log(np.arange(24, 768)/2.)
grid = np.sort(np.r_[knots-1e-8, knots+1e-8, np.linspace(knots[0], knots[-1], 8192)])
g, slope = evaluate(grid)
K = 8.
phi = grid+slope/K
bad = grid-slope/K
assert np.min(np.diff(phi)-np.diff(grid)/2) >= -2e-14
assert np.min(np.diff(bad)) < -1e-5
assert np.min(evaluate(phi)[0]-g-.75*slope**2/K) >= -1e-13
print("two-step range", signed.min(), signed.max())
print("integral and quadrature", integral, quadrature)
print("minimum step for positive and negative shifts", np.diff(phi).min(), np.diff(bad).min())
