#!/usr/bin/env python3
"""Exact shell incidence and conditional bit packing diagnostics (finite, not proof)."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

def shift(x,i,k=1):
    return tuple(v+(k if j==i else 0) for j,v in enumerate(x))

def boundary(p):
    x,i,j=p
    return {(x,i),(x,j),(shift(x,i),j),(shift(x,j),i)}

def adjacent(e):
    x,i=e
    return {(y,*sorted([i,j])) for j in range(3) if j!=i
            for y in [x,shift(x,j,-1)]}

e=((0,0,0),0)
A=adjacent(e)
E=set().union(*map(boundary,A))
assert len(A)==4 and len(E)==13
assert Counter(Counter(f for p in A for f in boundary(p)).values())=={1:12,4:1}
B=[]
for f in sorted(E-{e}):
    x,i=f
    candidates=[p for p in adjacent(f)-A if boundary(p)&E=={f}]
    if i==0:
        j=1 if x[1] else 2
        candidates=[p for p in candidates if p[2]==j]
    assert len(candidates)==1
    B+=candidates
assert len(B)==len(set(B))==12
counts=Counter(y for p in B for y in boundary(p) if y not in E)
assert Counter(counts.values())=={1:28,4:2}
assert set(counts)==set().union(*map(boundary,B))-E
for f,p in zip(sorted(E-{e}),B):
    recip_sum=2+sum(counts[g] for g in boundary(p)-{f})
    assert recip_sum==(5 if f[1]==0 else 8)
assert len(E)+len(counts)+2*(len(A)+len(B))==75
# n>=8 periodic embedding does not alias any relevant coordinate cells.
for n in (8,9):
    mod=lambda obj:(tuple(u%n for u in obj[0]),*obj[1:])
    assert len({mod(obj) for obj in E|set(counts)})==43
    assert len({mod(obj) for obj in A|set(B)})==16
print("RP22 shell incidence, 75 distinct faces and allocation weights: pass")

W=[F(1),F(1),F(6,5),F(9,8),F(9,8)]
K=sum(1/w for w in W)
J=sum(1/w**3 for w in W)
assert K==F(83,18) and J<4
assert (F(22,7))/K<F(7,10)
assert 1/F(2)-2/K==F(11,166)<F(67,1000)
assert J/(3*K**4)<F(3,1000)
assert F(1,24)-F(3,1000)-F(4,720)>F(33,1000)
assert F(1,24)-F(3,1000)-F(10,720)>F(24,1000)
assert F(2)-F(67,1000)**2/(4*F(33,1000))>F(393,200)
assert 4*F(24,1000)>F(67,1000)
assert F(708,1000)**2>F(1,2)
assert F(97,100)**2<F(17,18)
assert F(4,3)*(1-F(708,1000))-F(1,18)/F(97,100)>F(33,100)
assert 6*F(33,100)>F(393,200) and 8*F(1,4)>F(393,200)
for t,target in ((F(2,5),1),(F(3,10),F(1,2))):
    assert 15*(t*t/2-t**4/24)>target
print("RP22 exact square-completion rho, angle controls and size thresholds: pass")

# A small exact correlated bit law, two packed bits with four disjoint cube
# neighborhoods; three additional bits create interactions across them.
# Raw bit factor ratios in [q,1/q]; q plays the role exp(-2 beta).
support=[set(range(4)),set(range(4,8)),{0,2,4,6},{1,3,5,7},{0,1,4,5}]
q=F(1,7)
bitrat=[q,1/q,F(2),F(1,3),F(1)]
for eta in (F(1,5),F(3,4),F(1)):
    r=q*eta**4
    rows={}
    for bits in product((0,1),repeat=5):
        word=set()
        raw=F(1)
        for i,b in enumerate(bits):
            if b:
                word^=support[i]
                raw*=bitrat[i]
        weight=raw*eta**len(word)
        rows[bits]=(word,weight)
    Z=sum(w for _,w in rows.values())
    for f in range(8):
        assert sum(w for word,w in rows.values() if f in word)/Z>=r/(1+r)
    for bits,(word,w) in rows.items():
        for i in range(5):
            toggled=tuple(1-b if j==i else b for j,b in enumerate(bits))
            assert r<=rows[toggled][1]/w<=1/r
    for rest in product((0,1),repeat=3):
        block={b[:2]:rows[b] for b in rows if b[2:]==rest}
        weights={x:w for x,(ww,w) in block.items()}
        assert weights[0,0]*weights[1,1]==weights[0,1]*weights[1,0]
        assert sum(w for ww,w in block.values() if not ww)/sum(weights.values())<=(1+r)**-2
    assert sum(w for word,w in rows.values() if not word)/Z<=(1+r)**-2
print("RP22 exact conditional disjoint-bit factorization, involution and raw pressure: pass")
