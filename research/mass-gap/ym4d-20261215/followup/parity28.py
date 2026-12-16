"""Finite PR28 checks. No Monte Carlo estimate or continuum verification."""
import itertools as it
import math
from collections import deque
import numpy as np

def qmul(u, v):
    return np.r_[u[0]*v[0]-u[1:]@v[1:],
                 u[0]*v[1:]+v[0]*u[1:]+np.cross(u[1:],v[1:])]
def inv(u):
    return u*np.array([1,-1,-1,-1])
def prod(us):
    z=np.array([1.,0,0,0])
    for u in us:
        z=qmul(z,u)
    return z
rng=np.random.default_rng(2816)
def q():
    v=rng.normal(size=4)
    return v/np.linalg.norm(v)
def h(u):
    return 1-u[0]

# Enumerate cyclic runs of 1 or 2 vertices. Mixed trace as a function of
# a chosen root quaternion is an orthogonal linear functional, norm one.
basis=np.eye(4)
cases=0
for base in [(0,0,1,1),(0,1,2,2),(0,1,2,3)]:
    for off in range(4):
        labels=base[off:]+base[:off]
        cross=[i for i in range(4) if labels[i]!=labels[(i+1)%4]]
        # Each slot is stored with native orientation. Slots 2 and 3
        # are inverted during traversal, after constructing gauge links.
        U=[[q() for _ in range(4)] for a in range(2)]
        S=[[q() for _ in range(4)] for a in range(2)]
        Z=[[q() for _ in range(4)] for a in range(2)]
        def mixed(mask, chosen, zz):
            def vertex(v,a):
                root=zz if labels[v]==chosen and a==0 else Z[a][labels[v]]
                return qmul(root,S[a][v])
            factors=[]
            for i,a in enumerate(mask):
                l=i
                r=(i+1)%4
                if i>=2:
                    l,r=r,l
                val=prod([vertex(l,a),U[a][i],inv(vertex(r,a))])
                factors.append(val if i<2 else inv(val))
            return prod(factors)[0]
        for mask in it.product(range(2),repeat=4):
            if len({mask[i] for i in cross})==1:
                continue
            eligible=[a for a in set(labels)
                      if sum(labels[i]==a and mask[i-1]!=mask[i] for i in range(4))==1]
            assert eligible
            root=min(eligible)
            f=np.array([mixed(mask,root,e) for e in basis])
            v=q()
            assert abs(np.linalg.norm(f)-1)<2e-12
            assert abs(mixed(mask,root,v)-f@v)<2e-12
            cases+=1
        # Perturbation: common-color traversal is constant, not a Haar word.
        mask=(0,0,0,0)
        assert abs(mixed(mask,0,basis[0])-mixed(mask,0,-basis[0]))<1e-12
        assert abs(mixed(mask,0,basis[0]))>1e-8
print('PR28 root-prefix trace and inverse orientations:',cases,'masks, constant-word control passed')

# Fourier expansion from actual plaquette values by a Walsh transform.
masks=list(it.product(range(2),repeat=4))
char=np.array([[(-1)**sum(a*b for a,b in zip(i,j)) for j in masks] for i in masks])
for k in range(6):
    faces=[[q() for i in range(4)] for _ in range(2)]
    if k:
        faces[0][k%4]=faces[1][k%4]=basis[0]
    beta=.84
    def logw(b):
        return -beta*sum(h(prod([faces[a^b[i]][i] if i<2 else inv(faces[a^b[i]][i])
                                  for i in range(4)])) for a in (0,1))
    values=np.array([logw(b) for b in masks])
    coeff=char@values/16
    active=[j for j in range(1,16) if coeff[j]>1e-13]
    probs={j:1-math.exp(-2*coeff[j]) for j in active}
    law=np.zeros(16)
    for z in it.product((0,1),repeat=len(active)):
        p=math.prod(probs[j] if v else 1-probs[j] for j,v in zip(active,z))
        rows=[j for j,v in zip(active,z) if v]
        span={0}
        for j in rows:
            span=span|{i^j for i in span}
        ok=np.all(char[rows,:]==1,axis=0)
        law[ok]+=p
        for j in range(1,16):
            assert (j in span)==bool(np.all(char[j,ok]==1))
    assert abs(law[0]-1)<1e-12
    assert np.all(law<=np.exp(values-values[0])+1e-12)
    for i,b in enumerate(masks):
        assert abs(law[i]-math.exp(-2*sum(coeff[j] for j in active if char[j,i]<0)))<1e-12
print('PR28 positive-mark law, local binary row duality and face likelihood bound passed')

# Rectangular partitions with independently staggered x cuts and cyclic y.
# Work in a single z-slice, enough to test geometry and x separation.
def edge(x,y,axis,n):
    return (x%n,y%n,axis)
def vertices(e,n):
    x,y,a=e
    return [(x,y),((x+(a==0))%n,(y+(a==1))%n)]
def spatial_face(x,y,n):
    return {edge(x,y,0,n),edge(x+1,y,1,n),edge(x,y+1,0,n),edge(x,y,1,n)}
def parts(n,R):
    span=[]
    while n:
        r=int(rng.integers(1,min(R,n)+1))
        span.append(r)
        n-=r
    return span
tiles=0
for R in [2,3,5,8,13]:
    n=34*R+1
    w=(n-6*R)//(4*R)
    box={}
    root={}
    for start in [0,1,n-1]:
        y0=start
        for height in parts(n,R):
            x0=int(rng.integers(n))
            for width in parts(n,R):
                b=(x0%n,y0%n,width,height)
                root[b]=((x0+width-1)%n,(y0+height-1)%n)
                for x in range(x0,x0+width):
                    for y in range(y0,y0+height):
                        box[x%n,y%n]=b
                x0+=width
            y0+=height
        assert len(box)==n*n
        for y in [0,n//2,n-1]:
            def crossed(e):
                a,b=vertices(e,n)
                return box[a]!=box[b]
            xs=[x for x in range(n) if crossed(edge(x,y,0,n))]
            rails=[min(x for x in xs if x>=2*R+4*k*R) for k in range(w+1)]
            groups=[]
            for k in range(w):
                targets=[x for x in xs if rails[k]<=x<=rails[k+1]]
                route=[edge(targets[0],y,0,n)]
                for lo,hi in zip(targets,targets[1:]):
                    b=box[hi,y]
                    high=y+((b[1]+b[3]-1-y)%n)
                    route.extend(edge(lo,t,0,n) for t in range(y+1,high+1))
                    route.extend(edge(x,high,1,n) for x in range(lo+1,hi+1))
                    route.extend(edge(hi,t,0,n) for t in range(high,y-1,-1))
                assert route[-1]==edge(rails[k+1],y,0,n)
                assert all(crossed(e) for e in route)
                assert len(route)-1<=15*R*R
                supp=set()
                for u,v in zip(route,route[1:]):
                    x,t,axis=u
                    opts=[(x,t),(x-(axis==1),t-(axis==0))]
                    fs=[spatial_face(i,j,n) for i,j in opts if v in spatial_face(i,j,n)]
                    assert len(fs)==1
                    for e in fs[0]:
                        for a,h0 in vertices(e,n):
                            assert (h0-y)%n<=R
                            supp.add(box[a,h0])
                for last in groups[k%2::2]:
                    for b in supp:
                        assert all(1<(root[b][0]-root[c][0])%n<n-1 for c in last)
                groups.append(supp)
                tiles+=1
print('PR28 staggered and cyclic rectangle geometry:',tiles,'spatial tiles passed')

# Time colors use disjoint preceding raw gaps. Explicit short-period test.
for L in [1,3,9]:
    for s in range(2,20*L+1):
        J=max(1,s//L)
        times=[j*L for j in range(J)]+[s]
        for parity in range(2):
            steps=set()
            gaps=set()
            for j in range(parity,J,2):
                steps.update(range(times[j],times[j+1]))
                if j:
                    gap=set(range(times[j]-L,times[j]))
                    assert len(gap)==L and gap.isdisjoint(gaps)
                    gaps.update(gap)
            assert steps.isdisjoint(gaps)
# Site dual path forces opposite endpoint contradiction. Test all 3 by 3.
cells=list(it.product(range(3),repeat=2))
def reach(S,axis,allow_diag):
    seen={p for p in S if p[axis]==0}
    q0=deque(seen)
    while q0:
        x=q0.popleft()
        for u in S-seen:
            diff=[abs(a-b) for a,b in zip(x,u)]
            if (max(diff) if allow_diag else sum(diff))==1:
                q0.append(u)
                seen.add(u)
    return any(x[axis]==2 for x in seen)
for bits in it.product((0,1),repeat=len(cells)):
    opened={x for x,b in zip(cells,bits) if b}
    assert reach(opened,1,False)!=reach(set(cells)-opened,0,True)
assert reach({(0,0),(1,1),(2,2)},0,True)
assert not reach({(0,0),(1,1),(2,2)},0,False)
print('PR28 separated temporal gaps and duality, diagonal-deletion control passed')

for _ in range(100):
    u=[q() for _ in range(4)]
    delta=.1
    v=[]
    for w in u:
        z=w+delta*.4*q()
        v.append(z/np.linalg.norm(z))
    assert all(np.linalg.norm(a-b)<delta for a,b in zip(u,v))
    assert h(prod(v))>=h(prod(u))/2-8*delta**2-1e-12
# Test the need for a displacement penalty.
w=np.array([math.cos(.08),math.sin(.08),0,0])
assert np.linalg.norm(w-basis[0])<.1 and h(prod([w]*4))/2>0
# A discrete exactly independent endpoint model. Keeping the extra bit
# separates the endpoint laws perfectly.
plain={(x,y) for x,y in it.product(range(2),repeat=2)}
full={(x,y,x^y) for x,y in plain}
assert {(x,1-y) for x,y in plain}==plain
assert not full.intersection((x,1-y,r) for x,y,r in full)
for a in [.1,.05,.025]:
    r=math.exp(-a)
    assert 0<(1-r)/(1+r)<a
    s=math.ceil(1/(2*a))
    lam=math.exp(-s*a*a)
    rho=math.exp(-1/a**2)
    mu=((rho+(1-rho)*lam)**2+rho*(1-rho)*(1-lam)**2)/(1+lam**2)
    logJ=math.log(2)-1/a**2+math.log1p(-rho)+2*math.log1p(-lam)-math.log1p(lam**2)
    assert 2*mu*(1-mu)*(-logJ)-math.log(2)>.4/a**2
print('PR28 displacement, retained-record, massless and rare-state controls passed')

# Actual positive conditional Walsh weights with hidden masks summed out.
energies=np.array([logw(b) for b in masks])
p=np.exp(energies-energies.max())
p=p.reshape(2,2,2,2).sum(axis=2)
p/=p.sum()
M=np.sqrt(p.reshape(4,2))
F0=np.eye(4)[::-1]
Fs=np.eye(2)[::-1]
aff=np.sum(M*(M@Fs))
assert np.allclose(F0@M,M@Fs)
for sign in [1,-1]:
    assert abs(np.sum((M@(np.eye(2)+sign*Fs)/2)**2)-(1+sign*aff)/2)<1e-12
assert np.linalg.norm(M,ord=2)**2<=(1+aff)/2+1e-12
# Many disjoint equality rows may encode just one common bit.
A=np.zeros((16,16))
A[0,0]=A[15,15]=1/math.sqrt(2)
assert np.linalg.matrix_rank(A)==2 and abs(np.linalg.norm(A,ord=2)**2-.5)<1e-12
print('PR28 normalized tensor parity decomposition and rank-overcount control passed')

# Lift signs on arbitrarily oriented slots contribute one central sign only.
for b in masks:
    v=[faces[b[i]][i] if i<2 else inv(faces[b[i]][i]) for i in range(4)]
    for z in it.product((-1,1),repeat=4):
        assert np.allclose(prod([a*u for a,u in zip(z,v)]),math.prod(z)*prod(v))
print('PR28 arbitrary lift-sign reduction passed')
