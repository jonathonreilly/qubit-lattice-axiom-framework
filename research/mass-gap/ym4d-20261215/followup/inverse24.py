"""Finite diagnostics for IH24, not proof verification."""
import math
import numpy as np

# Nonuniform normalized three-sector Markov control; a vanishing-probability
# sector carries most of the norm of a centered real slow state.
for rare in [1e-3, 1e-9]:
    pi = np.array([rare, .6*(1-rare), .4*(1-rare)])
    f = np.array([rare**(-.5), -.03, .03])
    f -= pi@f
    f /= math.sqrt(pi@f**2)
    lam = 1-1e-11
    R = lam*np.eye(3)+(1-lam)*np.tile(pi,(3,1))
    u = 4
    Ru = np.linalg.matrix_power(R,u)
    J = pi[:,None]*Ru
    d = .5*np.sum(J*(f[:,None]-f[None,:])**2)
    assert pi[0]*f[0]**2 > .99
    assert np.all(R>0) and d<1e-9
    assert np.trace(Ru) <= 3
    eps,s,gamma = .08,.2,.95
    L = 1+1/(eps*s)
    vals = []
    for omega in np.linspace(0,s,1000,endpoint=False):
        ell = (np.log(abs(f))-omega)/s
        i = np.floor(ell).astype(int)
        hat = np.minimum(1,np.minimum(ell-i,i+1-ell)/eps)
        keys = [(int(np.sign(t)),int(k)) for t,k in zip(f,i)]
        unique = sorted(set(keys))
        H = np.zeros((len(f),len(unique)))
        for j,k in enumerate(keys):
            H[j,unique.index(k)] = f[j]*hat[j]
        masses = pi@H**2
        vals.append((masses.sum(),omega,H,unique))
    assert np.mean([v[0] for v in vals]) >= 1-2*eps
    mass,omega,H,unique = max(vals,key=lambda v:v[0])
    assert mass >= 1-2*eps
    assert np.allclose(H.T@(pi[:,None]*H),np.diag(pi@H**2))
    E = .5*np.sum(J*np.sum((H[:,None,:]-H[None,:,:])**2,axis=2))
    assert E <= L**2*d+1e-14
    Z = np.sqrt(pi)[:,None]*Ru/np.sqrt(pi)[None,:]
    eig,vec = np.linalg.eigh(Z)
    P = vec[:,eig>=gamma]@vec[:,eig>=gamma].T
    r = round(np.trace(P))
    G = np.sqrt(pi)[:,None]*H
    assert np.linalg.norm((np.eye(3)-P)@G)**2 <= L**2*d/(1-gamma)+1e-12
    m = pi@H**2
    top = np.argsort(m)[-r:]
    assert m[top].sum() >= 1-2*eps-L**2*d/(1-gamma)-1e-12
    F = np.zeros_like(f)
    ell = (np.log(abs(f))-omega)/s
    for k in top:
        sign,j = unique[k]
        A = (np.sign(f)==sign)&(np.floor(ell)==j)
        F[A] = sign*math.exp(omega+j*s)
    assert pi@(F-f)**2 <= 2*eps+L**2*d/(1-gamma)+(1-math.exp(-s))**2+1e-12
    # Simple failed control: dropping rare-sector mass on probability alone
    # incurs nearly unit error although its probability is vanishing.
    assert pi[0]*f[0]**2 > .99 and rare<.01
print("normalized rank, weighted hats and finite-level localization pass even with rare dominant amplitude")

# The heat bound really needs rank, not an arbitrary smaller integer.
pi = np.full(3,1/3)
f = np.array([-1.,.1,.9])
f/=math.sqrt(pi@f**2)
eps,s=.01,.05
# Any one signed interval of log width s can capture at most the largest
# one-point squared mass, since the two positive magnitudes are separated.
assert np.max(pi*f**2) < .6
assert 1-2*eps > .9

# Array Lipschitz across zero, same sign boundaries and many log decades.
omega = .17
eps,s=.11,.3
L=1+1/(eps*s)
x = np.r_[-np.exp(np.linspace(-8,5,130)),0.,np.exp(np.linspace(-8,5,130))]
keys = [(int(np.sign(t)),int(math.floor((math.log(abs(t))-omega)/s))) if t!=0 else (0,0) for t in x]
uni = sorted(set(keys))
A = np.zeros((len(x),len(uni)))
for j,t in enumerate(x):
    if t==0: continue
    ell=(math.log(abs(t))-omega)/s
    k=math.floor(ell)
    A[j,uni.index(keys[j])] = t*min(1.,(ell-k)/eps,(1+k-ell)/eps)
for j in range(len(x)):
    assert np.max(np.linalg.norm(A[j]-A,axis=1)-L*abs(x[j]-x)) < 1e-10
print("global array Lipschitz and too-small-rank negative control pass")
