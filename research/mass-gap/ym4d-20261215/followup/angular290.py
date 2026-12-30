"""AR290 finite controls. Run with Python 3, NumPy and SciPy. No field sampling."""
import numpy as np
from scipy.special import ive
from scipy.integrate import quad
from math import sqrt, sin, exp, log, pi, comb

def ratio(k, r):
    return ive(k + 1, r) / ive(1, r)

def derivative(lam, r):
    nu = sqrt(1 + lam)
    return nu + r * ive(nu + 1, r) / ive(nu, r)

for beta in [1., 3.5, 8.]:
    for k in [1, 2, 4, 10, 18]:
        lam = k * (k + 2)
        r = 2 * beta**2
        # S^3 angular integral, independently of the special function ratio
        def coef(n):
            return quad(lambda t: sin(t)*sin((n+1)*t)*exp(r*(np.cos(t)-1))/(n+1),
                        0, pi, epsabs=1.e-14)[0]
        assert abs(coef(k)/coef(0)-ratio(k,r)) < 2.e-12
        p = quad(lambda u: (derivative(lam,u)-derivative(0,u))/u, beta, r)[0]
        assert abs(p-log(ratio(k,r)/ratio(k,beta))) < 1.e-9
        c = 15 * beta
        assert derivative(c+lam,r)-derivative(c,r) >= (
            sqrt(r*r+1+c+lam)-sqrt(r*r+1+c))-1.e-10

# Discrete reversible resolvent version of the norm calculation in section 4.
rng = np.random.default_rng(290)
for n in [4, 23]:
    h = np.exp(rng.normal(size=n))
    f = rng.normal(size=n)
    a = 4.3
    W = rng.random((n,n))
    W += W.T
    L = np.diag(W.sum(axis=1))-W
    U = np.linalg.inv(np.eye(n)+L/a)
    G = U @ h
    J = .5*np.sum(h[:,None]*U*h[None,:]*(f[:,None]-f[None,:])**2)
    v = (U @ (h*f))/G
    # Ground-state transform on a graph has product G_i G_j on each edge.
    opt = np.sum(G*h*(f-v)**2)+.5*np.sum(
        W*G[:,None]*G[None,:]*(v[:,None]-v[None,:])**2)/a
    assert abs(opt-J) < 1.e-10
    assert abs(np.sum(G*h*(f-v)**2)-J) > .001

# The Gram derivative equals twice the symmetric jump form at equal arms.
W = np.array([[.0, .7, .1], [.7, .0, .2], [.1, .2, .0]])
L = np.diag(W.sum(axis=1))-W
h = np.array([.3, .7, 1.2])
f = np.array([1., -1., 3.])
slope = 2*(h*f) @ L @ (h*f)-2*(h*f*f) @ L @ h
energy = .5*np.sum(W*h[:,None]*h[None,:]*(f[:,None]-f[None,:])**2)
assert abs(slope-2*energy)<1.e-12 and abs(slope-energy)>.05

for n in [5, 31, 201, 801]:
    k = (n-1)//2
    ties = comb(2*k,k)*3**k/16**k
    assert ties <= (sqrt(3)/2)**(n-1)*(1+1.e-12)
assert n*ties < 1.e-40
assert .25 < 1-22/(3*pi*pi) < .26
print("AR290 angular kernels, resolvent, factor two, common bit and tuning passed")
