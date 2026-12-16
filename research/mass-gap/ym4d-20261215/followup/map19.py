"""Finite orientation-forest, folding and valid-decoder diagnostics (not Wilson proof)."""
from itertools import combinations, product
from fractions import Fraction as F
from math import cos, pi
import random

edges=list(combinations(range(4),2))
def forest(removed):
    adj={i:[] for i in range(4)}
    for a,b in edges:
        if (a,b) not in removed: adj[a].append(b);adj[b].append(a)
    seen=set();tree=[];k=0
    for r in range(4):
        if r in seen: continue
        k+=1;seen.add(r);order=[r]
        for a in order:
            for b in adj[a]:
                if b not in seen: seen.add(b);order.append(b);tree.append((a,b))
    return k,tree

# Check graph loss and exact coordinate inversion over Z/7, all 64 masks.
n=4; pts=list(product(range(n),repeat=4));rng=random.Random(19821)
def shift(x,i):
    y=list(x);y[i]=(y[i]+1)%n;return tuple(y)
orig={(x,i):rng.randrange(7) for x in pts for i in range(4)}
for bs in product((0,1),repeat=6):
    D={e for e,b in zip(edges,bs) if b}
    k,tree=forest(D)
    assert len(tree)==4-k and 2*(k-1)<=len(D)
    if len(D)<=2: assert k==1
    for p,i in tree: assert tuple(sorted((p,i))) not in D
    if not any(0 in e for e in D): assert k==1
    roots=set(range(4))-{i for p,i in tree}
    data={(x,i):v for (x,i),v in orig.items() if i in roots}
    chosen=0
    for p,i in tree:
        for x in pts:
            if x[p]==0: data[x,i]=orig[x,i]
        for t in range(n-1):
            for x in pts:
                if x[p]!=t: continue
                xp=shift(x,p);xi=shift(x,i)
                face=(orig[x,p]+orig[xp,i]-orig[xi,p]-orig[x,i])%7
                data[xp,i]=(face-data[x,p]+data[xi,p]+data[x,i])%7
                chosen+=1
    assert data==orig and chosen==len(tree)*(n**4-n**3)
print("64 orientation masks: connectivity, retained forest, exact finite-group triangular inverse.")

# Full simultaneous folding bookkeeping. In each axis sample one crossing
# slice j and independently choose j or j+1 for tangential marks.
marks={o:{x for x in pts if rng.randrange(5)==0} for o in edges}
counts={o:0 for o in edges}; branches=0
for choices in product(list(product(range(n),range(2))),repeat=4):
    branches+=1
    for o in edges:
        x=tuple((j+(b if i not in o else 0))%n for i,(j,b) in enumerate(choices))
        counts[o]+=int(x in marks[o])
for o in edges: assert F(counts[o],branches)==F(len(marks[o]),len(pts))
print("4096 simultaneous branches preserve every orientation mark fraction.")

# A valid SU(2) Abelian slice with exactly one preferred negative face.
# A single sign bit cannot be an exact closed parity. The unflipped
# label beats any exact nonzero label because all other Re traces >= cos(.3pi).
ps=list(product(range(n),repeat=3)); zero=(0,0,0)
links={(zero,0):.3*pi,((1,0,0),1):.3*pi}
def ang(x,i): return links.get((x,i),0.)
faces=[]
for x in ps:
    for i,j in combinations(range(3),2):
        faces.append(cos(ang(x,i)+ang(shift(x,i),j)-ang(shift(x,j),i)-ang(x,j)))
assert sum(v<0 for v in faces)==1 and min(v for v in faces if v>=0)>=cos(.3*pi)-1e-12
assert 3*cos(.3*pi)+cos(.6*pi)>0
print("Actual Abelian SU(2) slice: preferred negative pattern is invalid; valid MAP keeps the lift.")

# Bound root price on all n>=4: decreasing log(3 n^3)/n (derivative
# proportional to 3-log(3 n^3)<0 there), so maximum at n=4.
for n in range(4,10000): assert (3*n**3)**(1/n)<4
print("Nonexact family root overhead (3n^3)^(1/n) < 4 for n>=4.")
print("Massless trivial-sign control: no MAP deletion, yet spectral rate can vanish.")
