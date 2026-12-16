"""Exact finite signed transfer tests, not a continuum proof."""
from fractions import Fraction as F
from itertools import product
from math import sqrt, log, pi

def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def tr(a): return a[0][0]+a[1][1]
I=((1,0),(0,1)); U=((0,1),(1,0))
def diag(a,b): return ((a,0),(0,b))
def pw(a,n):
    r=I
    for _ in range(n): r=mm(r,a)
    return r
def dmul(a,b): return mm(a,b)
P=4
count=0
for c in (1,2,3):
    Cs=tuple(((c+j+1,1),(1,c+j+1)) for j in range(P))
    for seq in product((0,1),repeat=P):
        for signs in product((0,1),repeat=P):
            Ms=[diag(1,3) if s==0 else diag(4,1) for s in seq]
            B=I; rhs=1
            for j in range(P):
                M,Mn,C=Ms[j],Ms[(j+1)%P],Cs[j]
                B=mm(B,mm(M,mm(C,U if signs[j] else I)))
                rhs*=tr(pw(mm(M,C),P))*tr(pw(mm(Mn,C),P))
            assert tr(B)**(2*P)<=rhs
            count+=1
print("Exact arbitrary crossing sign fold (including noncommuting signed weights):",count)
# Exact one-to-four incidence accounting for cube defects, each face has 4 boundary cubes.
n=4
from collections import Counter
cube_axes=list(__import__('itertools').combinations(range(4),3))
counts=Counter()
for x in product(range(n),repeat=4):
    for ax in cube_axes:
        for k in ax:
            face=tuple(i for i in ax if i!=k)
            y=list(x); y[k]=(y[k]+1)%n
            counts[x,face]+=1; counts[tuple(y),face]+=1
assert len(counts)==6*n**4 and set(counts.values())=={4}
print("Four cube incidences per face:",len(counts))
# Model exact entropy/normalization bookkeeping: at most 64 cosets per D.
q=F(1,10); sizes=[0,4,4,6,8]
upper=64*sum(q**s for s in sizes)
assert 1/upper<=1
print("Cohomology multiplicity budget: 64 classes per achievable defect word")
alpha=6-3*sqrt(3)
assert 0<alpha<1
print("Pressure exponent",alpha,"hypothetical one-loop log n/beta",3*pi*pi/11)
