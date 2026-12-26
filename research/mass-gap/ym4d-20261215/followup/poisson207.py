"""PC207. Finite checks by positive products and enumeration. Python 3, NumPy."""
from itertools import product
from math import exp, factorial, log
import numpy as np

# Four nonorthogonal rows and two incident oriented links. Project a shared
# center gauge by one sign at the common vertex. Artificial finite quadrature.
basis = np.eye(4)
x = np.array([[basis[0], basis[1]], [basis[1], -basis[0]],
              [(basis[1]+basis[0])/2**0.5, basis[1]], [-basis[0], basis[3]]])
beta = .37
mag = np.array([.61, .75, .55, .81])
T = np.zeros((4,4))
R = T.copy()
bad = T.copy()
for a,b in product([-1,1],repeat=2):
    y,z = x*a,x*b
    ly = np.concatenate((1+y/2,1-y/2),axis=-1)
    lz = np.concatenate((1+z/2,1-z/2),axis=-1)
    d = ly[:,None,:,:]*lz[None,:,:,:]
    w = np.outer(mag,mag)*exp(-2*beta)/4
    dot = (y[:,None]*z[None,:]).sum(axis=(2,3))
    T += w*np.exp(beta*dot)
    R += w*np.exp(2*beta*(d-1).sum(axis=(2,3)))
    bad += w*np.exp(2*beta*(d-1).sum(axis=(2,3))+beta*dot)
    assert np.allclose(2*beta*d.sum(axis=(2,3)),32*beta+beta*dot)
assert np.max(np.abs(T-R)) < 1e-14
assert np.min(np.linalg.eigvalsh(R)) > -1e-13
assert np.max(np.abs(T-bad)) > .05

# Binary example, finite positive approximants to F and the opposite counts.
beta = .13
x = np.array([-1,1])
l = np.array([1+x/2,1-x/2])
K = np.exp(beta*np.outer(x,x))
idx = np.array(list(product(range(15), repeat=2)))
def probs(mean):
    return np.array([exp(-mean)*mean**k/factorial(k) for k in range(15)])
p = probs(2*beta)
F = np.prod(l[None,:,:]**idx[:,:,None],axis=1).T*np.sqrt(p[idx].prod(axis=1))
assert np.max(np.abs(F@F.T-K)) < 1e-13
L = F.T@F/np.linalg.norm(K,2)
B = 4
P = (L@L)**2
G = log(P.sum())
assert abs(G-log(1+np.tanh(beta)**B))<1e-13
P /= P.sum()
H = np.outer(P.sum(axis=1), P.sum(axis=0))
aff = np.sqrt(P*H).sum()
I = (P*np.log(P/H)).sum()
assert G <= I <= 2*log(1+np.tanh(beta)**2)-G
assert exp(-1.5*G) <= aff <= exp(-.5*G)

# Arbitrary finite posterior. Compare a direct Poisson mixture with the
# quadratic variation formula at zero additional exposure, including no mark.
mass = np.array([.12,.21,.39,.28])
d = np.array([.25,2.25,.75,1.5])
r = np.array([2.25,.75,1.5,.25])*2*beta
jump = (mass@(d*r) - (mass@d)*(mass@r))**2/(mass@r)
def gain(t):
    M = np.stack([probs(t*m) for m in r])*mass[:,None]
    return ((d@M)**2/M.sum(axis=0)).sum()-(mass@d)**2
h=1e-4
assert abs((4*gain(h/2)-gain(h))/h-jump)<1e-9
assert jump>1e-4

# A masked sign has zero unconditional covariance. A common disclosure
# makes the conditional covariance nonzero. Independent masks erase it.
X,Y = np.array(list(product([-1,1],repeat=2))).T
Z = X*Y
assert (X*Z).mean()==0
assert all(abs((X[Y==a]*Z[Y==a]).mean())==1 for a in [-1,1])
print("PC207 finite comparisons passed", round(G,9),round(I,9),round(jump,9))
