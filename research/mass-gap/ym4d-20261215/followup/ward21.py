"""Finite identities and controls for MB21; not Wilson proof verification."""
import itertools
import math
import numpy as np

# Full L2 derivative for a multi-affine noisy test and joint conditional budget.
rng=np.random.default_rng(2121)
s=6
Z=np.array(list(itertools.product((0,1),repeat=s)),dtype=float)
B=Z.copy()
# Hidden slice: true strictly positive correlated Gibbs distribution (finite toy).
weights=np.exp(.2*np.sum((2*Z[:,1:] -1)*(2*Z[:,:-1]-1),axis=1))
pi=weights/weights.sum()
p=.25+.5*Z
noise=np.prod(np.where(B[None,:,:]==1,p[:,None,:],1-p[:,None,:]),axis=2)
PX=pi@noise
a=rng.normal(size=len(PX)); a/=np.sqrt(np.dot(PX,a*a))
A=noise@a
assert np.dot(pi,A*A)<=1+1e-12
for j in range(s):
    score=(B[None,:,j]-p[:,None,j])/(p[:,None,j]*(1-p[:,None,j]))
    deriv=(noise*score)@a
    assert np.dot(pi,deriv**2)<=16+1e-12
    p1=p.copy(); p2=p.copy(); delta=1e-5
    p1[:,j]+=delta; p2[:,j]-=delta
    n1=np.prod(np.where(B[None,:,:]==1,p1[:,None,:],1-p1[:,None,:]),axis=2)
    n2=np.prod(np.where(B[None,:,:]==1,p2[:,None,:],1-p2[:,None,:]),axis=2)
    assert np.max(np.abs(((n1-n2)@a)/(2*delta)-deriv))<1e-8

def obs(ids):
    bits=B[:,ids].astype(int)
    n=2**len(ids)
    return np.sum(bits*np.array([2**j for j in range(len(ids))]),axis=1,dtype=int), n

def cond_projection(ids):
    # L2(P_X) with coordinates sqrt(P_X).
    o,n=obs(ids)
    sums=np.bincount(o,weights=PX,minlength=n)
    Q=np.sqrt(PX[:,None]/sums[None,:])*(o[:,None]==np.arange(n))
    assert np.linalg.norm(Q.T@Q-np.eye(n))<1e-11
    return Q@Q.T

# Maximum actual conditional mean variation across the tested prefix family.
var=[]
for i in range(s):
    b=np.sqrt(PX)*(B[:,i]-PX@B[:,i])
    var.append(np.linalg.norm(cond_projection(tuple(range(i)))@b))
eps=max(var)

# Genuine stationary reversible positive transfer: retain whole hidden state
# with probability r, otherwise resample its true law. Used only as a toy.
r=.998
U=np.sqrt(pi)
T=r*np.eye(len(pi))+(1-r)*np.outer(U,U)
tau=2
Ttau=np.linalg.matrix_power(T,tau)
C=noise*np.sqrt(pi[:,None]/PX[None,:])
assert np.linalg.norm(C,2)<=1+1e-12
F_all=[]
hs_costs=[]
h=2
for start in range(0,s,h):
    ids=tuple(range(start,start+h))
    past=tuple(range(start))
    o,n=obs(ids)
    op,npast=obs(past)
    marg=np.bincount(o,weights=PX,minlength=n)
    pastprob=np.bincount(op,weights=PX,minlength=npast)
    joint=np.zeros((npast,n))
    np.add.at(joint,(op,o),PX)
    cond=joint/pastprob[:,None]
    chisq=np.sum(pastprob[:,None]*(cond-marg)**2/marg)
    tv2=np.sum(pastprob*(.5*np.sum(abs(cond-marg),axis=1))**2)
    assert tv2 <= (2*h*eps)**2 + 1e-13
    assert chisq <=16*4**h*h*h*eps**2+1e-13
    G=np.sqrt(PX[:,None]/marg[None,:])*(o[:,None]==np.arange(n))
    _,_,V=np.linalg.svd(np.sqrt(marg)[None,:],full_matrices=True)
    IG=G@V[1:].T
    E=cond_projection(past)
    assert abs(np.linalg.norm(E@IG,'fro')**2-chisq)<1e-12
    JG=IG-E@IG
    FG=C@JG
    F_all.append(FG)
    # Exact full-group prediction and collision information on true marginals.
    CG=C@G
    K=CG.T@Ttau@CG
    assert np.linalg.eigvalsh(K).min()>-1e-12
    assert np.trace(K)+1e-12>=np.linalg.norm(K,'fro')**2
    KG0=IG.T@C.T@Ttau@C@IG
    a=np.trace(KG0)
    b=np.trace(FG.T@Ttau@FG)
    assert b+1e-12>=max(0.,np.sqrt(max(0.,a))-np.sqrt(chisq))**2
    hs_costs.append((a,b,chisq,F_G_rank:=FG.shape[1]))

F=np.concatenate(F_all,axis=1)
assert np.linalg.norm(F,2)<=1+1e-12
assert np.linalg.norm(U@F)<1e-12
# A nontrivial exact Bessel spectral budget using all group subspaces.
for threshold in (.0001,.002,.01,.1,.3):
    eig,vec=np.linalg.eigh(Ttau)
    P=vec[:,eig>=threshold]
    rank=P.shape[1]
    bessel=np.linalg.norm(P.T@F,'fro')**2
    assert bessel<=rank+1e-10
    lower=sum(np.trace(G.T@Ttau@G)-threshold*G.shape[1] for G in F_all)
    assert bessel+1e-10>=lower

# Asymptotic exponent accounting. The small entropy coefficient can be
# arbitrary positive; derivative order may be a very large fixed integer.
for alpha in (.01,.15,.32,.3332):
    for c in (.001,.05,.5):
        zeta=1/alpha-3
        p0=min(zeta/2,.5)
        d=c*p0/(24*math.log(2))
        J=math.ceil(max(3,p0/d-4,p0+2))+1
        assert d*(J+4)>=p0 and J-2>=p0 and d<1
        sigma=c*p0/(2*math.log(2))-3*d
        assert sigma>0
        assert abs(sigma-3*c*p0/(8*math.log(2)))<1e-14
# Gaussian oscillator occupation states (explicit massless rank control).
for n,h in ((20,2),(100,4),(1000,7)):
    assert math.comb(n,h)>=(n//h)*math.exp(.001*h)/8
print("MB21 exact conditional bit derivative, chi-square past projection, common-transfer Bessel rank, exponents and massless occupation control: pass.")
