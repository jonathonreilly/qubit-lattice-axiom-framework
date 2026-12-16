"""Finite A19 diagnostics: quotient geometry, sector factors, top normalization.
They check algebra and scale bounds, not the needed adjoint heat estimate.
"""
import math
import itertools as it
from fractions import Fraction as F
import numpy as np


def mult(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],
                 a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:], b[1:])]

def inv(a):
    return a*np.array([1,-1,-1,-1])

def comm(a,b):
    return mult(mult(mult(a,b),inv(a)),inv(b))

rng = np.random.default_rng(19)
one = np.array([1.,0,0,0])
for _ in range(100):
    a,b = rng.normal(size=(2,4))
    a /= np.linalg.norm(a); b /= np.linalg.norm(b)
    v = np.linalg.norm(np.cross(a[1:],b[1:]))**2
    c = comm(a,b)
    assert abs(np.linalg.norm(c-one)**2-4*v)<1e-12
    assert abs(np.linalg.norm(c+one)**2-4*(1-v))<1e-12
# Nontrivial commuting quotient seed not close to commuting in SU(2)
i,j,k=np.eye(4)[1:]
assert np.allclose(comm(i,j),-one)
assert np.allclose(comm(j,k),-one)
assert np.allclose(comm(k,i),-one)
print("Quotient near-commutation includes antipodal SU(2) commutators: pass")

# Coface incidence and the six global periods on a four torus.
# Cubes are distinct at these lengths; bit-packed exact GF(2) rank.
sites=list(it.product(range(4),repeat=4))
dim=4; V=len(sites)
pairs=list(it.combinations(range(dim),2))
trips=list(it.combinations(range(dim),3))
edges=[(x,a) for x in sites for a in range(dim)]
faces=[(x,a,b) for x in sites for a,b in pairs]
fi={f:j for j,f in enumerate(faces)}
ei={e:j for j,e in enumerate(edges)}

def shift(x,a):
    y=list(x);y[a]=(y[a]+1)%4;return tuple(y)

def rank(rows):
    basis={}
    for row in rows:
        while row:
            pivot=row.bit_length()-1
            if pivot in basis: row^=basis[pivot]
            else: basis[pivot]=row;break
    return len(basis)

def bitxor(indices):
    out=0
    for j in indices: out^=1<<j
    return out

def d1row(x,a,b):
    return bitxor(ei[z] for z in [(x,a),(shift(x,b),a),(x,b),(shift(x,a),b)])

def d2row(x,a,b,c):
    return bitxor(fi[z] for z in [(x,a,b),(shift(x,c),a,b),
                                   (x,a,c),(shift(x,b),a,c),
                                   (x,b,c),(shift(x,a),b,c)])
d1rows=[d1row(*f) for f in faces]
d2rows=[d2row(x,*t) for x in sites for t in trips]
assert rank(d1rows)==3*V-3
assert len(faces)-rank(d2rows)==3*V+3
seams=[bitxor(fi[x,a,b] for x in sites if x[a]==0 and x[b]==0)
       for a,b in pairs]
assert all(not ((s & row).bit_count()%2) for s in seams for row in d2rows)
periods=[bitxor(fi[x,a,b] for x in sites if all(x[z]==0 for z in range(dim) if z not in (a,b)))
         for a,b in pairs]
assert all((s&p).bit_count()%2 == (h==l)
           for h,s in enumerate(seams) for l,p in enumerate(periods))
print("4^4 cochain dimensions and six independent closed twist seams: pass")

# Small positive weight toy: exact finite normalization and magnetic projection.
# Exact 2-cochain image = span(1,2), add one electric direction (4).
# A magnetic bit 8 must be excluded; last bit 16 corresponds to nonclosure.
def weight(c):
    return math.prod([F(2),F(3),F(5),F(7),F(11)][j] if c & (1<<j) else F(1)
                     for j in range(5))
w=[weight(c) for c in range(32)]
Zw=sum(w[:8])/8
Zad=sum(w)/32
q0=sum(w[:8])/sum(w)
assert Zw/4==Zad*q0
assert sum(w[:16])/sum(w) != q0, "closed-only projection loses magnetic condition"
print("Exact bit-code normalizer; magnetic sector cannot be dropped: pass")

# Finite flat-orbit kernel factor; use arbitrary bit subgroup of matching
# dimension N+2. Positive weights model each edge's two possible readings.
N=2; E=3*N; D=N+2
bits=list(range(1<<E)); flat=list(range(1<<D))
we=[math.prod(F(e+2) if b&(1<<e) else F(1) for e in range(E)) for b in bits]
fiber_mass=F(1<<D,1<<E)
cross_good=sum(we[b] for b in flat)/(1<<D)
Fxy=F(3,7) # arbitrary spatial product
K_good=fiber_mass*Fxy*cross_good
assert K_good==Fxy*sum(we[b] for b in flat)/(1<<E)
K_ad_lower=Fxy*sum(we)/(1<<(2*E))
assert K_good/(1<<E)<=K_ad_lower
# Flat bits cannot generally be replaced by all independent bits.
assert K_good/(1<<E)<K_ad_lower
print("Good-fiber Haar mass and flat-crossing factors: pass")

# Finite positive matrices: pointwise positive domination gives Perron
# domination even when Loewner order is false. Truncate a rare state.
K=np.array([[1.,0.1],[0.1,0.9]])
p,omegas=np.linalg.eigh(K); p=p[-1]; omega=omegas[:,-1]
G=np.diag([1.,0.])
d=float(np.linalg.norm((np.eye(2)-G)@omega)**2)
Kgood=G@K@G
assert max(np.linalg.eigvalsh(Kgood))>=p*(1-d)-1e-14
Kad=np.array([[1.001,0.01],[0.01,0.001]])
assert np.min(Kad-Kgood)>=0
assert np.min(np.linalg.eigvalsh(Kad-Kgood))<0
lam=max(np.linalg.eigvalsh(Kad))
assert lam>=p*(1-d)

# A19.9-10 finite numerical check with arbitrary positive contraction.
C=np.array([[1.,0.1],[0.1,0.8]])
D=np.array([[1.001,0.11],[0.11,0.805]])
p=max(np.linalg.eigvalsh(C)); lam=max(np.linalg.eigvalsh(D))
for u,P in [(4,40),(10,40),(6,12)]:
    Zc=lambda t: np.sum(np.linalg.eigvalsh(C)**t)
    Zd=lambda t: np.sum(np.linalg.eigvalsh(D)**t)
    H=math.log(Zc(P)/p**P)
    eu=abs(Zd(u)/Zc(u)-1)
    eP=abs(Zd(P)/Zc(P)-1)
    assert eu<1
    lo=(1-eu)*math.exp(-u*(H+math.log1p(eP))/P)
    hi=(1+eu) # lower Perron ratio >=1 by kernel domination
    R=(Zd(u)/lam**u)/(Zc(u)/p**u)
    assert lo-1e-12<=R<=hi+1e-12
print("Actual Perron factor in finite positive-kernel comparison: pass")

kappa=1-math.sqrt(3)/2
for c in [0.01, kappa/8]:
    # P grows with beta exponent 4*c + slack; NP exponent =7*c+slack.
    slack=(kappa-7*c)/2
    assert slack>0 and 7*c+slack<kappa
assert 7*0.1>kappa
print("Long-probe exponential scale threshold c <", round(kappa/7,6))
eta=0.01
M=1/(1-math.exp(-4*math.pi*eta))
assert M>1.25
print("Massless even-mode heat with trivial comparison error:",f"{M:.6f}")

# Same reference top, positive kernels, both endpoints compressed.
# A19.12-13 use inequality on entries; this does not imply Loewner order.
p=max(np.linalg.eigvalsh(C)); T=C/p; B=D/p
G=np.diag([1.,0.]); Ag=G@T@G
for m in [2,3,7]:
    Am=np.linalg.matrix_power(Ag,m); Bm=np.linalg.matrix_power(B,m)
    Tm=np.linalg.matrix_power(T,m)
    Ahs=np.linalg.norm(Am,'fro')**2; Bhs=np.linalg.norm(Bm,'fro')**2
    Ths=np.linalg.norm(Tm,'fro')**2
    assert np.min(Bm-Am)>=-1e-14
    assert np.min(Tm-Am)>=-1e-14
    assert np.linalg.norm(Bm-Am,'fro')**2<=Bhs-Ahs+1e-14
    assert np.linalg.norm(Tm-Am,'fro')**2<=Ths-Ahs+1e-14
    Bn=Bm/(max(np.linalg.eigvalsh(B))**m)
    eigdist=np.linalg.norm(np.linalg.eigvalsh(Tm)-np.linalg.eigvalsh(Bn))
    assert eigdist<=np.linalg.norm(Tm-Bn,'fro')+1e-14
    budget=math.sqrt(Ths-Ahs)+math.sqrt(Bhs-Ahs)+np.linalg.norm(Bm-Bn,'fro')
    assert np.linalg.norm(Tm-Bn,'fro')<=budget+1e-14
print("Actual normalized HS weights and ordered spectral comparison: pass")
# Inverting the bounded-adjoint-heat norm inequality does not require
# bounded Wilson heat as a separate hypothesis.
for s in [F(0),F(1,100),F(1,3),F(3,4)]:
    lo=1/(1+s); hi=1/(1-s)
    for gamma in [lo+i*(hi-lo)/10 for i in range(11)]:
        assert abs(gamma-1)<=s*gamma
        assert lo<=gamma<=hi
    assert abs((lo-F(1,1000))-1)>s*(lo-F(1,1000))
    assert abs((hi+F(1,1000))-1)>s*(hi+F(1,1000))
print("Bounded-heat seed inversion avoids long-probe threshold c <",round(kappa/4,6))
