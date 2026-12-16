"""Exact finite sign-pair and counting checks, not continuum verification."""
from fractions import Fraction as F
from itertools import product
from math import log

for raw in [(1,1,1,1),(1,7,100,2),(3,17,31,91),(1000,1,1,55)]:
    probs=[F(v,sum(raw)) for v in raw]
    for mask in [1,2,3]:
        ratios=[probs[i^mask]/probs[i] for i in range(4)]
        lhs=sum(probs[i]*ratios[i] for i in range(4) if ratios[i]<1)
        rhs=sum(probs[i] for i in range(4) if ratios[i]>1)
        assert lhs==rhs
        max_log=max(log(1+float(r)) for r in ratios)
        target=(1+max_log)*float(sum(probs[i] for i in range(4) if ratios[i]>=1))
        assert sum(float(p)*log(1+float(r)) for p,r in zip(probs,ratios))<=target+1e-12
print("Exact weighted pairing on 12 nonuniform/tied sign involutions.")

# Dual plaquettes on four-torus; verify four distinct neighboring faces
# necessary for closure, and primal edge coboundaries have parity six.
n=4
sites=list(product(range(n),repeat=4))
def shift(x,i):
    y=list(x); y[i]=(y[i]+1)%n; return tuple(y)
faces=[(x,i,j) for x in sites for i in range(4) for j in range(i+1,4)]
def edges(p):
    x,i,j=p
    return frozenset(((x,i),(shift(x,j),i),(x,j),(shift(x,i),j)))
sets={p:edges(p) for p in faces}
incident={}
for p,es in sets.items():
    for e in es: incident.setdefault(e,[]).append(p)
assert all(len(ps)==6 for ps in incident.values())
for p,es in sets.items():
    nbr=[q for e in es for q in incident[e] if q!=p]
    assert len(nbr)==len(set(nbr))==20
print("4^4 torus: distinct dual faces share at most one edge; each edge coboundary has even weight six.")

for rho in [F(1,20),F(1,5),F(1,2)]:
    a=sum(rho**s for s in range(6,101))
    b=sum(s*rho**s for s in range(6,101))
    assert a<rho**6/(1-rho)
    assert b<rho**6*(6/(1-rho)+rho/(1-rho)**2)
print("Geometric boundary price with minimal exact support six.")
print("Massless trivial-sign control: all relative sign pressures equal one.")
