"""Finite normalization and failure controls for FT112. Python 3 and NumPy."""
from fractions import Fraction as F
import numpy as np

for p, cl, allow in [(F(2,5),4,F(25,4)), (F(1,16),F(13,4),F(37,4))]:
    margin = F(17,4)*(3+2*p)-4*cl
    assert margin > 0 and 11*(1-p) > allow
    print("motion margin", margin, "log-cost power saved", 11*(1-p)-allow)
assert F(17,4)*(3+2*F(13,34)) == 16
assert F(17,4)*(3+2*F(3,8)) < 16

# A finite two-axis proxy with a complex mark that depends on both ends.
# Enumerate periodic configurations, independently of the slab expansion.
n = 4
rows = 2*((np.arange(2**n)[:, None] >> np.arange(n)) & 1)-1
paths = ((np.arange(2**(n*n))[:, None] >> (n*np.arange(n))) & (2**n-1))
spins = rows[paths]
def mark(u,v):
    return u[...,0]+.37*v[...,1]+1j*(u[...,1]*v[...,0]+.05)
def close(x,y):
    np.testing.assert_allclose(x, y, rtol=1e-10, atol=1e-11)
for beta in [.04,.25,.57]:
    weight = np.exp(beta*(spins*(np.roll(spins,1,axis=1)+
                                  np.roll(spins,1,axis=2))).sum(axis=(1,2)))
    weight /= weight.sum()
    def avg(y):
        return weight @ y
    h = (rows*np.roll(rows,1,axis=1)).sum(axis=1)
    T = np.exp(beta*(rows@rows.T + .5*(h[:,None]+h[None,:])))
    r,U = np.linalg.eigh(T)
    assert np.min(r)>0
    R = T/r[-1]
    r = r/r[-1]
    Z = sum(r**n)
    K = U.T@(R*mark(rows[:,None],rows[None,:]))@U
    f = mark(spins[:,0], spins[:,1])
    b2 = avg(abs(f)**2)
    for k in range(1,n):
        g = mark(spins[:,k], spins[:,(k+1)%n])
        W = r[:,None]**(n-k-1)*r[None,:]**(k-1)/Z
        close(avg(f.conj()*g), (K.conj()*K.T*W).sum())
        assert (abs(K*K.T)*W).sum() <= b2+1e-10
    rev = mark(spins[:,0], spins[:,-1])
    for t in range(3):
        g = mark(spins[:,t],spins[:,t+1])
        W = r[:,None]**t*r[None,:]**(n-2-t)/Z
        close(avg(rev.conj()*g), (abs(K)**2*W).sum())
    assert abs(avg(rev.conj()*f) - (abs(K.T)**2*r[None,:]**2).sum()/Z) > .001
    X = K*r[None,:]-K*r[:,None]
    forward = f-mark(spins[:,1],spins[:,2])
    backward = rev-mark(spins[:,-1],spins[:,-2])
    close(avg(backward.conj()*forward), (abs(X)**2).sum()/Z)
    print("exact path enumeration versus marked traces", beta, "ok")
for s in [100,1000,10000]:
    x=np.exp(-np.log(s)/s**2)
    purity=(1+x*x)/(1+x)**2
    assert purity>=.5-1e-14 and s**.4*(1-x)<.004
print("unobserved slow doublet passes scalar purity and fails separation")
