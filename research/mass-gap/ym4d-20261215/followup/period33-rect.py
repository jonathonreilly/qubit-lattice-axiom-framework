"""P33R tests, exact incidence and geometric powers."""
from fractions import Fraction as Fr
from collections import Counter

def boundary(w,h):
    b = Counter()
    for x in range(w):
        for y in range(h):
            b[x,y,0] += 1
            b[x+1,y,1] += 1
            b[x,y+1,0] -= 1
            b[x,y,1] -= 1
    return {k:v for k,v in b.items() if v}

for w in range(1,15):
    for h in range(w,20):
        cycle = boundary(w,h)
        assert len(cycle)==2*(w+h)
        assert {k:v for k,v in cycle.items() if k[2]==0 and k[1]>0} == {
            (x,h,0):-1 for x in range(w)}
        # Reversing the tree order incurs h edges instead of w.
        if h>w:
            assert len([k for k in cycle if k[2]==1 and k[0]>0])>w
print("ordered strip boundary and reversed-order control")

for i in range(61):
    for j in range(i+1):
        long,short = Fr(i,120),Fr(j,120)
        area = long+short
        assert 2*short+long-1 <= area-Fr(1,2)
        assert area+long-1 <= area-Fr(1,2)
        power = max(long,2*area-Fr(1,2))
        assert (power<=area)==(area<=Fr(1,2))
        assert (power<=long)==(2*area<=long+Fr(1,2))
        if long<=Fr(1,6):
            assert power==long
print("area and perimeter hypotheses")
