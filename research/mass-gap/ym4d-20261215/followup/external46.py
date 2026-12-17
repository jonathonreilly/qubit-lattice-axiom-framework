"""Deterministic checks for EX46. No SU(2) sampling or asymptotic inference."""
import math
import numpy as np

# Compare the exact bridge kernel square to Gaussian quadrature.
def gauss(n):
    x, w = np.polynomial.legendre.leggauss(n)
    return x, w

x, wt = gauss(160)
phi = lambda x: np.exp(-x*x/2) / math.sqrt(2*math.pi)
err = 0.
for rho in (0.125, 0.25, 0.5):
    for z in (-4., -.1, 0., 2., 3.):
        y = 14*x
        k = phi((y-rho*z)/math.sqrt(1-rho*rho))/math.sqrt(1-rho*rho)
        val = 14*np.dot(wt, k*k/phi(y))
        ref = math.exp((rho*z)**2/(1+rho*rho))/math.sqrt(1-rho**4)
        err = max(err, abs(val/ref-1))
assert err < 1e-11
print("bridge square relative error < 1e-11")

# A shared sign generates two channels with amplitudes 0.7 and 1.1.
# Test the derivative and the two ordered increments in (9).
def mmse(t):
    return np.dot(wt*12, phi(12*x-math.sqrt(t))/np.cosh(12*x*math.sqrt(t))**2)
def drift(t):
    return np.dot(wt*12, phi(12*x-math.sqrt(t))/np.cosh(12*x*math.sqrt(t))**4)
def integral(a, b):
    return (b-a)*np.dot(wt, [drift((a+b+(b-a)*y)/2) for y in x])/2
t0, t1, t2 = [.7**2*s+1.1**2*v for s, v in ((.1,.2), (1.3,.2), (1.3,.8))]
assert abs(mmse(t0)-mmse(t2)-integral(t0,t1)-integral(t1,t2)) < 1e-9
print("two-link variance gain %.9f" % (mmse(t0)-mmse(t2)))

# For a binary crossing the standardized conditional probabilities are
# proportional to (1, exp(hx-k)/2, exp(-hx-k)/2) for values (0,1,-1).
# Analytic pairwise variance integral under the null density.
def relative_variance(a, b):
    y = 12*x
    h = 2*np.sqrt(a[:,None]*b)
    z = np.exp(-2*b*(a[:,None]-1))
    terms = z*np.cosh(h*y)
    return ((terms+z*z)/(1+terms)) @ (wt*12*phi(y))
for m in (64, 4096):
    w = math.log(2*m)**-2
    for energy in (1., 1./m, 1./m**2):
        r = math.exp(-energy/m)
        b = math.atanh(r)
        assert b < m
        assert abs(relative_variance(np.ones(1),b)[0] - 1.) < 1e-13
        # Retain the narrow half of the rate mixture only.
        part = np.dot(wt, relative_variance(1+w*(1+x)/2,b))/4
        assert .25 < part < .5
        print("m=%4d E=%-10.4g narrow part / terminal %.6f" % (m,energy,part))
    # A tiny hidden component wins after a sufficiently long wait.
    wait = 10*m*math.log(m)
    ratio = np.array([1.,m**-6])*np.exp(-2*wait/m*np.array([1.,m**-2]))
    ratio /= ratio.sum()
    assert ratio[1] > .999
print("hidden slow squared weight > .999 after late wait")
