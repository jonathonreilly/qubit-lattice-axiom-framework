"""Finite controls for the commuting-holonomy tube. No continuum inference."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import pi, sin

def move(x,j):
    y=list(x)
    y[j]=(y[j]+1)%shape[j]
    return tuple(y)

def seam(x,j):
    return x[j]==shape[j]-1

def shifted(x,j):
    # Exact phases in units of 2 pi, chosen incommensurate on this grid.
    return Q(1,(5,7,11,13)[j]) if seam(x,j) else Q(0)

for shape in [(4,4,4,4),(4,4,4,7),(5,5,5,4)]:
    points=list(product(*(range(l) for l in shape)))
    tree=set()
    roots=0
    for x in points:
        if not any(x):
            roots+=1
            continue
        j=next(j for j in range(4) if x[j])
        y=list(x)
        y[j]-=1
        assert not seam(tuple(y),j) and sum(y)<sum(x)
        tree.add((tuple(y),j))
    assert roots==1 and len(tree)==len(points)-1
    V=len(points)
    free=4*V-len(tree)
    assert free-4==3*V-3
    # Count normal powers of beta^{-1/2} versus independent crossings.
    assert 9*V-(3*(free-4)+2*3)==3
    faces=0
    for x in points:
        for j,k in combinations(range(4),2):
            hol=(shifted(x,j)+shifted(move(x,j),k)
                 -shifted(move(x,k),j)-shifted(x,k))
            assert hol==0
            faces+=1
    assert faces==6*V
    for j in range(4):
        x=(0,0,0,0)
        val=Q(0)
        for _ in range(shape[j]):
            val+=shifted(x,j)
            x=move(x,j)
        assert val!=0
print("Three periodic seam configurations and normalization power passed")
assert (pi/2)**2.5<4
for j in range(1,101):
    h=j/100
    assert sin(h)**2 >= 4*h*h/pi**2
    assert (h-sin(2*h)/2)/pi >= 8*h**3/(3*pi**3)
print("Tube and exact Haar ball formulas passed")
# A positive stochastic transfer with fixed excess at time four.
for d in [2,3,4]:
    p=Q(1,2*d)
    D=4*d**4
    same=p+(1-p)/(D+1)
    other=(1-p)/(D+1)
    for _ in range(2):
        same,other=(same*same+D*other*other,
                    2*same*other+(D-1)*other*other)
    assert (D+1)*same-1==Q(1,4)
    assert same-other==p**4
print("Positive stochastic transfers with growing multiplicity passed")
