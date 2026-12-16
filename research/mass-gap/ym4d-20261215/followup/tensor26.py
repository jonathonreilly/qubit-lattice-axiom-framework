#!/usr/bin/env python3
"""Finite entropy and locality diagnostics for TE26, not Wilson proof verification."""
import itertools, math
import numpy as np

def dkl(p,q):
    p=np.asarray(p);q=np.asarray(q);mask=p>0
    return np.sum(p[mask]*np.log(p[mask]/q[mask]))

def normalize(x):
    return x/x.sum()

# positive PSD near-neighbor spin transfer (not SU(2))
n=4; X=np.array(list(itertools.product([-1,1],repeat=n)),float); k=len(X)
bs,bt=.91,1.27
W=bs*np.sum(X*np.roll(X,1,axis=1),axis=1)
T=np.exp((W[:,None]+W[None,:])/2+bt*(X@X.T))
vals,vecs=np.linalg.eigh(T); psi=vecs[:,-1]
if psi.sum()<0: psi=-psi
r=vals[-1]; pi=psi**2
R=T*psi[None,:]/psi[:,None]/r
assert np.max(np.abs(R.sum(axis=1)-1))<1e-12
assert np.min(vals)>0
assert np.max(np.abs(pi[:,None]*R-pi[None,:]*R.T))<1e-12
# positive and rare-supported amplitude lift, exact rate and local error
for f0 in [np.abs(np.sum(X,axis=1))+.13,np.exp(-.6*np.sum(X,axis=1)),(np.sum(X,axis=1)==n).astype(float)]:
    f=f0/np.sqrt(np.dot(pi,f0*f0)); Rf=R@f; C=np.dot(pi,f*Rf)
    Q=R*f[None,:]/Rf[:,None]; nu=pi*f*Rf/C
    assert np.max(np.abs(Q.sum(axis=1)-1))<1e-12
    assert np.max(np.abs(nu@Q-nu))<1e-12
    Jf=nu[:,None]*Q
    J=pi[:,None]*R
    assert np.max(np.abs(Jf-J*f[:,None]*f[None,:]/C))<1e-12
    nz=nu>0
    kap=np.dot(nu[nz],np.log(f[nz]/Rf[nz]))
    assert abs(kap-sum(nu[i]*dkl(Q[i],R[i]) for i in range(k)))<1e-12
    assert -.0000000001<=kap<=-math.log(C)+1e-12
    assert np.sum(np.abs(nu-pi*f*f))/2 <= (np.sqrt(max(0,1-C))+(1-C))/(2*C)+1e-12
    trip=nu[:,None,None]*Q[:,:,None]*Q[None,:,:]
    reftrip=nu[:,None,None]*R[:,:,None]*R[None,:,:]
    assert abs(dkl(trip.ravel(),reftrip.ravel())-2*kap)<1e-11
    # actual local boundary record: previous/next same site, both spatial neighbors
    deltas=[]; ward=[]
    for e in range(n):
        counts={}
        for i,j,l in itertools.product(range(k),repeat=3):
            b=(X[i,e],X[l,e],X[j,(e-1)%n],X[j,(e+1)%n])
            counts.setdefault(b,np.zeros(2))[int(X[j,e]>0)]+=trip[i,j,l]
        de=we=0.
        for b,cnt in counts.items():
            mass=cnt.sum()
            if mass<=0:continue
            B=bt*(b[0]+b[1])+bs*(b[2]+b[3])
            mu=normalize(np.exp(B*np.array([-1,1])))
            cond=cnt/mass
            de+=mass*dkl(cond,mu)
            we+=mass*abs(cond[1]-mu[1])
        deltas.append(de);ward.append(we)
    # cycle link conflict graph 2-color, both parity classes with L=2 per color
    assert sum(deltas[::2])<=2*kap+1e-12
    assert sum(deltas[1::2])<=2*kap+1e-12
    assert sum(deltas)<=4*kap+1e-12
    print("spin C %.9g rate %.9g global local-boundary KL %.9g <= %.9g"%(C,kap,sum(deltas),4*kap))
    # TE26.10 applied to joint over conditional boundary; test arbitrary Bernoulli
    for p,w in [(1e-5,1e-6),(.1,.4),(.0,.0001),(.99,.9)]:
        d=dkl([p,1-p],[w,1-w]); assert abs(p-w)<=2*math.sqrt(w*d)+d+1e-14
# parity failure of full-complement sum
for k in [3,8]:
    ref=np.ones(2**k)/2**k; p=ref.copy()
    for j in range(2**k):
        p[j] *= 2 if j.bit_count()%2==0 else 0
    assert abs(dkl(p,ref)-math.log(2))<1e-12
    assert k*math.log(2)>dkl(p,ref)
print("Parity control: full complement sum is not bounded by joint entropy")
# rare phase: no rarity price in rate
for rho in [1e-2,1e-100]:
    a=.01;lam=math.exp(-a*a);theta=lam+(1-lam)*rho
    assert -math.log(theta)<=a*a+1e-15
    print("rare pi",rho,"exact rate",-math.log(theta),"physical edge",a)
# Gaussian massless regulator, zero-mode heat
for a in [1e-2,1e-4,1e-6]:
    omega=2*math.asinh(a*a/2);lam=math.exp(-omega)
    C=2/math.pi*(math.sqrt(max(0,1-lam*lam))+lam*math.asin(lam))
    assert C+1e-14>=lam
    assert -math.log(C)<=omega+1e-13
    heat=1/(-math.expm1(-round(1/a)*omega))
    print("massless zero-mode a",a,"edge",omega/a,"heat lower",heat)
print("TE26 finite checks passed")
# TE26.5: attaching identical normalized crossing variables pays zero extra KL.
# The positive toy hidden crossing law below is not a Wilson sampler.
hid=np.exp(np.stack([.7*X@X.T,-.7*X@X.T],axis=-1))
hid/=hid.sum(axis=-1,keepdims=True)
assert abs(dkl((Jf[...,None]*hid).ravel(),(nu[:,None,None]*R[...,None]*hid).ravel())-kap)<1e-12
# Explicit spatial-periodic/open-time four-dimensional plaquette conflict graph.
nsp=4; L=4
vertices=list(itertools.product(range(nsp),range(nsp),range(nsp),range(L+1)))
def shift(v,d):
    w=list(v);w[d]+=1
    if d<3:w[d]%=nsp
    return tuple(w)
def active(edge):
    v,d=edge
    return d==3 or 0<v[3]<L
adj={}
for v in vertices:
    for d1 in range(4):
        for d2 in range(d1+1,4):
            if d2==3 and v[3]==L:continue
            face=[(v,d1),(v,d2),(shift(v,d1),d2),(shift(v,d2),d1)]
            act=[e for e in face if active(e)]
            for e in act:adj.setdefault(e,set()).update(x for x in act if x!=e)
assert len(adj)==nsp**3*(3*(L-1)+L)
assert max(map(len,adj.values()))<=18
colors={}
for e,nb in adj.items():
    blocked={colors[x] for x in nb if x in colors}
    colors[e]=next(c for c in range(19) if c not in blocked)
assert all(colors[e]!=colors[x] for e,nb in adj.items() for x in nb)
print("TE26.5 attachment KL unchanged; spacetime graph",len(adj),"degree",max(map(len,adj.values())),"greedy colors",1+max(colors.values()))
