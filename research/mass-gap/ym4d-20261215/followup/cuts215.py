"""Exact controls for FC215. No estimate of an actual Wilson gap."""
from fractions import Fraction as F
from itertools import product
from math import prod

# Test every cut of three observed sign times for the symmetric shift
# and the independent redraw through the central sign.
def trial(r):
    signs=(-1,1)
    windows=tuple(product(signs,repeat=3))
    def p(x):
        return prod((1+r*a*b)/2 for a,b in zip(x,x[1:]))/2
    pairs={}
    for u,v in product(windows,repeat=2):
        shift=p(u+(v[-1],)) if u[1:]==v[:-1] else F(0)
        back=p(v+(u[-1],)) if v[1:]==u[:-1] else F(0)
        refresh=2*p(u)*p(v) if u[1]==v[1] else F(0)
        pairs[u,v]=(shift+back+2*refresh)/4
    for u in windows:
        assert sum(pairs[u,v] for v in windows)==p(u)
        assert all(pairs[u,v]==pairs[v,u] for v in windows)
    phi=F(1)
    for bits in product((0,1),repeat=8):
        event=[x for x,b in zip(windows,bits) if b]
        mass=sum(p(u) for u in event)
        if 0<mass<=F(1,2):
            phi=min(phi,sum(pairs[u,v] for u in event for v in windows if v not in event)/mass)
    assert (1-r)/16<=phi<=(1-r)/4
for value in (F(0),F(1,2),F(999,1000)):
    trial(value)

# Limiting directions (6,0), (5,1) have sine squared 1/26.
assert F(1,26) > F(1,6)**2
for w in product((1,2,7),repeat=4):
    assert max(F(sum(w)-v,v) for v in w)>=3
print('FC215 paired windows and influence-clique control passed')

# Exact two-point orbit O={Y,reverse Y} of four successive signs.
for r in (F(0), F(1,2), F(999,1000)):
    table={}
    for y in product((-1,1),repeat=4):
        p=prod((1+r*a*b)/2 for a,b in zip(y,y[1:]))/2
        key=min(y,y[::-1])
        m,c=table.get(key,(0,0))
        table[key]=m+p,c+p*y[1]
    loss=1-sum(c*c/m for m,c in table.values())
    assert loss==(1-r)/2
print('FC215 exact reversal loss passed')
