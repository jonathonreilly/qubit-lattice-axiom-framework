"""Finite checks for TM23; no verification of the continuum or marked bounds."""
from collections import defaultdict
from itertools import combinations, product
from fractions import Fraction as Q
import math
import numpy as np

# Opposite-link selector; exact incidence and deterministic weighted packing.
for shape in [(4,4,4,4),(4,5,4,6)]:
    sites=list(product(*map(range,shape)))
    def sh(x,i):
        y=list(x); y[i]=(y[i]+1)%shape[i]; return tuple(y)
    faces=[]; pairs=[]; masks=[]
    for x in sites:
        for i,j in combinations(range(4),2):
            faces.append(((x,i),(sh(x,i),j),(sh(x,j),i),(x,j)))
            pairs.append(((x,i),(sh(x,j),i)))
            masks.append(Q((-1)**(x[0]+x[1]),10) if (i,j)==(0,1) else Q(0))
    adj=defaultdict(set); on=defaultdict(set); choose=defaultdict(set)
    net=defaultdict(Q)
    for j,(f,b,alpha) in enumerate(zip(faces,pairs,masks)):
        assert len(set(f))==4
        for e in f:
            adj[e].update(f);on[e].add(j);net[e]+=alpha
        for e in b:choose[e].add(j)
    if all(n%2==0 for n in shape):
        assert not any(net.values()) and any(masks)
    g=[]
    for j,b in enumerate(pairs):
        assert on[b[0]]&on[b[1]]=={j}
        nbor=set().union(*(choose[e] for u in b for e in adj[u]))-{j}
        assert len(nbor)<=228
        g.append(nbor)
    c={}
    for j in range(len(faces)):
        c[j]=min(set(range(229))-{c[k] for k in g[j] if k in c})
    for j in range(len(faces)):
        assert all(c[j]!=c[k] for k in g[j])
    wt=[sum(masks[j]**2 for j in c if c[j]==i) for i in range(229)]
    assert max(wt)*229>=sum(a*a for a in masks)>0
print("TM23 opposite-link block packing and exact signed star cancellation: pass")

rng=np.random.default_rng(231)
def unit():
    a=rng.normal(size=4); return a/np.linalg.norm(a)
def quat(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def inv(a):return a*np.array([1,-1,-1,-1])
def face(u,w,v,z):return quat(quat(quat(u,w),inv(v)),z)[0]
for _ in range(12):
    w,z=unit(),unit()
    M=np.array([[face(u,w,v,z) for v in np.eye(4)] for u in np.eye(4)])
    assert np.max(np.abs(M@M.T-np.eye(4)))<1e-13
    u,v=unit(),unit()
    assert abs(face(u,w,v,z)-u@M@v)<1e-13
    us,vs=unit(),unit(); c=1.1; R,S=2.4,6.6
    A=R*us-c*M@vs; B=S*vs-c*M.T@us
    F=lambda uu,vv:A@uu+B@vv+c*uu@M@vv
    du,dv=u-us,v-vs
    exact=R*(du@du)/2+S*(dv@dv)/2-c*du@M@dv
    assert abs((F(us,vs)-F(u,v))-exact)<1e-12
    assert .65*(du@du+dv@dv)-1e-12<=exact<=4*(du@du+dv@dv)+1e-12
print("TM23 exact orthogonal quaternion bilinear and conditional loss identity: pass")

# Finite product tangent grids mimic the ball covariance calculation,
# with arbitrary signed large unary terms; exact centered mixed component.
def tangent(center):
    u,_,_=np.linalg.svd(center.reshape(4,1),full_matrices=True)
    return u[:,1:].T
for r in [.1,.01,.001]:
    for _ in range(12):
        us,vs=unit(),unit()
        Pu=np.eye(4)-np.outer(us,us);Pv=np.eye(4)-np.outer(vs,vs)
        M=np.linalg.qr(rng.normal(size=(4,4)))[0]
        assert np.trace(Pu@M@Pv@M.T)>=2-1e-13
        U=np.concatenate((math.cos(r)*us+math.sin(r)*tangent(us),
                          math.cos(r)*us-math.sin(r)*tangent(us)))
        V=np.concatenate((math.cos(r)*vs+math.sin(r)*tangent(vs),
                          math.cos(r)*vs-math.sin(r)*tangent(vs)))
        x,y=rng.normal(size=(2,4)); alpha=-.1
        O=U@x[:,None]+(V@y)[None,:]+alpha*U@M@V.T
        C=O-O.mean(0)[None,:]-O.mean(1)[:,None]+O.mean()
        exact=alpha*(U-U.mean(0))@M@(V-V.mean(0)).T
        assert np.max(np.abs(C-exact))<1e-13
        mixed=(exact*exact).mean()
        assert mixed>=alpha**2*2*math.sin(r)**4/9-1e-20
        assert ((O-O.mean())**2).mean()>=mixed
print("TM23 mixed fluctuation unaffected by unary cancellations and tangent overlap: pass")

# Finite reversible exponential family: the affinity Taylor coefficient
# equals one quarter of the variance, even for oppositely signed marks.
q=np.array([.1,.2,.3,.4]); h=np.array([2.,-1.,.5,-3.])
var=(q*h*h).sum()-((q*h).sum())**2
def g(t):return math.log((q*np.exp(-t*h)).sum())
for d in [.01,.001]:
    loss=g(d)+g(0)-2*g(d/2)
    assert abs(loss/d**2-var/4)<.01
print("TM23 signed directional affinity Hessian coefficient: pass")
