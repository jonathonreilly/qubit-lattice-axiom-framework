"""CB26 finite diagnostics only; not independent/analytic verification."""
import itertools
import math
import numpy as np

# Actual periodic cubic link/face incidence; squared conflict coloring.
n = 4
xs = list(itertools.product(range(n), repeat=3))
edges = [(x, i) for x in xs for i in range(3)]
idx = {e:i for i,e in enumerate(edges)}
def shift(x, i):
    y=list(x);y[i]=(y[i]+1)%n
    return tuple(y)
faces=[]
for x in xs:
    for i,j in itertools.combinations(range(3),2):
        faces.append({idx[(x,i)],idx[(shift(x,i),j)],
                      idx[(shift(x,j),i)],idx[(x,j)]})
adj=[set() for _ in edges]
paircount={}
for p in faces:
    for u,v in itertools.combinations(sorted(p),2):
        paircount[u,v]=paircount.get((u,v),0)+1
        adj[u].add(v);adj[v].add(u)
assert max(paircount.values())==1
assert max(map(len,adj))<=12
adj2=[(a|set().union(*(adj[j] for j in a)))-{i}
      for i,a in enumerate(adj)]
colors=[]
for i,a in enumerate(adj2):
    taken={colors[j] for j in a if j<i}
    c=0
    while c in taken: c+=1
    colors.append(c)
assert len(set(colors))<=145
largest=0
for c,d in itertools.combinations(set(colors),2):
    s={i for i,x in enumerate(colors) if x in (c,d)}
    for i in s:
        others=adj[i]&s
        assert len(others)<=1
        B=others|{i}
        largest=max(largest,len(B))
        assert sum(i in p and not ((p& B)-{i}) for p in faces)>=3
print(f'conflict graph {len(edges)} links; {len(set(colors))} square colors; largest two-color component {largest}')

# Quaternion component geometry with an internal face product.
rng=np.random.default_rng(260)
def qprod(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],
                 a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def randq():
    a=rng.normal(size=4);return a/np.linalg.norm(a)
def near(q, d):
    w=randq();w-=w@q*q;w/=np.linalg.norm(w)
    return np.cos(d)*q+np.sin(d)*w
for _ in range(100):
    # Actual exterior staples around two links, 3 each, all close to planted x.
    x=[randq(),randq()];staples=np.array([[near(q,.01) for _ in range(3)]for q in x])
    A=staples.sum(axis=1);u=A/np.linalg.norm(A,axis=1)[:,None]
    # Internal plaquette orientation encoded by the exterior product, arbitrary.
    y=randq();p=qprod(qprod(x[0],x[1]),y);anchor=qprod(qprod(u[0],u[1]),y)
    assert np.linalg.norm(anchor-p)<=np.linalg.norm(u[0]-x[0])+np.linalg.norm(u[1]-x[1])+1e-14
    ext=(1-(staples*np.array(x)[:,None,:]).sum(axis=-1)).sum(axis=1)
    assert np.all(3-np.linalg.norm(A,axis=1)<=ext+1e-14)
    assert np.all(np.linalg.norm(A,axis=1)*(1-(np.array(x)*u).sum(axis=-1))<=ext+1e-14)
print('actual quaternion staple sums, external deficiency and internal product telescoping pass')

# A discrete S³ quadrature control of a size-two interacting block temporal
# path with probability reference, actual conditional normalizers, and arbitrary
# hostile endpoints.  No continuum claim from discrete quadrature.
W=np.array([[1,0,0,0],[-1,0,0,0],[0,1,0,0],[0,-1,0,0]],float)
V=np.array(list(itertools.product(range(4),repeat=2)))
B=len(V)
u=np.array([1.,0,0,0])
X=W[V]
bad=(np.linalg.norm(X-u,axis=-1).max(axis=1)>.5).astype(float)
E=3*(1-X[:,:,0]).sum(axis=1)+(1-(X[:,0,:]*X[:,1,:]).sum(axis=1))
D=(1-X[:,None,:,:]*0) if False else ((1-(X[:,None,:,:]*X[None,:,:,:]).sum(axis=-1)).sum(axis=-1))
beta=7.
K=np.exp(-beta*D)/B
g=np.exp(-beta*E)
M=96
# Forward/right messages for all endpoint pairs, using normalized matrices.
forward=[np.eye(B)]
for i in range(M):
    f=forward[-1]@K*g[None,:];f/=f.sum(axis=1,keepdims=True)
    forward.append(f)
# reverse at time j as function of v_j with fixed endpoint b.
reverse=[K.copy()]
for i in range(M-1):
    q=K@(g[:,None]*reverse[-1]);q/=q.sum(axis=0,keepdims=True)
    reverse.append(q)
Badfrac=np.zeros((B,B))
for t in range(1,M+1):
    law=forward[t][:,:,None]*reverse[M-t][None,:,:]
    law/=law.sum(axis=1,keepdims=True)
    Badfrac+=(law*bad[None,:,None]).sum(axis=1)/M
assert Badfrac.max() < 1/32
# Unrestricted terminal weight law: mixtures of endpoint laws, each bounded.
for _ in range(6):
    gg=np.exp(rng.normal(size=B)*12)
    raw=forward[M]@K*gg[None,:]
    rows=raw/raw.sum(axis=1,keepdims=True)
    tv=.5*np.abs(rows[:,None,:]-rows[None,:,:]).sum(axis=2).max()
    assert tv<1e-8
print(f'discrete interacting block worst mean bad fraction {Badfrac.max():.9g}; arbitrary terminal-weight TV contraction passes')

# Mixed and spatial mark products with guard crossings in a true PSD stationary kernel.
Z=np.exp(.8*np.array(list(itertools.product((-1.,1.),repeat=2)))@
         np.array(list(itertools.product((-1.,1.),repeat=2))).T)
P=Z/Z.sum(axis=1,keepdims=True)
val,vec=np.linalg.eigh(P);half=(vec*np.sqrt(np.maximum(val,0)))@vec.T
S=np.diag([1.,0,0,0]);C=P.copy();C[:]=0;C[0,1]=P[0,1];C[1,0]=P[1,0]
p=max(np.linalg.norm(half@S@half,2),np.linalg.norm(C,2))
assert np.linalg.norm(P@S@P@P@C@P@P@S@P,2)<=p**3+1e-14
print('guard-separated spatial and crossing marked norm multiplication passes')

# A fully supported redundant-label law makes every proper-subset
# conditional erasure cheap while true physical gap vanishes.
for a in (.1,.01,.001):
    p=a*a/100
    states=np.array(list(itertools.product((-1,1),repeat=5)))
    k=(states==1).sum(axis=1)
    pi=.5*((1-p)**k*p**(5-k)+(1-p)**(5-k)*p**k)
    f=np.sign(states.sum(axis=1))
    assert abs(pi@f)<1e-12 and abs(pi.sum()-1)<1e-12
    maxerr=0.
    for mask in range(1,2**5-1):
        retained=[i for i in range(5) if mask>>i&1]
        cells={}
        for j,x in enumerate(states):
            key=tuple(x[retained]);cells.setdefault(key,[]).append(j)
        pred=np.zeros(len(states))
        for cell in cells.values():pred[cell]=(pi[cell]@f[cell])/pi[cell].sum()
        maxerr=max(maxerr,pi@(f-pred)**2)
    assert maxerr<=24*p+1e-12
    print(f'redundant-label a={a:g}, max proper-set projection error²={maxerr:.6g}, physical gap={-math.log1p(-a*a)/a:.6g}')

# Exponent and fixed constants: any theta>0, all positive d>theta.
for m in (1,2,4,9):
    for d in (.01,.1,1.):
        theta=d/2;r2=min(.25,theta/(128*m));M=math.ceil(8192*m/r2)
        tau=min(.25,r2/(4096*3000*m),r2/4608,theta/(1600*m))
        assert 4*m+3000*m*tau*M<=r2*M/1024+1e-12
        assert 200*m*tau+4*m*r2<=theta/4
        assert theta<d
print('CB26 fixed good-run cap/energy constants and arbitrary positive activation arithmetic pass')
