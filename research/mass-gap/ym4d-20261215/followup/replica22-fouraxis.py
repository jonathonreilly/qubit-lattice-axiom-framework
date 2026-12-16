#!/usr/bin/env python3
"""Four-axis shell incidence and actual packed bit ratio: finite diagnostics."""
from collections import Counter
from itertools import product, combinations
from fractions import Fraction as F
def shift(x,i,k=1): return tuple(v+(k if j==i else 0) for j,v in enumerate(x))
def boundary(c):
    x,*dirs=c
    return {(y,*[j for j in dirs if j!=i]) for i in dirs for y in (x,shift(x,i))}
def adjacent(p):
    x,*dirs=p
    return {(y,*sorted(dirs+[i])) for i in range(4) if i not in dirs for y in (x,shift(x,i,-1))}
for axes in combinations(range(4),2):
    p=((0,0,0,0),*axes)
    A=adjacent(p); S=set().union(*map(boundary,A))
    assert len(A)==4 and len(S)==21
    B=[]
    for f in sorted(S-{p}):
        old=next(c for c in A if f in boundary(c))
        candidates=[c for c in adjacent(f) if c!=old and c[1:]==old[1:]]
        assert len(candidates)==1
        c=candidates[0]
        assert boundary(c)&S=={f}
        B.append(c)
    assert len(B)==len(set(B))==20
    counts=Counter(f for c in B for f in boundary(c) if f not in S)
    assert Counter(counts.values())=={1:84,4:4}
    assert len(S)+len(counts)==109
    for f,c in zip(sorted(S-{p}),B):
        assert sum(counts[y] for y in boundary(c)-{f})==(5 if f[1:]==axes else 8)
    for n in (10,11):
        mod=lambda obj:(tuple(u%n for u in obj[0]),*obj[1:])
        assert len({mod(obj) for obj in S|set(counts)})==109
        assert len({mod(obj) for obj in A|set(B)})==24
print("AF22 all 6 face orientations, 109-face shell, repeated incidence and weights: pass")

W=[F(6,5)]+[F(9,8)]*4
K=sum(1/w for w in W); J=sum(1/w**3 for w in W)
assert K==F(79,18)
assert F(22,7)/(K*min(W))<F(7,10)
assert F(1,2)-2/K==F(7,158)<F(45,1000)
assert J/(3*K**4)<F(32,10000)
assert F(1,24)-F(32,10000)-F(4,720)>F(32,1000)
assert F(1,24)-F(4,1000)-F(10,720)>F(23,1000)
assert F(2)-F(45,1000)**2/(4*F(32,1000))>F(248,125)
for k in range(6,10):
    assert F(k,2)-k*(k+5)*(F(1,72)+F(16,12*6**4))>2
assert F(26,15)**2>3
assert F(10,4)*(6-3*F(26,15))==2
print("AF22 exact small-component and shell energy thresholds: pass")

# Fixed fields, two packed ij faces with 2 vertical and 2 horizontal slots
# apiece. Other bits interact with both; hard-orientation constraints are
# represented by the final two slots whose fugacity is zero.
z,eta,q=F(1,3),F(2,5),F(1,7)
supports=[{0,1,4,5},{2,3,6,7},{0,2,4,6,8,9},{1,3,5,7,8,9}]
bitratio=[q,1/q,F(1,2),F(2)]
rows={}
for bits in product((0,1),repeat=4):
    wl=set(); weight=F(1)
    for i,b in enumerate(bits):
        if b:
            wl^=supports[i]; weight*=bitratio[i]
    if wl&{8,9}: weight=0
    else: weight*=z**len(wl&set(range(4)))*eta**len(wl&set(range(4,8)))
    rows[bits]=(wl,weight)
Z=sum(w for _,w in rows.values()); r=z*z*eta*eta*q
assert sum(w for wl,w in rows.values() if not (wl&set(range(4))))/Z<=(1+r)**-2
for f in range(4):
    assert sum(w for wl,w in rows.values() if f in wl)/Z>=r/(1+r)
for bits,(wl,w) in rows.items():
    if w:
        for i in (0,1):
            b=tuple(v^(j==i) for j,v in enumerate(bits))
            assert r<=rows[b][1]/w<=1/r
for rest in product((0,1),repeat=2):
    W={bits[:2]:w for bits,(_,w) in rows.items() if bits[2:]==rest}
    assert W[0,0]*W[1,1]==W[0,1]*W[1,0]
print("AF22 exact conditional mixed pressure bound including other hard constraints: pass")
