"""Finite diagnostics, not proofs of the Ward estimate or a continuum limit."""
import numpy as np
from itertools import combinations
from math import pi, sinh, exp, log2
rng=np.random.default_rng(610)
# Check the orientation signs on the two paths reversing three steps.
links={}
for x in range(8):
    for i in range(3):
        if not (x >> i)&1:
            z=rng.normal(size=4)
            a,b,c,d=z/np.linalg.norm(z)
            links[x,i]=np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]])
def path(x,order):
    u=np.eye(2)
    for i in order:
        u=u@links[x,i]
        x+=1<<i
    return u

def swap_product(order,swaps):
    v=np.eye(2)
    for j in swaps:
        orig=path(0,order)
        prefix=path(0,order[:j])
        x=sum(1<<i for i in order[:j])
        ab=order[j:j+2]
        face=path(x,ab)@path(x,ab[::-1]).conj().T
        order[j:j+2]=ab[::-1]
        f=prefix@face@prefix.conj().T
        assert np.allclose(f@path(0,order),orig)
        v=v@f
    return v
assert np.allclose(swap_product([0,1,2],[0,1,0]),swap_product([0,1,2],[1,0,1]))
print("Noncommuting cube transports passed")

# Explicit matrix of forward exterior differences at generic momentum.
def exterior(k,d):
    src=list(combinations(range(4),k))
    tgt=list(combinations(range(4),k+1))
    out=np.zeros((len(tgt),len(src)),dtype=complex)
    for i,S in enumerate(tgt):
        for j,v in enumerate(S):
            out[i,src.index(S[:j]+S[j+1:])]=(-1)**j*d[v]
    return out
for _ in range(20):
    d=np.exp(1j*rng.uniform(-pi,pi,4))-1
    w=np.vdot(d,d)
    u,v=exterior(1,d),exterior(2,d)
    p=u@u.conj().T/w
    assert np.allclose(p+v.conj().T@v/w,np.eye(6))
    assert np.allclose(p@p,p)
    assert abs(p[3,3]-(abs(d[1])**2+abs(d[2])**2)/w)<1.e-12
print("Form projection and 12-entry passed")

# Enumerate shifts in one coordinate. Common cell for a neighbor
# is governed by its single varying coordinate.
for m in [4,8,16,32,64]:
    R=m*m
    for r in (m,2*m,4*m,R):
        x=np.arange(-r,r)
        total=0
        for q in range(R//m):
            a=4*R+2*m+4*m*q
            assert (a%(4*m))==2*m and (a+8*m)%(4*m)==2*m
            s=2*((a+x+1)&(-(a+x+1)))
            assert min(s)>=2 and max(s)<=16*R
            total+=sum(s)
        assert total/(R//m)<=64*r*log2(2*R)
print("Dyadic offsets and averaged seam counts passed")

# Compare a time-frequency sum with the periodic image formula.
for r in [.2,.6,1.]:
    p=np.arange(1,2001)
    k=2*pi*p/2000
    for t in [7,8,9]:
        coef=np.mean(np.cos(t*k)/(2*np.cosh(r)-2*np.cos(k)))
        val=(exp(-r*t)+exp(-r*(2000-t)))/(2*sinh(r)*(1-exp(-2000*r)))
        assert abs(coef-val)<1.e-11 and val>0
    z,w=np.polynomial.legendre.leggauss(32)
    avg=np.dot(w,np.exp(-r*z))/2
    assert abs(avg-sinh(r)/r)<1.e-13 and avg>1
print("Positive temporal image sum and independent color average passed")
