"""Finite diagnostics for shared initial slices. No physical limit inferred."""
import numpy as np
from math import ceil, pi, sqrt, log, exp
from fractions import Fraction as Q

# The first crossing cannot occur on an accepted small-generator row.
assert 1-Q(26,27)**2==Q(53,729)
assert Q(2,27)-Q(7,20)*Q(1,20)**2 > Q(53,729)
assert log(2)-15/64>log(4/3)
assert Q(1,2)*54==27

def orbit(T,perm,m):
    T=T/np.linalg.eigvalsh(T)[-1]
    assert np.min(T)>=0 and np.linalg.eigvalsh(T).min()>-1e-12
    assert np.allclose(T[np.ix_(perm,perm)],T)
    A=np.linalg.matrix_power(T,m)
    P=A**2/np.sum(A**2)
    mu=P.sum(axis=1)
    cond=P/mu[:,None]
    U=np.sqrt(cond)
    C=np.clip(U@U.T,0,1)
    np.fill_diagonal(C,1.)
    scores=(cond*C).sum(axis=1)
    assert np.allclose(scores,scores[perm])
    inds=np.arange(len(T))
    for shift in range(len(T)):
        inds=inds[perm]
        ov=C[np.arange(len(T)),inds]
        f=(1-ov)*ov**2/2
        assert np.all(scores**2<=1-f+1e-11)
        assert abs(mu@ov - np.trace((A@A)[inds,:])/np.trace(A@A))<1e-10
        stable=(scores>=26/27)&(2-2*C[np.arange(len(T)),perm]<=1/400)
        assert np.all(ov[stable]>2/3-1e-11)
    arm=(cond*(1-np.arccos(C)/pi)).sum(axis=1)
    p=mu@(scores>=26/27)
    for q in (17,101,15013,10**8):
        h=ceil(27*log(q))
        assert mu@(arm**h)<=p+1/sqrt(q)+1e-10
        assert mu@(scores**ceil(13.5*log(q)))<=p+1/sqrt(q)+1e-10
        assert (mu@arm)**h <= mu@(arm**h)+1e-11
    return mu,arm,scores

for n in (4,7,29,120):
    shift=(np.arange(n)+1)%n
    P=np.eye(n)[shift]
    for alpha in (.02,.2,.49):
        T=(1-alpha)*np.eye(n)+alpha*(P+P.T)/2
        for m in (2,3,11): orbit(T,shift,m)
print('Orbit, mixture, shift and power inequalities passed on 36 cyclic tests.')

# A stable isolated state of mass 1/21 plus ten transitive sectors of trace 2.
# Each sector has eigenvalues 1 (once) and 1/2 (sixteen times) at a single step.
n=17
rho=.5
T=np.zeros((10*n+1,10*n+1))
T[0,0]=1.
T[1:,1:]=np.kron(np.eye(10),rho*np.eye(n)+(1-rho)/n)
perm=np.r_[0,np.arange(1,10*n+1).reshape(10,n)[:,(np.arange(n)+1)%n].ravel()]
mu,arm,scores=orbit(T,perm,2)
p=mu@(scores>=26/27)
assert abs(p-1/21)<1e-13 and np.max(scores[1:])<.9
q=10**6
h=ceil(27*log(q))
shared=mu@(arm**h)
separate=(mu@arm)**h
assert shared>=4/sqrt(q) and separate<1e-12
print('Shared versus fresh start probabilities at h=%d: %.6g, %.6g'%(h,shared,separate))
# Rounding of time and q in (S4). Work with exact integer sides.
L=10**30
F=170.
margin=[]
for j in range(15):
    ell=log(L)
    u=4*ceil(ell**2/4)
    q0=exp((ell-log(64*u*ell))/3) if ell<1400 else None
    # Bracket the floor by integer bisection, taking a rational value for ell.
    lo,hi=1,1<<(L.bit_length()//3+2)
    a,b=ell.as_integer_ratio()
    while hi>lo+1:
        mid=(lo+hi)//2
        if 64*mid**3*u*a<=b*L: lo=mid
        else: hi=mid
    if q0: assert abs(log(q0)-log(lo))<.0001
    q=lo
    cost=15*exp(3*log(q)+log(u)-ell)
    assert cost<=15/(64*ell)+1e-11
    small=F<=ell
    F=(1+cost)*F+log(q)/2-log(2)
    L*=q
    if small: margin.append(F-(log(L)-log(u))/2)
assert len(margin)>=5 and all(a>b for a,b in zip(margin,margin[1:]))
for q in (100,10**5,10**9):
    entropy=.25*log(q)-.5*log(12)
    assert abs(exp(-2*(entropy+log(2)))-3/sqrt(q))<1.e-12
print('Growth recursion, strict overhead margin and entropy constants passed.')
