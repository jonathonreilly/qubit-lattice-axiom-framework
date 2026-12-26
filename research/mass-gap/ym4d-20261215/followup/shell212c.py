"""AZ212c. Exact stencil tests and scalar controls. No Wilson simulation."""
from fractions import Fraction as Q
from math import exp, log, pi, sqrt
from itertools import product

a = (5, -8, 3)
assert sum(a) == sum(k*k*x for k, x in enumerate(a, 1)) == 0
assert sum(k*x for k, x in enumerate(a, 1)) == -2
for j in range(101):
    z = Q(j, 100)
    value = sum(x*z**k for k, x in enumerate(a))
    assert value == (1-z)*(5-3*z) >= 0
assert sum(k*k*x for k, x in enumerate((5,-7,2), 1)) != 0

# Fixed physical time, continuum free massive return by midpoint quadrature.
def y(t, mu=1):
    total = 0
    for k in range(6000):
        p = (k+.5)*.01
        e = sqrt(mu*mu+p*p)
        total += p*p*exp(-t*e)/e
    return total*.01/(4*pi*pi)
assert abs(y(1, 0)/y(2, 0)-4) < .001
def wick(T):
    return 3*(y(2)**2+y(T)**2+y(T-2)*y(T+2))-y(2)**2
assert abs(wick(24)/(2*y(2)**2)-1) < 1e-10
assert y(24) < 1e-7*y(2)
# Discrete Parseval on a small periodic three-dimensional frequency cube.
from cmath import exp as cexp
N=5
cube=list(product(range(N), repeat=3))
def value(k):
    e=sqrt(.5+sum(min(x,N-x)**2 for x in k))
    return exp(-e)*(1-exp(-e))
v=list(map(value,cube))
f=[sum(x*cexp(2j*pi*sum(r*s for r,s in zip(k,t))/N)
       for x,k in zip(v,cube))/N**3 for t in cube]
assert abs(sum(abs(z)**2 for z in f)-sum(x*x for x in v)/N**3)<1e-12
print("Stencil, Gaussian controls and finite Parseval consistent.")
