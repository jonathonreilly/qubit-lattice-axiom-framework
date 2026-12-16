"""Finite HJ27 diagnostics; not a verification of physical limits."""
import math
from fractions import Fraction as F
import numpy as np

# Geometry: rows and columns are actual retained x-link boundary sites.
for n, h in [(6,2),(7,2),(11,3),(13,4),(16,4),(24,7)]:
    def block(y,z):
        a,b = y//(h+1), z//(h+1)
        if (a<n//(h+1) and b<n//(h+1)
                and y%(h+1)>0 and z%(h+1)>0):
            return a,b
        return None
    nb = (n//(h+1))**2
    chosen = {(y,z):block(y,z) for y in range(n) for z in range(n) if block(y,z)}
    assert len(chosen) == nb*h*h
    internal_without_unary = 0
    for (y,z), ij in chosen.items():
        neighbors=[((y+1)%n,z),((y-1)%n,z),(y,(z+1)%n),(y,(z-1)%n)]
        assert all(block(*u) in (ij,None) for u in neighbors)
        internal_without_unary += all(u in chosen for u in neighbors)
        d=y%(h+1)
        assert 1<=d<=h and block(y-d,z) is None
        assert all(block(y-j,z)==ij for j in range(d))
    if h>=3:
        assert internal_without_unary == nb*(h-2)**2
print("HJ27 geometry: separated full squares, actual unanchored interiors and separator paths passed")

# Exact rational lower bound on the weighted curvature margin.
for h in range(2,200):
    r=F(1,32*h)
    beta=32*h*h
    denom=6-18*r*r-F(2,beta)
    bound=6-F(8,(h+1)**2)
    b=1-F(1,4*h*h)
    assert bound<=b*denom
    assert 6/denom>1  # unweighted full degree-six test fails
    th=math.pi/(h+1)
    w=np.sin(th*np.arange(1,h+1))
    assert min(w)**2 >= 4/(h+1)**2-1e-14
    # Exact adjacency formula independently checked by explicit finite pair recurrence.
    lhs=np.pad(w,1)[:-2]+np.pad(w,1)[2:]
    assert np.max(np.abs(lhs-2*math.cos(th)*w)) < 1e-13
print("HJ27 weighted comparison: degree-six unweighted failure, Dirichlet sine-weight margin for h=2..199")

# Cap entries and growth constants, independent rational inequalities.
for h in [2,3,5,10]:
    r=F(1,32*h); kappa=r*r/(2*h); m=h*h
    # beta chosen enormously solely to instantiate the denominator/log price.
    beta=10**40
    b=1-1/(4*h*h)
    q=2+math.ceil(math.log(128*beta*m*(h+1)**2)/(-math.log(b)))
    ell=2*q+1
    num=F(32768*m,kappa)
    M=ell*((num.numerator+num.denominator-1)//num.denominator)
    s=kappa/(32768*64*m*h*h*ell)
    assert 18*h*h*s <= r*r
    assert 4*m + 45*m*h*h*s*M <= kappa*M/(4096*ell)
    assert (10+3*math.log1p(beta)+math.log(32))*m/beta <= float(kappa/(4096*ell))
    assert float(kappa*M/(256*ell)-2*kappa*M/(4096*ell)) >= float(kappa*M/(512*ell))
    assert float(8*beta*m*(h+1)**2*b**(q-1)) <= 1/16
print("HJ27 cap-entry and center coefficients: exact trial/candidate bounds on four square sizes")

# Quaternion multiplication sends x-neighbor to pair face; anchor covariance.
rng=np.random.default_rng(2716)
def qmul(a,b):
    a0,b0=a[0],b[0]; u,v=a[1:],b[1:]
    return np.r_[a0*b0-u@v, a0*v+b0*u+np.cross(u,v)]
def inv(a):
    return a*np.array([1,-1,-1,-1])
def unit():
    u=rng.normal(size=4); return u/np.linalg.norm(u)
def trns(v,y0,y1):
    return qmul(qmul(y0,v),inv(y1))
for h in (2,3,5):
    left=[unit() for _ in range(h)]; right=[unit() for _ in range(h)]
    v=[unit() for _ in range(h+1)]; u=[v[0]]
    for j in range(1,h+1):
        # transport from prior site toward new site
        u.append(trns(u[-1],left[j-1],right[j-1]))
    hs=[]
    for j in range(1,h+1):
        trans=trns(v[j-1],left[j-1],right[j-1])
        p=qmul(v[j],inv(trans))
        assert abs(p[0]-(v[j]@trans))<1e-12
        hs.append(max(0.,1-p[0]))
        assert np.linalg.norm(v[j]-u[j]) <= sum(math.sqrt(2*x) for x in hs)+1e-12
        assert np.linalg.norm(v[j]-u[j])**2 <= 2*j*sum(hs)+1e-12
    g0=[unit() for _ in range(h+1)]; g1=[unit() for _ in range(h+1)]
    def gauge(q,gx,gy): return qmul(qmul(gx,q),inv(gy))
    u2=[gauge(v[0],g0[0],g1[0])]
    for j in range(1,h+1):
        ym0=gauge(left[j-1],g0[j],g0[j-1])
        ym1=gauge(right[j-1],g1[j],g1[j-1])
        u2.append(trns(u2[-1],ym0,ym1))
        assert np.linalg.norm(u2[-1]-gauge(u[j],g0[j],g1[j]))<1e-11
print("HJ27 normalized path anchor geometry: quaternion transport, Cauchy witness and gauge covariance passed")

# A direct space-only Schur complement countercontrol. The full Gaussian
# transverse Laplacian has a zero mode. Eliminating exact interior squares
# (Dirichlet invertible) transfers rather than destroys the zero mode.
n=9; h=2
L=np.zeros((n*n,n*n))
for i in range(n):
    for j in range(n):
        k=i*n+j
        for y,z in [((i+1)%n,j),((i-1)%n,j),(i,(j+1)%n),(i,(j-1)%n)]:
            L[k,k]+=1
            L[k,y*n+z]-=1
S=np.array([i*n+j for i in range(n) for j in range(n) if i%3 and j%3])
R=np.array([i for i in range(n*n) if i not in S])
assert min(np.linalg.eigvalsh(L[np.ix_(S,S)]))>1.0
for mu in [0.,1e-3,1e-2]:
    Q=L+mu**2*np.eye(n*n)
    A=Q[np.ix_(S,S)]; C=Q[np.ix_(S,R)]
    K=Q[np.ix_(R,R)]-C.T@np.linalg.solve(A,C)
    u=np.ones(len(R))
    rq=u@K@u/(u@u)
    assert -1e-12 <= rq <= mu**2*n*n/len(R)+1e-12
    if mu==0:
        assert np.linalg.norm(K@u)<1e-11
# Positive normalized slow exterior at a physical period.
for a in [1/16,1/256,1/4096]:
    P=round(1/a)
    heat=1+math.exp(-P*a*a)
    assert abs(2-heat)<=a
print("HJ27 massless controls: exact Dirichlet-Schur zero mode preserved; positive residual heat approaches 2")
print("HJ27 finite diagnostics passed; same-lineage, no continuum or independent verification.")
