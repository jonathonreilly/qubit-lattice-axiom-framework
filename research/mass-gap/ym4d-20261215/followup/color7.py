"""Deterministic checks for thin-collar sign screening. No continuum claims."""
from itertools import product, combinations
from math import log, pi

# Full 4D torus. The time collar has no temporal wrap internally.
n,j,m=4,12,15
beta=1200
assert 48+4*log(3*pi**3/8)+6*log(beta) < beta/8
assert 6/beta<1/8
assert log(400)+log(2)/6<beta/192
assert j<n*n and j<m
axes=range(4)
space=list(product(range(n),repeat=3))
def shift(x,i):
    y=list(x)
    y[i]=(y[i]+1)%n if i else (y[i]+1+m)%(2*m)-m
    return tuple(y)

def face(c,x,a,b):
    return ((x,a) in c)^((x,b) in c)^((shift(x,b),a) in c)^((shift(x,a),b) in c)

def delta(c):
    return {(x,a,b) for t in range(-m,m) for y in space
            for x in [(t,)+y] for a,b in combinations(axes,2) if face(c,x,a,b)}

def split(faces):
    # Adjacency from common cubes within the collar.
    neigh={f:set() for f in faces}
    for t in range(-j,j+1):
        for y in space:
            x=(t,)+y
            for dirs in combinations(axes,3):
                if 0 in dirs and t==j: continue
                boundary=set()
                for i in dirs:
                    a,b=[z for z in dirs if z!=i]
                    boundary.update([(x,a,b),(shift(x,i),a,b)])
                found=boundary&faces
                assert len(found)%2==0
                for f in found: neigh[f]|=found
    remaining=set(faces)
    while remaining:
        seen={remaining.pop()}
        todo=list(seen)
        while todo:
            f=todo.pop()
            new=neigh[f]-seen
            todo.extend(new)
            seen|=new
        remaining-=seen
        yield seen

def primitive(d):
    e=set()
    for t in range(-j,j):
        for y in space:
            x=(t,)+y
            for i in range(1,4):
                if ((x,0,i) in d)^((x,i) in e): e.add((shift(x,0),i))
    root=(j,0,0,0)
    pot={root:False}
    todo=[root]
    while todo:
        x=todo.pop()
        for i in range(1,4):
            y=shift(x,i)
            value=pot[x]^((x,i) in e)
            if y in pot: assert pot[y]==value
            else:
                pot[y]=value
                todo.append(y)
    assert len(pot)==n**3
    # A nonzero gradient at the top is exercised by this example.
    assert any(pot.values())
    for y in space:
        x=(j,)+y
        for i in range(1,4): e.discard((x,i))
        if pot[x]: e.add(((j-1,)+y,0))
    assert delta(e)==d
    assert all(-j<=x[0]<j and (i==0 or x[0]>-j) for x,i in e)
    return e

d=delta({((0,0,0,0),1),((0,0,0,0),0),((j,2,2,2),2)})
d={f for f in d if -j<=f[0][0]<=j and not(f[0][0]==j and f[1]==0)}
pieces=list(split(d))
targets=[c for c in pieces if any(x[0]==0 and a!=0 for x,a,b in c)]
assert len(pieces)==2 and len(targets)==1 and len(targets[0])==10
D=targets[0]
P=primitive(D)
assert all(x[0]!=j for x,a,b in D)
# On each face the unnormalized pair weight is preserved, even for
# arbitrary nonuniform external couplings of either sign.
for i,f in enumerate(sorted(d|{((-2,0,0,0),0,2)})):
    w=(1+(11*i+3)%17,1+(23*i+7)%19)
    for a in range(2):
        b=a^int(f in d)
        k=int(f in D)
        assert w[a]*w[b]==w[a^k]*w[b^k]
print('Collar primitive, winding correction and pair-weight switch passed.')

# Check the extremizer step for every subset of a 4 by 4 torus.
def discord(x):
    return sum(x[k]!=x[(k//4)*4+(k+1)%4] for k in range(16))+sum(
        x[k]!=x[(k+4)%16] for k in range(16))

from functools import lru_cache
discord=lru_cache(None)(discord)
for bits in range(1,2**16-1):
    x=tuple((bits>>k)&1 for k in range(16))
    # Rotate or transpose so row 3 vs row 0 crosses a disagreement.
    for z in [x,tuple(x[(k%4)*4+k//4] for k in range(16))]:
        for r in range(0,16,4):
            a=z[r:]+z[:r]
            if a[:4]!=a[-4:]: break
        if a[:4]!=a[-4:]: break
    assert a[:4]!=a[-4:]
    u=a[:8]+a[4:8]+a[:4]
    v=a[12:]+a[8:12]+a[8:]
    assert sum(u)+sum(v)==2*sum(x)
    assert discord(u)+discord(v)<2*discord(x)
print('Chessboard extremizer step passed for 65534 nonconstant patterns.')
