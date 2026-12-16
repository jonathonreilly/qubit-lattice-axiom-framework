"""Finite diagnostics for NC20: not independent proof verification."""
from fractions import Fraction as Q
from itertools import product
import cmath
import math

# Build the actual compact curl on a fixed four-dimensional block.
# A GF(2) nonzero minor of size r is also nonzero over the reals.
# Independent interior-vertex gradients supply the matching upper bound.
def compact_rank(b):
    vertices=list(product(range(1,b-1),repeat=4))
    links=[]
    for x in vertices:
        for i in range(4):
            if x[i] < b-2:
                links.append((x,i))
    idx={e:j for j,e in enumerate(links)}
    def shift(x,i):
        t=list(x); t[i]+=1; return tuple(t)
    piv={}
    for x in product(range(b),repeat=4):
        for i in range(4):
            for j in range(i+1,4):
                if x[i]==b-1 or x[j]==b-1:
                    continue
                row=0
                for e in ((x,i),(shift(x,i),j),(shift(x,j),i),(x,j)):
                    if e in idx:
                        row ^= 1<<idx[e]
                while row:
                    k=row.bit_length()-1
                    if k in piv:
                        row ^= piv[k]
                    else:
                        piv[k]=row
                        break
    m=b-2
    expected=4*(m-1)*m**3-(m-2)**4
    assert len(piv)==expected
    return len(piv)

for b in (4,5,6,8):
    r=compact_rank(b)
    print("compact curl exact rank lower + gradient upper", b,r, str(Q(3*r,2*b**4)))
assert all(Q(3*(4*(b-3)*(b-2)**3-(b-4)**4),2*b**4)<Q(9,2)
           for b in range(4,100))
assert float(Q(3*(4*(10000-3)*(10000-2)**3-(10000-4)**4),2*10000**4))>4.49

# Compact Gaussian variance / covariation check. In 2d periodic exact form
# one-color projection P=I-J/M. Two disjoint-support unit curls of zero
# total sum give exact orthogonal retained coordinates.
M=64
P=[[Q(int(i==j))-Q(1,M) for j in range(M)] for i in range(M)]
basis=[]
for start in (0,8):
    v=[Q(0)]*M
    for j,sgn in enumerate((1,-1,1,-1)):
        v[start+j]=Q(sgn,2)
    basis.append(v)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
Pv=[[dot(row,v) for row in P] for v in basis]
assert Pv==basis
assert dot(basis[0],basis[1])==0 and all(dot(v,v)==1 for v in basis)
weights=[Q(1)]*M
for j in range(4): weights[j]=Q(2)
for j in range(8,12): weights[j]=Q(3)
w=[Q(2),Q(3)]
# E=.5 sum f_i(F_i^2-E F_i^2); Z=.5 sum_a w_a(X_a^2-1).
# Wick gives Cov(F_i^2,X_a^2)=2(Pv_a)_i^2.
varE=Q(1,2)*sum(weights[i]*weights[j]*P[i][j]**2
                for i in range(M) for j in range(M))
varZ=Q(1,2)*sum(w[i]*w[j]*dot(basis[i],Pv[j])**2
                for i in range(2) for j in range(2))
cov=Q(1,2)*sum(weights[i]*w[j]*Pv[j][i]**2
               for i in range(M) for j in range(2))
assert cov==varZ==Q(13,2)
assert varE+varZ-2*cov==varE-varZ>=0
# Wrong factor two gives incorrect cov/variance cancellation.
assert 2*cov!=4*varZ
print("exact Gaussian compact-score Wick cov = variance",varZ,
      "; residual",varE-varZ)

# Actual common environment: both conditional laws have zero mean and
# variance one but differ in the fourth moment (shared hidden boundary).
# Thus samples independent *conditionally* but non-independent jointly.
laws=[[(Q(1,2),-1),(Q(1,2),1)],
      [(Q(1,8),-2),(Q(3,4),0),(Q(1,8),2)]]
fourths=[]
for law in laws:
    assert sum(p for p,x in law)==1
    assert sum(p*x for p,x in law)==0
    assert sum(p*x*x for p,x in law)==1
    fourths.append(sum(p*x**4 for p,x in law))
assert fourths==[1,4]
joint4=sum(v*v for v in fourths)/2
prod4=(sum(fourths)/2)**2
assert joint4-prod4==Q(9,4)
for n in (2,4,8,16):
    # n^4 block scores, each weight n^-2; sum squared weights one.
    N=n**4; weight=n**-2; t=1.3
    gaussian=math.exp(-t*t/2)
    for law in laws:
        p=sum(float(prob)*cmath.exp(1j*t*weight*x) for prob,x in law)
        third=float(sum(prob*abs(x)**3 for prob,x in law))
        # Compare one factor directly to exp(-t²w²/2);
        # product difference <= N times individual difference.
        rhs=N*((abs(t*weight)**3/6)*third+(t*weight)**4/8)
        assert abs(p**N-gaussian)<=rhs+1e-12
        assert rhs<=1.0
print("conditional characteristic product bound and correlated boundary control passed")

# Fixed continuous weak convergence / small L2 errors do not control
# increasingly oscillatory nonlinear readouts. Exact tiny shifts encode
# common fair or rare label.
for n in (3,17,200):
    for g1,g2 in product(range(-2,3),repeat=2):
        for sign in (-1,1):
            x=Q(g1,n)+Q(sign,3*n); y=Q(g2,n)+Q(sign,3*n)
            gx=math.sin(2*math.pi*n*float(x)); gy=math.sin(2*math.pi*n*float(y))
            assert abs(gx-sign*math.sqrt(3)/2)<1e-12
            assert abs(gx*gy-0.75)<1e-12
        for bit in (0,1):
            x=Q(g1,n)+Q(bit,3*n)
            assert ((n*x)%1>Q(1,6))==bool(bit)
    p=Q(1,n)
    assert p*(1-p)/p==1-p
print("shared-sign digital and rare-bit normalization controls passed")
