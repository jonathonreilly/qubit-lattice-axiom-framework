"""Finite checks on ED227. Python 3 only."""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as Q
from math import sin, pi


def plus(x,j):
    return tuple(a+int(k==j) for k,a in enumerate(x))


def faces(x,i,j):
    return frozenset([(x,i),(x,j),(plus(x,i),j),(plus(x,j),i)])


zero = (0,0,0)
base = (zero,0)
allfaces = [faces(x,i,j) for i,j in combinations(range(3),2)
            for x in (zero,plus(zero,3-i-j))]
front = [p for p in allfaces if base in p]
others = [p for p in allfaces if base not in p]
assert len(front)==2 and len(others)==4
assert all(all(x[1] or x[2] or j for x,j in p) for p in others)


def boundary(squares):
    edges = Counter(e for p in squares for e in p)
    return {e for e,m in edges.items() if m%2}


assert len(boundary(others))==6 and boundary(others)==boundary(front)
assert boundary(others[:-1])!=boundary(front)
print("two staples, four exterior faces, missing-face defect")

# Locate all possible cuts along a nonperiodic swap of base links.
for L in (2,3,4):
    box = list(product(range(L),repeat=4))
    order = {(x,j):4*r+j for r,x in enumerate(box) for j in range(4)}
    # Only a face meeting the box needs to be tested.
    for x in product(range(-1,L),repeat=4):
        for i,j in combinations(range(4),2):
            active = [order[e] for e in faces(x,i,j) if e in order]
            if len(active)<2:
                continue
            for step in (min(active)+1,max(active)):
                assert abs(step//(4*L**3)-x[0])<=1
print("lexicographic seam and exterior bases")

# Haar replaced by signs in an exact two-copy ratio check.
def weight(x):
    return Q(2)**sum(x[i]*x[i+1] for i in range(3))


states = list(product((-1,1),repeat=4))
for x,y in product(states,repeat=2):
    for k in (1,2,3):
        z,w=x[:k]+y[k:],y[:k]+x[k:]
        ratio=weight(z)*weight(w)/(weight(x)*weight(y))
        assert ratio==Q(2)**((x[k-1]-y[k-1])*(y[k]-x[k]))
print("two-copy seam identity on the sign control")

for R in (4,33,103):
    a=[0]+[sin(pi*j/(4*R+1)) for j in range(1,4*R+1)]+[0]
    tv=sum(abs(x-y) for x,y in zip(a,a[1:]))/sum(a)
    assert tv<=1/R and 2>1/R
print("discrete sine variations and failure of a point mass")
