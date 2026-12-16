#!/usr/bin/env python3
"""Finite same-lineage checks for CT25. Not an independent proof."""
from collections import defaultdict
from itertools import combinations, product
from math import cos, sin, exp, log, sqrt, pi
import random

rng = random.Random(2501)
n = 4
sites = list(product(range(n), repeat=4))
axes = range(4)
face_types = tuple(combinations(axes, 2))
cube_types = tuple(combinations(axes, 3))
faces = [(x, ab) for x in sites for ab in face_types]
cubes = [(x, abc) for x in sites for abc in cube_types]

def shift(x, a):
    y = list(x)
    y[a] = (y[a] + 1) % n
    return tuple(y)

def cfaces(c):
    x, abc = c
    out = []
    for a in abc:
        ab = tuple(i for i in abc if i != a)
        out.extend([(x, ab), (shift(x, a), ab)])
    return tuple(out)

inc = {c: cfaces(c) for c in cubes}
adj = defaultdict(set)
for fs in inc.values():
    for f in fs:
        adj[f].update(g for g in fs if g != f)
assert max(map(len, adj.values())) <= 24

def comp(root, D):
    todo, seen = [root], {root}
    while todo:
        x = todo.pop()
        for y in adj[x] & D - seen:
            seen.add(y)
            todo.append(y)
    return seen

def radius(S, r):
    F = set(S)
    for _ in range(r):
        F |= set().union(*(adj[f] for f in F))
    return F

def swappable(D, S, F):
    visited = set()
    for f in S & D:
        if f in visited:
            continue
        visited |= comp(f, D & F)
    if any(adj[f] - F for f in visited):
        return set(), False
    return visited, True

def d(e):
    return {c: sum(f in e for f in fs) % 2 for c,fs in inc.items()}

def dlink(bits):
    out = set()
    for x,(a,b) in faces:
        if sum(k in bits for k in ((x,a),(shift(x,a),b),(shift(x,b),a),(x,b))) % 2:
            out.add((x,(a,b)))
    return out

def mul(a,b):
    x,y,z,w = a
    p,q,r,s = b
    return (x*p-y*q-z*r-w*s, x*q+y*p+z*s-w*r,
            x*r-y*s+z*p+w*q, x*s+y*r-z*q+w*p)

def inv(a):
    return a[0], -a[1], -a[2], -a[3]

def make_links(scale, signs):
    out = {}
    for x in sites:
        for a in axes:
            t = scale * (0.2+rng.random())
            k = 1+rng.randrange(3)
            v = [cos(t),0.,0.,0.]
            v[k] = sin(t)
            if (x,a) in signs:
                v = [-q for q in v]
            out[x,a] = tuple(v)
    return out

def trace(u,f):
    x,(a,b) = f
    return mul(mul(mul(u[x,a],u[shift(x,a),b]),inv(u[shift(x,b),a])),inv(u[x,b]))[0]

def logface(rs,e,beta):
    return beta*sum(((-1) if f in e else 1)*abs(t) for f,t in rs.items())

signs1 = {(x,a) for x in sites for a in axes if rng.random()<.18}
signs2 = {(x,a) for x in sites for a in axes if rng.random()<.18}
u = make_links(.025,signs1)
v = make_links(.033,signs2)
ru = {f:trace(u,f) for f in faces}
rv = {f:trace(v,f) for f in faces}
bstar = {f for f in faces if ru[f]<0}
bstar2 = {f for f in faces if rv[f]<0}
assert bstar == dlink(signs1) and bstar2 == dlink(signs2)
w, wp = d(bstar), d(bstar2)
assert not any(w.values()) and w==wp
root = ((0,0,0,0),(0,1))
F = radius({root},3)
near = {root,sorted(adj[root])[0]}
far = next(f for f in faces if f not in near and all(f not in adj[g] for g in near))
e = {f for f in faces if rng.random()<.016}
ep = e ^ near ^ {far}
sel, ok = swappable(e^ep, {root}, F)
assert ok and sel==near
assert (e^sel) ^ (ep^sel) == e^ep
assert swappable((e^sel)^(ep^sel), {root}, F)==(sel,True)

def check_switch(e,ep,sel,z,eta):
    en, epn = e^sel,ep^sel
    c1,c2 = d(e^bstar),d(ep^bstar2)
    c1n,c2n = d(en^bstar),d(epn^bstar2)
    for c in cubes:
        assert sorted((c1[c],c2[c]))==sorted((c1n[c],c2n[c]))
        a = eta if 0 in c[1] else z
        old = a**(c1[c]+c2[c])
        new = a**(c1n[c]+c2n[c])
        assert old==new
        if a==0:
            assert old==1, "hard constraint needs admissible words"
    beta=7.0
    direct = logface(ru,en,beta)+logface(rv,epn,beta)-logface(ru,e,beta)-logface(rv,ep,beta)
    exact = 2*beta*sum((abs(rv[f])-abs(ru[f]))*(-1 if f in e else 1) for f in sel)
    assert abs(direct-exact)<5e-10
    assert abs(exact)<=2*beta*sum(abs(abs(rv[f])-abs(ru[f])) for f in sel)+1e-13

check_switch(e,ep,sel,.37,.021)
# Hard spatial-only and all-hard test from actual closed link coboundaries.
lx=((0,0,0,0),0)
closed = dlink({lx})
ff = next(iter(sorted(closed)))
closure_region=radius(closed,1)
sel2,ok = swappable(closed,{ff},closure_region)
assert ok and sel2==closed
check_switch(set(),closed,sel2,0,0)
check_switch({root},{root}^closed,sel2,0,.08)
# RL21 fixed spatial signs: actual center relifts only of temporal links.
ut=make_links(.024,{k for k in signs1 if k[1]==0})
vt=make_links(.031,{k for k in signs2 if k[1]==0})
ru,rv={f:trace(ut,f) for f in faces},{f:trace(vt,f) for f in faces}
bstar={f for f in faces if ru[f]<0}
bstar2={f for f in faces if rv[f]<0}
assert all(0 in f[1] for f in bstar|bstar2)
assert not any(d(bstar).values()) and not any(d(bstar2).values())
check_switch(set(),{root},{root},0,.13)
print("4D SU(2) signed plaquette/cube incidence, soft/hard and fixed-spatial switch: pass")

# Exact normalized bit toy: incoming exterior at the last site can differ.
# This tests the conditional common minimum algebra, not a Wilson substitute.
words=list(product((0,1),repeat=4))
def toy(a,eta,bound,w):
    raw={}
    for x in words:
        synd=[x[i]^x[i+1]^w[i] for i in range(3)]+[x[-1]^bound]
        raw[x]=exp(sum(ai*(-1 if b else 1) for ai,b in zip(a,x)))*eta**sum(synd)
    z=sum(raw.values())
    if z==0:
        raise ValueError("empty support")
    return {x:v/z for x,v in raw.items()}

def toy_test(a,b,eta,bb1,bb2,w1,w2):
    p,q=toy(a,eta,bb1,w1),toy(b,eta,bb2,w2)
    J={(x,y):p[x]*q[y] for x in words for y in words}
    delta=2*sum(abs(x-y) for x,y in zip(a,b))
    W=w1==w2
    rem,cm,fail,mark=0.,0.,0.,0.
    for (x,y),j in J.items():
        if W and x[0]!=y[0]:
            end=0
            while end<4 and x[end]!=y[end]:
                end+=1
        else:
            end=0
        if not W:
            mark+=(x[0]+y[0])*j
            continue
        if end==4:
            fail+=j
            continue
        xp,yp=y[:end]+x[end:], x[:end]+y[end:]
        jj=J[xp,yp]
        if j>0:
            assert jj>0 and abs(log(jj/j))<=delta+1e-12
        else:
            assert jj==0
        cm+=min(j,jj)*(x[0]-y[0])
        rem+=(j-min(j,jj))*(x[0]-y[0])
        mark+=(x[0]+y[0])*(1-exp(-delta))*j
    assert abs(cm)<4e-15
    P=sum(x[0]*p[x] for x in words)
    Q=sum(x[0]*q[x] for x in words)
    assert abs(P-Q)<=mark+min(fail,P+Q)+1e-12
    return abs(P-Q)

tests=0
for eta in [0.,.0001,.1,1.]:
    for z1,z2 in product((0,1),repeat=2):
        for w1,w2 in [((0,0,0),(0,0,0)),((1,0,1),(1,0,1)),((0,0,0),(0,1,0))]:
            for a,b in [([1.2,2.,1.3,1.1],[1.2,2.,1.3,1.1]),
                        ([1.2,2.,1.3,1.1],[1.3,1.95,1.2,1.1])]:
                toy_test(a,b,eta,z1,z2,w1,w2); tests+=1
print("normalized conditional common-minimum toy:",tests,"soft/hard/mismatch cases pass")

for eps in (1e-8,.02,.5):
    for B in (0.,1e-6,.1,2.):
        for H in (0.,.2,1.):
            for q in (2,4,7):
                v=B*H**q
                val=v/q if v<=eps else eps*(1+log(v/eps))/q
                bound=eps*(1+max(0,log(2/eps)))/q
                assert val<=bound+1e-15
print("exact hard-end integral branch and uniform log envelope: pass")

# Conditional channels can be identical although local physical records differ:
# P normalized positive two-state Markov kernel and true period trace.
for p in [1e-3,1e-6]:
    r_u=p
    q=(p+r_u*(1-p))/(1+r_u)
    h=sqrt((sqrt(p)-sqrt(q))**2+(sqrt(1-p)-sqrt(1-q))**2)
    assert abs((q-p)-p*(1-2*p)/(1+p))<1e-16
    assert abs(q-p)<=2*(sqrt(p)+sqrt(q))*h
    assert .40<h/sqrt(p)<.43
print("identical conditional channels, order-p connected rare-state failure: pass")
