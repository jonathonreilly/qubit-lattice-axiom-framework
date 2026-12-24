# Exact finite algebra for the exchange of axis 1 with time.
# Sector (chi;m), chi=(c1,c2,c3), m=(m1,m2,m3), m1=k23, m2=k13, m3=k12, e_i=k_i4.
from fractions import Fraction as F
from itertools import product
bits=lambda n: list(product((0,1),repeat=n))
sect=[(c,m) for c in bits(3) for m in bits(3)]
def twist_from_sector(X):            # Z^(e;m) = sum_chi (-1)^(chi.e) X[chi,m]
    return {(e,m): sum(((-1)**sum(a*b for a,b in zip(c,e)))*X[(c,m)] for c in bits(3)) for e in bits(3) for m in bits(3)}
def sector_from_twist(Z):
    return {(c,m): sum(((-1)**sum(a*b for a,b in zip(c,e)))*Z[(e,m)] for e in bits(3))/F(8) for c in bits(3) for m in bits(3)}
def swap14(Z):                       # relabel axes 1<->4: k14 fixed, k23 fixed, k12<->k24, k13<->k34
    out={}
    for (e,m),v in Z.items():
        k14,k24,k34=e; k23,k13,k12=m
        out[((k14,k12,k13),(k23,k34,k24))]=v
    return out
# matrix of the crossing on sectors
def crossing(X): return sector_from_twist(swap14(twist_from_sector(X)))
rows={}
for s in sect:
    X={t:F(int(t==s)) for t in sect}
    Y=crossing(X)
    for t in sect:
        if Y[t]!=0: rows.setdefault(t,{})[s]=Y[t]
def kind(c,m):
    if c==m==(0,0,0): return 'neutral'
    if m==(0,0,0): return 'el'
    if c==(0,0,0): return 'mag'
    if c==m: return 'dy'
    return 'mis'
from collections import Counter
print('entries', sorted({v for r in rows.values() for v in r.values()}), 'nonzeros per row', {len(r) for r in rows.values()})
print('neutral row:', Counter((kind(*s),str(v)) for s,v in rows[((0,0,0),(0,0,0))].items()))
for t in sect:
    if kind(*t)=='mis' and t[0][0]==0 and t[1][0]==0:
        print('crossed sector',t, dict(Counter((kind(*s),str(v)) for s,v in rows[t].items())))
