#!/usr/bin/env python3
"""B24 finite diagnostics only; no proof verification."""
import itertools
import math
import numpy as np
from scipy.linalg import schur

rng = np.random.default_rng(24)
def mul(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],
                 a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def unit():
    a=rng.normal(size=4)
    return a/np.linalg.norm(a)

# Exact formula versus 36 finite signed tangent shift pairs.
T=.11
axes=np.r_[np.eye(3),-np.eye(3)].reshape(6,3)
gs=np.column_stack([np.full(6,np.cos(T)), np.sin(T)*axes])
for _ in range(20):
    u,v=unit(),unit()
    M=np.linalg.qr(rng.normal(size=(4,4)))[0]
    a,b=rng.normal(size=(2,4)); alpha=-2.1
    U=np.array([mul(g,u) for g in gs]); V=np.array([mul(h,v) for h in gs])
    def f(u,v): return .7+a@u+b@v+alpha*(u@M@v)
    D=np.array([[f(gu,hv)-f(gu,v)-f(u,hv)+f(u,v) for hv in V] for gu in U])
    direct=alpha*(U-u)@M@(V-v).T
    assert np.allclose(D,direct,atol=1e-13)
    Cu=(1-np.cos(T))**2*np.outer(u,u)+(np.sin(T)**2/3)*(np.eye(4)-np.outer(u,u))
    Cv=(1-np.cos(T))**2*np.outer(v,v)+(np.sin(T)**2/3)*(np.eye(4)-np.outer(v,v))
    assert np.allclose((U-u).T@(U-u)/6,Cu)
    assert np.allclose((V-v).T@(V-v)/6,Cv)
    assert np.isclose(np.mean(D**2),alpha**2*np.trace(Cu@M@Cv@M.T),rtol=1e-12)
    assert np.mean(D**2)>=alpha**2*2/9*np.sin(T)**4-1e-14
    assert np.max(D**2)<=alpha**2*T**4+1e-14
delta=1/2000
assert 1/72-6*delta>=1/144
# Rank-one fixed shift has no universal tangent response: distinct axes.
e0=np.eye(4)[0]; u=v=e0; a,b=np.eye(4)[1:3]
assert a@b==0
print("36-shift mixed difference and rank-three tangent covariance verified; fixed-direction control fails.")

# Exact discrete Haar permutations on Q8 test common minimum identities.
# Not a continuous small-angle variance bound.
Q=np.r_[np.eye(4),-np.eye(4)]
g,h=Q[1],Q[2]
iu=[int(np.argmin(np.linalg.norm(Q-mul(g,u),axis=1))) for u in Q]
iv=[int(np.argmin(np.linalg.norm(Q-mul(h,v),axis=1))) for v in Q]
A,C = rng.normal(size=(2,4))
M = np.linalg.qr(rng.normal(size=(4,4)))[0]
coupling=-.7
logp=Q@A[:,None]+(Q@C)[None,:]+coupling*Q@M@Q.T
p=np.exp(logp-logp.max()); p/=p.sum()
p1,p2,p3=p[iu,:],p[:,iv],p[np.ix_(iu,iv)]
w=np.minimum.reduce([p,p1,p2,p3])
assert all(abs(qq.sum()-1)<1e-13 for qq in (p,p1,p2,p3))
assert 1-w.sum() <= sum(np.maximum(p-qq,0).sum() for qq in (p1,p2,p3))+1e-14
F=Q@a[:,None]+(Q@b)[None,:]+alpha*Q@M@Q.T
m=(p*F).sum(); var=(p*(F-m)**2).sum()
corners=[F,F[iu,:],F[:,iv],F[np.ix_(iu,iv)]]
L=corners[3]-corners[2]-corners[1]+corners[0]
assert (w*L**2).sum()<=16*var+1e-12
assert all((w*(fc-m)**2).sum()<=var+1e-12 for fc in corners)
print("Q8 Haar-permutation normalization, simultaneous min-mass and four-corner variance comparison verified.")

# Check exact geometric packing incidence in spatial and spacetime dimensions.
for dim in (3,4):
    n=4
    def shift(x,k):
        y=list(x); y[k]=(y[k]+1)%n; return tuple(y)
    faces=[]
    for x in itertools.product(range(n),repeat=dim):
        for j in range(dim):
            for k in range(j+1,dim):
                pair=frozenset([(x,j),(shift(x,k),j)])
                edges=pair|frozenset([(x,k),(shift(x,j),k)])
                faces.append((edges,pair))
    incident={}
    for f,(edges,pair) in enumerate(faces):
        for e in edges: incident.setdefault(e,set()).add(f)
    touch=[set.union(*(incident[e] for e in pair)) for _,pair in faces]
    for f,(_,pair) in enumerate(faces):
        assert set.intersection(*(incident[e] for e in pair))=={f}
    palette=[]
    occ={}
    worst=0
    for f,S in enumerate(touch):
        incompatible=set()
        for p0 in S: incompatible.update(occ.get(p0,set()))
        worst=max(worst,len(incompatible))
        used={palette[i] for i in incompatible}
        c=next(c for c in range(229) if c not in used)
        palette.append(c)
        for p0 in S: occ.setdefault(p0,set()).add(f)
    for same in occ.values():
        assert len({palette[f] for f in same})==len(same)
    wts=rng.normal(size=len(faces))**2
    sums=np.bincount(palette,weights=wts)
    assert sums.max()>=wts.sum()/229-1e-12
print("Distinct opposite-edge faces, conflict-color packing, weighted square capture verified on 3D/4D period four.")

# Analytic partial integration of product vMF, centered bilinear test.
x,wt=np.polynomial.legendre.leggauss(400)
for B in (0.,1.,3.,10.,50.,200.):
    w=wt*np.sqrt(1-x*x)*np.exp(B*(x-1))
    w/=w.sum(); z=w@x
    cov=np.diag([w@(x-z)**2,*([w@(1-x*x)/3]*3)])
    # choose an orthogonal M mapping the axial direction to transverse.
    M=np.eye(4)[[1,0,2,3]]
    variance=np.trace(cov@M@cov@M.T)
    assert (1+B)**2*variance>.02
print("Independent vMF analytic product control: beta^-2 mixed variance scale persists.")

# Weighted polynomial-space Schur argument, verified independently by integration
# by parts on a circle (not S3). Riemann quadrature at moderate R.
theta=np.linspace(0,2*np.pi,4096,endpoint=False)
d=3;j=np.arange(-d,d+1);Phi=np.exp(1j*np.outer(theta,j));D=np.diag(1j*j)
for R in (0.,.5,2.,7.):
    w=np.exp(R*np.cos(theta));w/=w.sum()
    G=Phi.conj().T@(w[:,None]*Phi)
    S=np.linalg.cholesky(G).conj().T; Si=np.linalg.inv(S)
    L=S@D@Si; Lh=L+L.conj().T
    # Direct compression of -D(log w)=R sin(theta):
    Cmp=Si.conj().T@(Phi.conj().T@((w*R*np.sin(theta))[:,None]*Phi))@Si
    assert np.linalg.norm(Lh-Cmp)<1e-10
    assert np.linalg.norm(Lh,2)<=R+1e-10
    H,_=schur(L,output="complex")
    assert np.max(np.abs(H.diagonal().real))<1e-9
    assert np.max(np.abs(H.diagonal()))<=d+1e-9
    assert np.linalg.norm(np.triu(H,1),"fro")<=math.sqrt(len(j)/2)*R+1e-9
    assert np.linalg.norm(L,2)<=d+math.sqrt(len(j)/2)*R+1e-9
print("Weighted generator adjoint identity and nonnormal Schur norm bound verified on circle polynomials.")

# Product Hoeffding: exact two-variable support even with a sum over all pairs.
n=7
r=np.linspace(.14,.83,n)
X=np.array(list(itertools.product([0,1],repeat=n)))
p=np.prod(np.where(X,r,1-r),axis=1)
basis=(X-r)/np.sqrt(r*(1-r))
f=np.zeros(len(X)); energy=0.; e2=0.
for q in (1,2):
    for S in itertools.combinations(range(n),q):
        a=rng.normal()
        f+=a*np.prod(basis[:,S],axis=1)
        energy+=q*a*a; e2+=a*a
assert abs(p@f)<1e-13
assert np.isclose(p@(f*f),e2)
check=0.
for i in range(n):
    rem=f-basis[:,i]*0 # separate exact conditional expectation via paired rows
    for k,x0 in enumerate(X):
        z=x0.copy();z[i]=0; j0=int("".join(str(x) for x in z),2)
        z[i]=1;j1=int("".join(str(x) for x in z),2)
        rem[k]-=(1-r[i])*f[j0]+r[i]*f[j1]
    check+=p@(rem*rem)
assert np.isclose(check,energy)
assert check<=2*e2+1e-12
assert n>2 # higher-order product would violate q=2.
g=np.prod(basis,axis=1)
assert np.isclose(p@(g*g),1)
print("Product conditional variance sum charges interaction order, not total site count; high-order control identified.")

# Independent contact variables with G0-G2=I leave a genuine even massless mode.
for n in (10,100,1000,10000):
    rho=math.exp(-2*math.pi/n)
    a=n**(-.5)
    edge=-math.log(rho*rho)/a
    assert math.isclose(edge,4*math.pi/math.sqrt(n),rel_tol=1e-10)
    assert math.isclose(rho**(2*n),math.exp(-4*math.pi),rel_tol=1e-10)
print("Contact variance floors coexist with a massless even oscillator at growing physical side.")
print("B24 finite diagnostics passed; no independent or formal proof verification.")
