"""IL227 finite identity checks. Python >= 3.10. This uses a tiny multigraph
and checks only the counting, twist comparison and one-site symmetry."""
from itertools import product
from collections import Counter

# Two positive bonds per axial cycle, distinguished even on the 2^4 torus.
edges=[(v,j) for v in range(16) for j in range(4)]
def bit(v,j):
    return 1<<(4*v+j)

star=[sum(bit(v,j) for v,j in edges if x in (v,v^(1<<j))) for x in range(16)]
seam=[sum(bit(v,j) for v,j in edges if j==k and (v>>j)&1) for k in range(4)]
faces=[bit(v,j)|bit(v,k)|bit(v^(1<<k),j)|bit(v^(1<<j),k)
       for v,j in edges for k in range(j)]
cycles=[[bit(v,j)|bit(v^(1<<j),j) for v in range(16) if not (v>>j)&1]
        for j in range(4)]
def add_basis(generators):
    basis={0}
    for x in generators:
        basis.update([a^x for a in basis])
    return basis

def rank(generators):
    pivots={}
    for x in generators:
        while x:
            k=x.bit_length()
            if k not in pivots:
                pivots[k]=x
                break
            x^=pivots[k]
    return len(pivots)

for x in star+seam:
    assert all((x&p).bit_count()%2==0 for p in faces)
for x in star:
    assert all((x&c).bit_count()%2==0 for family in cycles for c in family)
for j,x in enumerate(seam):
    for k,family in enumerate(cycles):
        assert all((x&c).bit_count()%2==(j==k) for c in family)
assert rank(star)==15 and rank(star+seam)==19
assert rank(faces)+19==64
periodic=add_basis(star)
twists=add_basis(seam)
assert len(periodic)==1<<15 and len(twists)==16
def polynomial(twist):
    return Counter((x^twist).bit_count() for x in periodic)
def evaluate(hist,r):
    return sum(n*r**(64-k) for k,n in hist.items())

base=polynomial(0)
for t in twists:
    h=polynomial(t)
    assert not t or min(h)>=8
    for r in (1,2,4,16):
        assert evaluate(h,r)<=evaluate(base,r)
print('twist classes, rank, all parallel cycles and partition comparisons')
# Simultaneous flip retains exactly two low directions if each copy has
# even/odd simple top levels and every other energy is >=1.
levels=((0,1),(.01,-1),(1,1),(1,-1))
assert sorted(x+y for (x,p),(y,q) in product(levels,repeat=2)
              if p*q==1 and x+y<1)==[0,.02]
print('two-copy parity restriction')
