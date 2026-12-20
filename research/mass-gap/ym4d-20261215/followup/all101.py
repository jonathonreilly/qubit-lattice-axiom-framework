"""AM101. Finite checks only."""
from fractions import Fraction as Q
from itertools import product
alternating = 0
for bits in product((0,1),repeat=4):
    cut = [j for j in range(4) if bits[j] != bits[(j+1)%4]]
    assert len(cut) in (0,2,4)
    if len(cut)==4:
        alternating += 1
    if not cut:
        continue
    outer = [(j+bits[j])%4 for j in cut]
    assert all(not bits[j] for j in outer)
    for i,j in product(outer,repeat=2):
        if (i-j)%4==2:
            # Opposite exterior sites may use any two-step path whose
            # two edges have one unmarked exterior endpoint apiece.
            assert all(not bits[i] or not bits[t] for t in [(i+1)%4,(i-1)%4])
assert alternating==2
print("square cut patterns: 16, alternating: 2")
r = Q(1,5)
masks = {}
for a,b in product(product((0,1),repeat=4),repeat=2):
    val = tuple(x*y for x,y in zip(a,b))
    w=sum(a)+sum(b)
    masks[val]=masks.get(val,0)+r**w*(1-r)**(8-w)
assert all(masks[t]==(r*r)**sum(t)*(1-r*r)**(4-sum(t)) for t in masks)
print("two independent masks on 4 links: 256 inputs, 16 iid outputs")
