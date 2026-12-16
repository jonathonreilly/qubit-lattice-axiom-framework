"""Finite BR27 diagnostics, no continuum or independent proof verification."""
import itertools
from collections import defaultdict, deque
import math
import numpy as np

# Exact auxiliary law on a small finite pair-spin analogue: two faces overlap;
# count every reference configuration and mark. Energies analytic, not fitted.
faces=((0,1,2),(1,2,3))
beta=.63
def flip(u, edges):
    u=list(u)
    for i in edges:
        a,b=u[i]
        u[i]=(b,a)
    return tuple(u)
def weight(u,f):
    return math.exp(-beta*sum(1-math.prod(u[i][r] for i in f) for r in (0,1)))
def minimum(u,f):
    return min(weight(flip(u,[i for i,b in zip(f,z) if b]),f)
               for z in itertools.product((0,1),repeat=len(f)))
def aug(u,marks):
    return math.prod((weight(u,f)-minimum(u,f)) if b else minimum(u,f)
                     for f,b in zip(faces,marks))
def component(marks, source):
    visited={source}
    while True:
        new=visited.union(*(set(f) for f,b in zip(faces,marks) if b and visited.intersection(f)))
        if new==visited:
            return new
        visited=new
def key(u):
    return (u[0],u[3])
states=list(itertools.product(list(itertools.product((-1,1),repeat=2)),repeat=4))
markvec=list(itertools.product((0,1),repeat=2))
pend=defaultdict(float); norm=0.; bad=0.; err=0.; violated=0.
for u in states:
    weights=[aug(u,b) for b in markvec]
    target=math.prod(weight(u,f) for f in faces)
    assert abs(sum(weights)-target)<1e-14
    for marks,w in zip(markvec,weights):
        C=component(marks,3)
        connected=0 in C
        v=u if connected else flip(u,C)
        err=max(err,abs(aug(v,marks)-w))
        assert (u==v if connected else key(v)==(u[0],u[3][::-1]))
        violated=max(violated,abs(aug(flip(u,[3]),marks)-w))
        pend[key(u)]+=w
        norm+=w
        bad+=w*connected
bad/=norm
assert err<1e-14 and violated>1e-3
pend={k:v/norm for k,v in pend.items()}
qend={(x,y[::-1]):v for (x,y),v in pend.items()}
tv=.5*sum(abs(v-qend[k]) for k,v in pend.items())
aff=sum(math.sqrt(v*qend[k]) for k,v in pend.items())
assert tv<=bad+1e-13 and aff>=1-bad-1e-13
print('Auxiliary normalization and flip: PASS; partial-flip wrong control: PASS')
print('Finite analogue TV %.8f <= spanning %.8f; affinity %.8f'%(tv,bad,aff))

# Independent combinatorial duality exhaustion on 3x4 rectangles.
def crossing(open_cells, width, height, active=True, star=False, vertical=True):
    available=open_cells if active else {(x,y) for x in range(width) for y in range(height)}-open_cells
    starts=[z for z in available if z[1 if vertical else 0]==0]
    Q=deque(starts); seen=set(starts)
    dirs=((1,0),(-1,0),(0,1),(0,-1))
    if star: dirs+=((1,1),(1,-1),(-1,1),(-1,-1))
    while Q:
        x,y=Q.popleft()
        if (y==height-1 if vertical else x==width-1):
            return True
        for dx,dy in dirs:
            z=(x+dx,y+dy)
            if z in available and z not in seen:
                seen.add(z); Q.append(z)
    return False
width,height=3,4
cells=list(itertools.product(range(width),range(height)))
for b in itertools.product((0,1),repeat=len(cells)):
    opens={c for c,v in zip(cells,b) if v}
    assert crossing(opens,width,height) != crossing(opens,width,height,False,True,False)
# Deliberate staggered cuts in two-column edge graph.
# Column 0 missing crossing from row 1 to 2; column 1 missing 2 to 3;
# switch columns at row 2, with path (0,0)->(0,1)->(1,1)->(1,2)->(0,2)->(0,3).
edges=set()
def edge(a,b): return frozenset((a,b))
for i in range(2):
    for t in range(3):
        if (i,t) not in ((0,1),(1,2)):
            edges.add(edge((i,t),(i,t+1)))
edges.add(edge((0,1),(1,1))); edges.add(edge((0,2),(1,2)))
path=((0,0),(0,1),(1,1),(1,2),(0,2),(0,3))
assert all(edge(a,b) in edges for a,b in zip(path,path[1:]))
print('Planar duality 4096 masks and staggered induced-block cut control: PASS')

# Quaternion operations. Unit test of exact primitive tree transport on
# a 3^3 x 3 open box with two distinct independent field arrays.
rng=np.random.default_rng(2716)
one=np.array([1.,0,0,0])
def qnorm(q): return q/np.linalg.norm(q)
def qrand(): return qnorm(rng.normal(size=4))
def qmul(a,b):
    return np.r_[a[0]*b[0]-np.dot(a[1:],b[1:]), a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def inv(a): return a*np.array([1,-1,-1,-1])
def prod(xs):
    a=one
    for x in xs:a=qmul(a,x)
    return a
def h(q): return .5*np.dot(one-q,one-q)
def step(v,d):
    vv=list(v); vv[d]+=1; return tuple(vv)
R=3
vertices=list(itertools.product(range(R),range(R),range(R),range(3)))
E=[(v,d) for v in vertices for d in range(4) if v[d]<R-1]
face_keys=[(v,d,e) for v in vertices for d in range(4) for e in range(d+1,4) if v[d]<R-1 and v[e]<R-1]
def plaquette(U,v,d,e):
    return prod((U[v,d],U[step(v,d),e],inv(U[step(v,e),d]),inv(U[v,e])))
def gauge_fix(U):
    # Root temporal line first, then axial paths within each time slice.
    g={}
    for v in vertices:
        cur=(0,0,0,0); path=[]
        for d in (3,0,1,2):
            for _ in range(v[d]):
                path.append(U[cur,d]); cur=step(cur,d)
        g[v]=prod(path)
    return {(v,d):prod((g[v],U[v,d],inv(g[step(v,d)]))) for v,d in E}
Ulist=[]
for replica in (0,1):
    # Generic nontrivial field, test gauge cancellation and chord bounds.
    U={k:qrand() for k in E}
    V=gauge_fix(U); Ulist.append(V)
    for v,d,e in face_keys:
        assert abs(h(plaquette(U,v,d,e))-h(plaquette(V,v,d,e)))<1e-12
    # Test the local root-path filling bound by constructing the exact
    # native rectangles of spatial unit-step commutations and time strip.
    for v,d in E:
        f=[]
        if d<3:
            # moving final d step left past later coordinates: first undo
            # z suffix (then y, if needed), so sweep along these segments.
            cur=list(v)
            for e in range(2,d,-1):
                for _ in range(v[e]):
                    cur[e]-=1
                    f.append((tuple(cur),d,e))
        else:
            cur=(0,0,0,v[3])
            for e in (0,1,2):
                for _ in range(v[e]):
                    f.append((cur,e,3));cur=step(cur,e)
        assert len(f)<=3*R
        bound=len(f)*sum(h(plaquette(U,*p)) for p in f)
        assert h(V[v,d])<=bound+1e-12
# Mixed-face total bound for every flip pattern.
for v,d,e in face_keys:
    links=((v,d),(step(v,d),e),(step(v,e),d),(v,e))
    bound=4*sum(h(U[k]) for U in Ulist for k in links)
    for bits in itertools.product((0,1),repeat=4):
        total=0.
        for r in (0,1):
            factors=[Ulist[(r+b)%2][k] for k,b in zip(links,bits)]
            total+=h(prod((factors[0],factors[1],inv(factors[2]),inv(factors[3]))))
        assert total<=bound+1e-12
print('Quaternion forest gauge, native fill and mixed-face bounds: PASS')

# Weighted subset log-mgf interpolation for a correlated positive law.
mass=np.array([.23,.07,.31,.39]); vals=np.array([[0,0],[1,0],[0,2],[1,2.]])
def mgf(w): return np.dot(mass,np.exp(vals@w))
K=max(mgf(z)**(1/sum(z)) for z in ((1,0),(0,1),(1,1)))
for a,b in itertools.product(np.linspace(0,1,11),repeat=2):
    assert math.log(mgf((a,b)))<=(a+b)*math.log(K)+1e-12
# Haar density bound integral check (quadrature only, no reliance in proof).
from scipy.integrate import quad
def haar(t): return quad(lambda th: 2/math.pi*math.sin(th)**2*math.exp(-t*(1-math.cos(th))),0,math.pi,epsabs=1e-13)[0]
# Exact bound from extending theta integral with gaussian:
C=2/math.pi*math.sqrt(math.pi)/(4*(2/math.pi**2)**1.5)
for t in (1,10,100,1000):
    assert haar(t)<=C*t**(-1.5)+1e-12
print('Weighted simultaneous moments and Haar upper envelope: PASS')

# Massless retained oscillator and rare endpoint control.
T=1.
for omega in (.1,.01,.001):
    rho=math.exp(-T*omega)
    p2=(1-rho)/(1+rho)
    assert 0<p2<omega
for a in (.1,.05,.025):
    # rare pi~exp(-1/a^2), lambda=e^-a^2, s~1/(2a);
    # use log for rare off-diagonal, exact limiting marginals up to tiny rho.
    log_rho=-1/a**2
    lam=math.exp(-a*a*math.ceil(T/(2*a)))
    log_B=math.log1p(lam*lam)
    log_Joff=log_rho+2*math.log1p(-lam)-log_B
    mu0=lam*lam/(1+lam*lam)
    mu1=1-mu0
    J_bound=2*mu0*mu1*(-log_Joff-math.log(2))-math.log(2)
    assert J_bound>20
print('Massless retained heat/rare reverse-KL controls: PASS')
print('BR27 finite diagnostics: PASS; no analytic proof verification implied.')
