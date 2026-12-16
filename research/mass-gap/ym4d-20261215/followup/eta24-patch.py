"""Finite tests for the EP24 deterministic patch integral."""
import numpy as np
from scipy.special import roots_jacobi, iv
from itertools import product

def beta_rule(n, a, b):
    x,w=roots_jacobi(n,b-1,a-1)
    return (x+1)/2, w/w.sum()

def sphere_rule(n):
    Ts, Ws = zip(*(beta_rule(n,0.5,b) for b in (1.5,1.0,0.5)))
    # independent stick variables followed by fair signs
    grid=np.array(list(product(*Ts)))
    mass=np.prod(np.array(list(product(*Ws))),axis=1)
    t1,t2,t3=grid.T
    sq=np.column_stack([t1,(1-t1)*t2,(1-t1)*(1-t2)*t3,
                        (1-t1)*(1-t2)*(1-t3)])
    signs=np.array(list(product((-1,1),repeat=4)))
    pts=(np.sqrt(sq)[:,None,:]*signs[None,:,:]).reshape(-1,4)
    w=np.repeat(mass/16,16)
    assert np.all(w>0)
    assert abs(w.sum()-1)<2e-14
    assert np.max(abs(np.sum(pts*pts,axis=1)-1))<2e-15
    return pts,w

x,w=sphere_rule(12)
def moment(p):
    return w @ np.prod(x**np.array(p)[None,:],axis=1)
for powers,expected in [
    ((0,0,0,0),1),((2,0,0,0),1/4),
    ((4,0,0,0),1/8),((2,0,2,0),1/24),
    ((6,0,0,0),5/64),((1,1,0,0),0),
    ((3,2,1,0),0),((2,2,2,2),1/(4*6*8*10))]:
    assert abs(moment(powers)-expected)<3e-14

# Unit staples defining actual one-link Wilson conditional integral.
a = np.array([1.,0.,0.,0.])
staples=np.array([a,[0.,1.,0.,0.],[0.,0.,1.,0.],[0.,0.,0.,1.],
                   [-1.,0.,0.,0.],[0.,-1.,0.,0.]])
assert np.allclose(np.linalg.norm(staples,axis=1),1)
S=staples.sum(axis=0); S1=S-2*a
def part(beta,S):
    t=beta*np.linalg.norm(S)
    return np.exp(-6*beta)*(1 if t==0 else 2*iv(1,t)/t)
def quad(beta,S):
    return w @ np.exp(-beta*(6-x@S))
for beta in (2.,4.):
    for s in (S,S1,np.zeros(4),np.array([1e-7,0.,0.,0.])):
        assert abs(quad(beta,s)/part(beta,s)-1)<5e-12
    for eta in (0.,1e-10,0.3,1.):
        R=eta**2*part(beta,S1)/part(beta,S)
        Rq=eta**2*quad(beta,S1)/quad(beta,S)
        g=R/(1+R); gq=Rq/(1+Rq)
        assert abs(g-gq)<1e-10*eta**2 if eta else g==gq==0
    # Weighted transport bound using a small outside-staple perturbation.
    Sp=S+0.02*np.array([0.,1.,0.,0.])
    R=0.01*part(beta,S1)/part(beta,S)
    Rp=0.01*part(beta,Sp-2*a)/part(beta,Sp)
    Delta=2*beta*np.linalg.norm(Sp-S)
    assert abs(np.log(R/Rp))<=Delta
    g,gp=R/(1+R),Rp/(1+Rp)
    assert abs(g-gp)<=min(g,gp)*np.expm1(Delta)
print("EP24 positive Haar cubature, Bessel odds, eta-weighted approximation and transport diagnostics passed.")
