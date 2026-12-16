#!/usr/bin/env python3
"""Finite diagnostics for O19.1–5; not independent proof of the Wilson estimates."""
from itertools import product, combinations
import math
import random

# Conditional arbitrary signs and fields; enumerate exact cube parity.
rng = random.Random(119)
for beta in (0.1, 1, 3, 9):
    q = 1/(1+math.exp(2*beta))
    cap = (1+(1-2*q)**6)/2
    for _ in range(12):
        ps = [1/(1+math.exp(2*beta*rng.uniform(-1,1))) for _ in range(6)]
        probs = [0.,0.]
        for bits in product((0,1),repeat=6):
            probs[sum(bits)%2] += math.prod(p if b else 1-p for b,p in zip(bits,ps))
        assert max(probs) <= cap+1e-13
        assert abs(probs[0]-(1+math.prod(1-2*p for p in ps))/2)<1e-12
print('conditional cube parity maximum checked')

# Actual toroidal cube incidence and greedy face-disjoint family.
ns=(4,4,5,4); V=math.prod(ns)
verts=list(product(*(range(n) for n in ns)))
def step(x,i):
    y=list(x); y[i]=(y[i]+1)%ns[i]; return tuple(y)
faces={}
cubes=[]
for x in verts:
    for axes in combinations(range(4),3):
        bd=set()
        for i in axes:
            f=tuple(j for j in axes if j!=i)
            bd.add((x,f)); bd.add((step(x,i),f))
        assert len(bd)==6
        k=len(cubes); cubes.append(bd)
        for f in bd: faces.setdefault(f,set()).add(k)
assert len(cubes)==4*V and len(faces)==6*V and all(len(v)==4 for v in faces.values())
remaining=set(range(len(cubes))); chosen=[]
while remaining:
    k=min(remaining); chosen.append(k)
    near=set().union(*(faces[f] for f in cubes[k]))
    assert len(near)<=19
    remaining-=near
all_faces=set()
for k in chosen:
    assert not all_faces.intersection(cubes[k]); all_faces.update(cubes[k])
assert 19*len(chosen)>=4*V
print('toroidal disjoint cubes:',len(chosen),'of',4*V)

# Word filling on infinite Z^4: each interchange toggles a square boundary in F2.
def add(x,i,sign):
    y=list(x); y[i]+=sign; return tuple(y)
def edge(x,y): return tuple(sorted((x,y)))
def edges(word):
    x=(0,0,0,0); result=set()
    for i,sgn in word:
        y=add(x,i,sgn); result.symmetric_difference_update([edge(x,y)]); x=y
    assert x==(0,0,0,0)
    return result
for _ in range(20):
    letters=[(rng.randrange(4),rng.choice((-1,1))) for j in range(20)]
    word=letters+[(i,-s) for i,s in letters]; rng.shuffle(word)
    target=edges(word); current=list(word); filled=set(); swaps=0
    for end in range(len(current)-1,0,-1):
        for j in range(end):
            i,si=current[j]; k,sk=current[j+1]
            if i<=k: continue
            x=(0,0,0,0)
            for h,sh in current[:j]: x=add(x,h,sh)
            y=add(x,i,si); z=add(x,k,sk); w=add(y,k,sk)
            filled.symmetric_difference_update((edge(x,y),edge(y,w),edge(x,z),edge(z,w)))
            current[j],current[j+1]=current[j+1],current[j]; swaps+=1
    assert not edges(current)
    assert filled==target and swaps<=len(word)**2
print('finite geometric loop-filling boundary checks passed')

# Exactly enumerate arbitrary independent-bit law and deterministic parity repair.
def H2(x):
    return 0 if x in (0,1) else -x*math.log(x)-(1-x)*math.log1p(-x)
for beta in (0.5,2,5):
    p=[1/(1+math.exp(2*beta*rng.uniform(-1,1))) for _ in range(6)]
    law={bits:math.prod(t if b else 1-t for b,t in zip(bits,p)) for bits in product((0,1),repeat=6)}
    repaired={}; repair_mean=0.
    for bits,w in law.items():
        parity=sum(bits)%2; dest=(bits[0]^parity,)+bits[1:]
        repaired[dest]=repaired.get(dest,0.)+w; repair_mean+=parity*w
    KL=sum(w*math.log(w/law[b]) for b,w in repaired.items())
    good=sum(w for b,w in law.items() if sum(b)%2==0)
    assert -math.log(good)<=KL+1e-12
    assert KL<=2*beta*repair_mean+6*H2(repair_mean/6)+1e-12
print('entropy/data-processing bound checked on finite conditional law')

c=3*math.pi**2/11
alpha=6-3*math.sqrt(3)
assert 3*c>2 and alpha<1 and c>alpha/4
print(f'hypothetical SU(2) one-loop exponent {c:.6f}; spatial exponent {3*c:.6f}; global event threshold 2')
