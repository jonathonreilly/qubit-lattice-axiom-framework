"""Finite same-lineage arithmetic diagnostics for RQ26; not proof or MC of the Wilson law."""
import itertools
import numpy as np
from math import sin,cos,pi
from scipy.integrate import quad
rng=np.random.default_rng(20261216)

def qmul(a,b):
    a,b=np.broadcast_arrays(a,b)
    return np.concatenate([(a[...,0]*b[...,0]-(a[...,1:]*b[...,1:]).sum(-1))[...,None],
        a[...,0,None]*b[...,1:] + b[...,0,None]*a[...,1:]+np.cross(a[...,1:],b[...,1:])],axis=-1)
def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)
def weights(v,L,anchors):
    ans=[]
    for a in anchors:
        t=np.abs((np.array(v)-a)/L)
        ans.append(np.prod(np.where(t<=1,np.cos(pi*t/2)**2,0.0)))
    return np.array(ans)
def z(w,Q,omega):
    J=np.sum(w[:,None]*Q,axis=0)
    d=np.sqrt(max(0,2-2*np.dot(J,J)))
    K=np.sum(w[:,None]*qmul(omega,Q),axis=0)
    return J+d*K

# S^3 inverse-square mean; equality case explicitly simplified near theta=pi.
for a,b in [(1,0),(1,.4),(1,1),(1,1.1),(.03,.02),(.03,.04)]:
    f=lambda t: (2/pi)*sin(t)**2/((a-b)**2+4*a*b*cos(t/2)**2)
    val=quad(f,0,pi,epsabs=1e-9)[0]
    want=max(a,b)**-2
    assert abs(val/want-1)<1e-9,(a,b,val,want)
print("S^3 inverse-square quadrature incl touching sphere: PASS")

# Local transport numerator deterministic bound; mixed near-aligned and arbitrary candidates.
max_ratio=0; max_sqrt_slope=0
for L in [2,3,16,64,128]:
    for _ in range(200):
        v=rng.integers(0,L+1,size=3); w=v.copy(); w[0]+=1
        A=np.array(list(itertools.product([-L,0,L,2*L],repeat=3)))
        wv,ww=weights(v,L,A),weights(w,L,A)
        active=(wv>1e-30)|(ww>1e-30); A=A[active];wv=wv[active]; ww=ww[active]
        assert len(A)<=12
        assert abs(wv.sum()-1)<1e-12 and abs(ww.sum()-1)<1e-12
        max_sqrt_slope=max(max_sqrt_slope,L*np.max(np.abs(np.sqrt(wv)-np.sqrt(ww))))
        u=unit(rng.normal(size=4)); basis=unit(rng.normal(size=4))
        Q=unit(basis+rng.normal(size=(len(A),4))*10**rng.uniform(-4,1))
        QvU=qmul(Q,u); Qw=unit(QvU+rng.normal(size=Q.shape)*10**rng.uniform(-6,0))
        omega=unit(rng.normal(size=Q.shape))
        D=max(np.max(np.linalg.norm(x[:,None]-x[None,:],axis=-1)) for x in (Q,Qw))
        delta=np.linalg.norm(QvU-Qw,axis=-1).sum()
        num=np.linalg.norm(qmul(z(wv,Q,omega),u)-z(ww,Qw,omega))
        ratio=num/(D/L+delta)
        max_ratio=max(max_ratio,ratio)
        assert ratio<100
print(f"local soft gauge numerator: PASS; observed max ratio {max_ratio:.5g}, sqrt-weight slope {max_sqrt_slope:.5g}")

# Nondivisible torus range/step geometry for hierarchical rectangle swaps.
num=0
for L,k in itertools.product(range(2,8),range(1,5)):
    l=L**k
    for n in [8*l,8*l+1,9*l-1,10*l+3]:
        M=l*(n//l)
        assert M>=8*l and 1<=n/M<2
        for j in range(k):
            t=(2*L+1)*L**j
            assert (t*n+M-1)//M<n/2
            num+=1
print(f"nondivisible rectangle side geometry: PASS ({num} cases)")

# Exact periodic free covariance formula vs matrix inversion.
for s in [2,3,8,16]:
    ntime=2*s
    for q in [.01,.4,1,6,12]:
        E=np.arccosh(1+q/2)
        Q=(2+q)*np.eye(ntime)-np.roll(np.eye(ntime),1,axis=1)-np.roll(np.eye(ntime),-1,axis=1)
        cov=np.linalg.inv(Q)
        g1=(np.exp(-E)+np.exp(-(2*s-1)*E))/(2*np.sinh(E)*(-np.expm1(-2*s*E)))
        assert np.isclose(cov[0,1],g1)
        assert np.isclose(cov[0,s]/cov[0,0],1/np.cosh(s*E))
print("periodic Gaussian covariance and antipodal normalizer: PASS")

# True Gaussian zero-mode-removed endpoint cost, versus deterministic smooth SO(3) seam cost.
# One real orthogonal mode per lattice momentum index, including equal conjugate eigenvalues.
last=[]
for n in [8,16,32,64]:
    s=n
    a=4*np.sin(pi*np.arange(n)/n)**2
    q=(a[:,None,None]+a[None,:,None]+a[None,None,:]).ravel()[1:]
    E=np.arccosh(1+q/2)
    g1=(np.exp(-E)+np.exp(-(2*s-1)*E))/(2*np.sinh(E)*(-np.expm1(-2*s*E)))
    v=np.exp(-2*s*E)
    endpoint=np.sum(4*v/(1-v)**2)
    lower=6*g1.sum()/s # ||C-I||_F^2=6
    cost=0.5*g1.sum()*2*s*8*sin(pi/(3*s))**2
    assert cost>=lower and endpoint<.01
    last.append((n,endpoint,cost,lower))
for n,e,d,b in last: print(f"n={n:2} Gaussian true Iplus+Iminus={e:.6g}; smoothed full KL={d:.6g}; lower={b:.6g}")
print("all finite diagnostics PASS")
