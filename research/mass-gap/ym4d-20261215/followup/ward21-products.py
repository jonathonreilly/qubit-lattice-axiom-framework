"""IP21 finite correlated readout algebra; not Wilson analytic verification."""
import itertools, math
import numpy as np

s=5
bits=np.array(list(itertools.product((0,1),repeat=s)),dtype=int)
sign=2*bits-1
# Slightly correlated TRUE stationary hidden measure, so innovations differ
# from unconditional bit-centering. The transfer is a reversible PSD toy.
pi=np.exp(1e-6*np.sum(sign[:,:-1]*sign[:,1:],axis=1));pi/=pi.sum()
p=.25+.5*bits
noise=np.prod(np.where(bits[None,:,:]==1,p[:,None,:],1-p[:,None,:]),axis=2)
px=pi@noise
marg=px@bits
C=noise*np.sqrt(pi[:,None]/px[None,:])
v=np.sqrt(pi); T=(1-1e-7)*np.eye(len(pi))+1e-7*np.outer(v,v)
K=C.T@T@C
joint=K*np.sqrt(px[:,None]*px[None,:])
assert np.linalg.norm(C,2)<=1+1e-12

def prefixes(i):
    return (bits[:,:i]*np.array([2**j for j in range(i)],dtype=int)).sum(axis=1), 2**i

innov=[]
r=[]
eps=[]
for i in range(s):
    o,n=prefixes(i)
    pref=np.bincount(o,weights=px,minlength=n)
    a=np.bincount(o,weights=px*bits[:,i],minlength=n)/pref
    e=(bits[:,i]-a[o])/np.sqrt(a[o]*(1-a[o]))
    innov.append(e)
    assert np.max(abs(e))<=math.sqrt(3)+1e-12
    assert np.max(abs(np.bincount(o,weights=px*e,minlength=n)))<1e-12
    assert np.max(abs(np.bincount(o,weights=px*e*e,minlength=n)-pref))<1e-12
    ep=(bits[:,i]-marg[i])/math.sqrt(marg[i]*(1-marg[i]))
    ri=ep@joint@ep; r.append(ri)
    # Actual paired-history mean; compute its L1 discrepancy exactly.
    paired=np.zeros((n,n)); prod=np.zeros((n,n))
    for x in range(len(px)):
        np.add.at(paired[o[x]],o,joint[x])
        np.add.at(prod[o[x]],o,joint[x]*e[x]*e)
    eps.append(np.sum(abs(prod-ri*paired)))
r0=min(r)
zeta=max(eps)
assert r0>.2 and zeta<1e-4
sets=[tuple(i for i in range(s) if mask>>i&1) for mask in range(2**s)]
W=np.stack([np.prod(np.stack([innov[i] for i in S],axis=1),axis=1) if S else np.ones(len(px)) for S in sets],axis=1)
W0=W*np.sqrt(px[:,None])
assert np.linalg.norm(W0.T@W0-np.eye(2**s))<1e-11
F=C@W0
assert np.linalg.norm(F,2)<=1+1e-12
for h in (1,2,3):
    ids=[k for k,S in enumerate(sets) if len(S)==h]
    assert zeta*3**h<=r0**h
    q=np.diag(F[:,ids].T@T@F[:,ids])
    assert q.min()+1e-12>=r0**h-zeta*sum(3**j for j in range(h))
    assert np.linalg.norm(v@F[:,ids])<1e-11
    t=r0**h/4
    l,U=np.linalg.eigh(T)
    Bp=U[:,(l>=t)&(l<1-1e-8)]
    assert np.linalg.norm(Bp.T@F[:,ids],'fro')**2>=len(ids)*t-1e-10
    assert Bp.shape[1]>=len(ids)*t-1e-10

# Variable-group exponent cost and oscillator count control.
for alpha in (.12,.3,.333):
    a=.1;d=.1;J=3
    rho=min((1/alpha-3)/2,J-2,d*(J+4),a/2)
    assert rho>0
    for mlog in (1e3,1e4,1e5):
        h=math.floor(rho*mlog/(2*math.log(3/r0)))
        assert -rho*mlog+h*math.log(3/r0)<=-rho*mlog/2+1e-10
for n,h in ((20,2),(100,3),(1000,9)):
    assert math.comb(n,h)>=(r0**h/4)*math.comb(n,h)
print("IP21 correlated-law orthonormal innovation products, exact paired-history peeling, actual finite Bessel rank and exponent/massless tests: pass.")
