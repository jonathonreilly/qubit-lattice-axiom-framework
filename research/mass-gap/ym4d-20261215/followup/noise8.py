"""Finite tests of the noise comparison. No Wilson limit taken."""
import numpy as np
from math import exp, factorial
from scipy.special import roots_hermitenorm

# Mixtures with identical low moments can defeat a first-order calculation.
x, weights = roots_hermitenorm(120)
weights = weights/np.sqrt(2*np.pi)
z = np.array([-1., -.35, .25, .8])


def likelihood(t, p):
    a = np.exp(np.sqrt(t)*np.outer(x, z)-.5*t*z*z)
    return a@p, (a@(z*p))/(a@p)


def data(t, p, q):
    f, b = likelihood(t, p)
    g, c = likelihood(t, q)
    cross = weights*np.sqrt(f*g)
    return -np.log(cross.sum()), cross@((b-c)**2)/(8*cross.sum()), (weights*f)@np.log(f/g)


rho2 = .5
s, u = .5, .25
C = 4*exp(2*u)*(1-rho2)**-4*exp(4*s*rho2/(1-rho2))/u
rng = np.random.default_rng(731)
for _ in range(20):
    p, q = rng.dirichlet(np.ones(4), size=2)
    for t in (.001, .02, .2):
        h = t*1.e-4
        cost, slope, div = data(t, p, q)
        secant = (data(t+h, p, q)[0]-data(t-h, p, q)[0])/(2*h)
        assert abs(slope-secant)<2.e-8
        assert div <= C*t*data(s, p, q)[2]+1.e-12
        d = z-q@z
        w = p-q
        full = w@np.exp(t*np.outer(d, d))@w
        series = sum(t**k*(w@(d**k))**2/factorial(k) for k in range(1,30))
        assert abs(full-series)<1.e-12
        assert full <= (t/u)*(w@np.exp(u*np.outer(d,d))@w)+1.e-12
print("60 mixture checks of the log derivative, tensor series and contraction passed")

# Even star: centered orbit of a binary gauge variable and a radial change.
def chi(t, a, b, p=.5):
    vals = np.array([a, -a, b, -b])
    w = np.array([p, 1-p, -p, p-1])
    return w@np.expm1(t*np.outer(vals, vals))@w


for t in (.0001,.01,.1):
    a = .86
    assert chi(t,1,a) <= (1-a)**2*sum(k*k*t**k/factorial(k) for k in range(2,40))
    assert chi(t,1,a,.95) >= .8*t*(1-a)**2
print("Centering removes the linear radial loss, biased orientations restore it")

# On a binary square the sign character of the cycle first appears at order 4.
from itertools import product
edges = np.array(list(product((-1.,1.), repeat=4)))
w = np.prod(edges,axis=1)/8
for t in (.01,.05,.1):
    gap = w@np.exp(t*(edges@edges.T))@w
    assert abs(gap - 4*np.sinh(t)**4)<1.e-14
print("Exact binary square expression agrees with the fourth-power control")
