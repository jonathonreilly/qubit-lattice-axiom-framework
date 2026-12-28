"""TP251. Explicit enumeration with spatially coupled binary increments."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

def test(gap):
    # Entries 0-1 at times 0 and gap and 1-2 at times 0 and gap.
    # Delete 0 first, then 1. Conditional increments are not independent
    # between vertices. Each conditional step has absolute bias <= 4/5.
    states = list(product((-1, 1), repeat=3))
    increments = {}
    for a, b, c in states:
        increments[(a,b,c)] = F((3+a*b)*(2+b*c), 48)
    assert sum(increments.values()) == 1
    assert increments[(1,1,1)] != increments[(1,-1,1)]
    for i in range(3):
        for h in states:
            opp = h[:i]+(-h[i],)+h[i+1:]
            p, q = increments[h], increments[opp]
            assert abs(p-q)/(p+q) <= F(4,5)
    result = Counter()
    for frames in states:
        for seq in product(states, repeat=gap):
            p = F(1,8)
            v = frames
            for h in seq:
                v = tuple(a*b for a,b in zip(v,h))
                p *= increments[h]
            x,y,z = frames
            a,b,c = v
            result[(x*y,a*b,y*z,b*c)] += p
    assert sum(result.values()) == 1
    floor = (1-F(4,5)**gap)**2
    if gap:
        assert len(result) == 16
        assert min(result.values()) >= floor/16
        assert min(result.values()) < F(1,16)
        assert max(result.values()) <= 1-15*floor/16
    else:
        assert len(result) == 4
        assert any(t not in result for t in product((-1,1), repeat=4))

for d in range(4):
    test(d)
print("TP251 conditional repeated-edge and zero-gap controls passed")
