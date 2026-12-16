"""Finite controls for NC23. No Wilson simulation or general proof verification."""
import numpy as np
from scipy.integrate import quad
from scipy.special import ive
from scipy.fft import dct
from itertools import product

# Haar-S^3 axial integration, including uniform zero resultant.
for t in (0., .7, 9., 120.):
    def raw(k):
        return quad(lambda x: x**k*np.sqrt(max(0., 1-x*x))*np.exp(t*(x-1)),
                    -1.,1.,epsabs=1e-13)[0]
    z=raw(0); m=raw(1)/z; m2=raw(2)/z
    vpar=m2-m*m; vper=(1-m2)/3
    if t:
        assert abs(m-ive(2,t)/ive(1,t))<1e-9
        assert abs(vper-m/t)<1e-10
    else:
        assert abs(vpar-.25)<1e-12 and abs(vper-.25)<1e-12
    # Check a six-star formula by constructing direct raw moments in an
    # exterior with selected staples and exact resultant direction.
    a=np.array([[1,0,0,0],[0,1,0,0],[0,0,1,0],[1,0,0,0],
                [0,0,0,1],[0,0,0,-1]],float)
    s=a.sum(axis=0); v=s/np.linalg.norm(s); b=a@v
    direct=a @ (vpar*np.outer(v,v)+vper*(np.eye(4)-np.outer(v,v))) @ a.T
    form=vpar*np.outer(b,b)+vper*(a@a.T-np.outer(b,b))
    assert np.max(np.abs(direct-form))<1e-12
    assert np.sum(np.linalg.eigvalsh(form)>1e-10)<=4
print('NC23 exact-form Haar axial/transverse conditional covariance, zero-resultant limit and rank: pass')

# Positive and negative incident faces about link 0 at origin. Store oriented
# edge incidence on a small periodic lattice, and inspect all opposing edges.
n=6
zero=(0,0,0,0)
def step(x,axis,sign):
    y=list(x); y[axis]=(y[axis]+sign)%n; y=tuple(y)
    edge=(x,axis) if sign==1 else (y,axis)
    return y,edge,sign
rows=[]
for j in (1,2,3):
    for sg in (-1,1):
        x=zero; row={}
        for axis,sign in ((0,1),(j,sg),(0,-1),(j,-sg)):
            x,e,b=step(x,axis,sign);row[e]=row.get(e,0)+b
        assert x==zero
        rows.append(row)
keys=sorted(set().union(*(set(row) for row in rows)))
Y=np.array([[r.get(k,0) for k in keys] for r in rows],float)
assert np.min(np.linalg.eigvalsh(Y@Y.T))>=1-1e-12
for j,row in enumerate(rows):
    assert any(k[1]==0 and k!=(zero,0) and sum(k in a for a in rows)==1 for k in row)
print('NC23 six-face orientation incidence and independently identifiable opposing edges: pass')

# Massless Gaussian exact-form control: apply inverse lattice Laplace to the
# six boundary circulations, excluding the zero mode (every cycle has no mean).
y=np.zeros((6,n,n,n,n,4))
for j,row in enumerate(rows):
    for (x,axis),w in row.items():y[(j,)+x+(axis,)]=w
hy=np.fft.fftn(y,axes=(1,2,3,4))
k=4*np.sin(np.pi*np.arange(n)/n)**2
lap=sum(k.reshape(tuple(n if i==j else 1 for i in range(4))) for j in range(4))
weight=np.zeros_like(lap);weight[lap>0]=1/lap[lap>0]
gram=np.einsum('iabcdz,jabcdz,abcd->ij',hy.conj(),hy,weight).real/n**4
assert np.min(np.linalg.eigvalsh(gram))>=1/16-1e-12
p0=np.eye(6)-np.ones((6,6))/6
floor=np.ones((6,6))/24+(3/6)*p0@gram@p0
assert np.min(np.linalg.eigvalsh(floor))>=min(1/4,1/32)-1e-12
assert 2*np.arcsinh(np.sin(np.pi/(2*n)))<1 # low mode persists as n grows.
print('NC23 mean-zero massless Gaussian star covariance has a full ordinary lower edge: pass')

# Coloring conflict graph, verifying both geometric degree cap and total
# weighted coverage. This test is combinatorial, not a dynamical simulation.
nc=4; verts=list(product(range(nc),repeat=4)); links=[(x,i) for x in verts for i in range(4)]
adj={e:set() for e in links}; faces=[]
def nxt(x,i):
    y=list(x);y[i]=(y[i]+1)%nc;return tuple(y)
for x in verts:
    for i in range(4):
        for j in range(i+1,4):
            es=((x,i),(nxt(x,i),j),(nxt(x,j),i),(x,j));faces.append(es)
            assert len(set(es))==4
            for e in es:adj[e].update(set(es)-{e})
assert max(map(len,adj.values()))<=18
colors={}
for e in links:colors[e]=next(c for c in range(19) if c not in {colors[f] for f in adj[e] if f in colors})
weights=np.arange(1,len(faces)+1,dtype=np.int64)%23-11
sums=np.zeros(19,dtype=np.int64)
for es,w in zip(faces,weights):
    assert len({colors[e] for e in es})==4
    for e in es:sums[colors[e]]+=int(w*w)
assert sums.sum()==4*np.dot(weights,weights)
assert 19*sums.max()>=4*np.dot(weights,weights)
print('NC23 link conflict coloring and exact volume-free weighted coverage: pass')

# Numerical Chebyshev approximation on a grid independent of interpolation
# nodes, including zero and both signs at the endpoint. Analytic uniform
# error is proved separately; these checks do not certify arbitrary beta.
def F(beta,r):
    t=beta*np.abs(r);out=np.full_like(t,beta/4,dtype=float)
    nz=t>0
    out[nz]=ive(2,t[nz])/ive(1,t[nz])/np.abs(r[nz])
    return out
for beta in (2.,6.,12.):
    m=int(80*beta)+1; theta=np.pi*(np.arange(m)+.5)/m
    c=dct(F(beta,6*np.cos(theta)),type=2)/m;c[0]/=2
    assert np.max(np.abs(c[1::2]))<=1e-11
    c[1::2]=0
    x=np.linspace(-1.,1.,2013)
    approx=np.polynomial.chebyshev.chebval(x,c)
    assert np.max(np.abs(approx-F(beta,6*x)))*6*beta<1e-8
print('NC23 even Chebyshev nonlinear collar approximation, including adversarial zero staple: pass')
