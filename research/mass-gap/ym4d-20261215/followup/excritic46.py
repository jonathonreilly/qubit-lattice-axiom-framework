"""Finite algebra and quadrature controls for XC46, no Wilson sampling."""
from math import cos, sin, log, exp, sqrt, pi, atan
from fractions import Fraction
from itertools import product
import numpy as np

# A quaternion X with probability Haar has (x0,x1) uniform on the disk.
# Central amplitude M=exp(c*x0), endpoint choices ±i, weights exp(±h).
# The invariant field X*i differentiates x1 to x0, x0 to -x1.
def disk(n):
    y, w = np.polynomial.legendre.leggauss(n)
    r = np.sqrt((1+y)/2)[:,None]
    phi = np.arange(4*n)*pi/(2*n)
    x0, x1 = r*np.cos(phi), r*np.sin(phi)
    avg = lambda a: .5*np.dot(w, a.mean(axis=1))
    beta, c, h, t = 2., 1.7, .53, .42
    joint = lambda s: np.exp(c*x0+s*(beta*x1+h))
    H = lambda z: 2*np.cosh(beta*z+h)
    m = np.tanh(beta*x1+h)
    marginal = np.exp(2*c*x0)*H(x1)**2
    den = avg(marginal)
    lhs = avg(marginal*(beta*x0*(1-m*m))**2)
    rhs = bad = tilt = 0.
    for a, b in product((-1, 1), repeat=2):
        u = beta*x0*(a-b)
        s = -2*c*x1 + (a+b)*beta*x0
        div = beta*x1*(a-b)-s*u
        g = .5*joint(a)*joint(b)*(a-b)*(m-.5*(a+b))
        rhs += avg(g*div)
        bad += avg(g*(div-2*c*x1*u))
        tilt += avg(joint(a)*joint(b)*np.exp(t*u))
    assert abs(lhs-rhs) < 1e-11*den and abs(bad-lhs) > .1*den
    angle = atan(t)
    def amp(sign):
        z = x1*cos(angle)+sign*x0*sin(angle)
        v = x0*cos(angle)-sign*x1*sin(angle)
        u = np.exp(c*v)*H(z)
        assert abs(avg(u*u)-den) < 1e-11*den
        return u
    product_integral = avg(amp(1)*amp(-1))
    direct = avg(np.exp(2*c*x0)*H(x1+t*x0)*H(x1-t*x0))
    assert abs(tilt-direct) < 1e-11*den
    assert tilt <= exp(beta*t*t+c*angle**2)*product_integral <= exp(beta*t*t+c*angle**2)*den
    # M=e^(beta*x0), endpoint -1, moving H alone exceeds its original square.
    wrong = avg(np.exp(2*beta*(1-cos(angle))*x0))
    assert wrong > 1.001
    return (lhs/den, bad/den, tilt/den, wrong)

a, b = disk(32), disk(64)
assert max(abs(u-v) for u,v in zip(a,b)) < 1.e-11
print('gradient, missing spatial term, moment, missing shift', *(f'{u:.7f}' for u in b))

# Log loss from a transfer eigenvalue at the exact equal terminal time.
for k in (2, 5, 17, 32):
    r = Fraction(k-1,k+1)
    assert (1+r)/(1-r) == k
    assert Fraction(2,k) < 1/r-1
    # A marked component can be invisible before many transfer iterates.
    weights = (Fraction(1), Fraction(1,k**6))
    def ratio(j):
        q = Fraction(k*k-1,k*k+1)
        z = weights[0]*r**(2*j)
        y = weights[1]*q**(2*j)
        return (z*r+y*q)/(z+y)
    assert ratio(k*k) > ratio(0)
print('equal precision factor and late tilted ratio OK')

# Repeated two-point channel. Independent rates but a single latent sign.
# Compare the prior times likelihood in many channels to its scalar reduction.
for n in (2, 5, 19):
    rates = np.linspace(1., 2., n)
    obs = np.cos(np.arange(n)+.22)
    B = 3.5
    v = 2*np.sqrt(B*rates/n)
    y = np.dot(v,obs)/np.linalg.norm(v)
    for s in (-1,1):
        direct = 2*B-.5*(np.dot(obs-s*v,obs-s*v)-np.dot(obs,obs))
        reduced = s*2*sqrt(B*rates.mean())*y-2*(rates.mean()-1)*B
        assert abs(direct-reduced)<1.e-12 and abs(direct-s*2*sqrt(B)*y)>.1
print('repeated-sign sufficient statistic OK')

# Remaining variance relative to null mass, integrated against standard normal.
def residual(B, a, n):
    x,w = np.polynomial.legendre.leggauss(n)
    y = (np.arange(-12,12,.25)[:,None]+(x+1)/8).reshape(-1)
    w = np.tile(w,96)/8
    z = exp(-2*(a-1)*B)
    L = z*np.cosh(2*sqrt(a*B)*y)
    return np.dot(w, np.exp(-y*y/2)*(L+z*z)/(1+L))/sqrt(2*pi)
for B in (4., 16., 64.):
    vals = []
    for a in (1., 1.+3/(4*B**2), 1.5):
        val = residual(B,a,16)
        assert abs(val-residual(B,a,32)) < 1.e-5
        vals.append(val)
    assert abs(vals[0]-1)<1e-10 and vals[0]>vals[1]>vals[2]
    print('B',int(B),'equal / narrow / mean rate',*(f'{z:.5f}' for z in vals))
