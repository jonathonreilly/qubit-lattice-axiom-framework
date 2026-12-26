"""Finite checks for harmonic redistribution of signed charges."""
from cmath import exp
from math import pi, log
import numpy as np

# The two displaced grids agree on all moments below the smaller grid size.
for B in (2, 3, 5):
    p = 4*B
    grid = lambda n: np.array([.5*exp(1j*pi*(2*i+1)/n) for i in range(n)])
    v = np.r_[grid(p),grid(2*p)]
    weights = np.r_[2*np.ones(p), -np.ones(2*p)]
    moments = [weights @ v**j for j in range(p+1)]
    assert max(abs(z) for z in moments[:-1]) < 1e-12
    assert abs(moments[-1] + 2*p*.5**p) < 1e-12
    theta = 2*pi*np.arange(1024)/1024
    circle = np.exp(1j*theta)
    P = ((1-abs(v[:,None])**2)/abs(circle[None,:]-v[:,None])**2)
    density = weights @ P
    bound = 2*abs(weights).sum()*.5**p/(1-.5)
    assert np.max(np.abs(density)) <= bound + 1e-12
    c, radius, q = .3+.4j, .09, .55
    def H(z):
        return np.log(abs(1-q/z))+np.real(q/z+.5*(q/z)**2)
    direct = weights @ H(c+radius*v)
    swept = np.mean(H(c+radius*circle)*density)
    assert abs(direct-swept) < 1e-12
    # Crossing a logarithmic singularity loses the identity.
    assert abs(np.mean(np.log(abs(circle-.25))) - log(.25)) > 1
print("Round 202 signed Poisson moments, harmonic tests, wrong disk OK")
