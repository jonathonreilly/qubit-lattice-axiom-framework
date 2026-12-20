"""Finite controls on RC118b stopping geometry. Python 3 standard library."""
from itertools import product, combinations
from math import prod
from fractions import Fraction as F

def boxes(lo, hi):
    halves = [((a,(a+b)//2), ((a+b)//2,b)) for a,b in zip(lo,hi)]
    return [(tuple(a for a,b in u),tuple(b for a,b in u)) for u in product(*halves)]

def points(lo,hi):
    return product(*(range(a,b) for a,b in zip(lo,hi)))

def divides(A,V):
    x,y=A
    l,h=V
    if any(i<=j or k<=r for i,j,k,r in zip(y,l,h,x)): return [A]
    if all(l[i]<=x[i] and y[i]<=h[i] for i in range(4)): return []
    if min(b-a for a,b in zip(x,y))==1:
        return [(u,tuple(t+1 for t in u)) for u in points(x,y)
                if not all(a<=b<c for a,b,c in zip(l,u,h))]
    return sum([divides(C,V) for C in boxes(x,y)],[])

def check(n,cut):
    a=(0,)*4
    ch=boxes(a,n)
    for base in points(a,n):
        for i,j in combinations(range(4),2):
            diag = tuple(b+(u in (i,j)) for u,b in enumerate(base))
            assert any(all(l<=p<=q<=h for l,p,q,h in zip(lo,base,diag,hi))
                       for lo,hi in ch)
    leaves=[cut]+sum([divides(C,cut) for C in ch],[])
    hit={}
    for j,(x,y) in enumerate(leaves):
        for u in points(x,y):
            assert u not in hit
            hit[u]=j
    assert len(hit)==prod(n)
    # A cell split touches at most four transverse cells at each plaquette.
    weights={}
    for u in hit:
        for i,j in combinations(range(4),2):
            k,l=(v for v in range(4) if v not in (i,j))
            for s,t in product((0,1),repeat=2):
                w=tuple(x+s*(v==k)+t*(v==l) for v,x in enumerate(u))
                key=(w,i,j)
                weights[key]=weights.get(key,0)+1
    for (u,i,j),c in weights.items():
        assert c==prod(1 if x==0 or x==n[k] else 2
                       for k,x in enumerate(u) if k not in (i,j))
    # Retaining all old cuts inside the selected box would add restrictions.
    assert sum(bool(set(points(*cut)) & set(points(*C))) for C in ch)>1

check((5,6,5,7),((1,1,1,1),(4,5,4,6)))
check((7,6,5,6),((0,0,0,0),(5,4,4,4)))
# b=beta^(1/3) J^(-2), so b^3 J^3 / (beta/J^2) = J^(-1)
assert -2*3+3+2 == -1
assert F(3,4)*3 == 3-F(9,4)/3 == F(9,4)
assert (F(21,2)-3)/11 == F(15,22)
print("RC118b closed faces, changed partitions, cell shares and log powers pass")
