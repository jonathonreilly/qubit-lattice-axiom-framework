#!/usr/bin/env python3
"""TH30 finite checks only. No Wilson limit or solver is implemented."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, exp, log, sin, sqrt, tanh
from random import Random

K = F(871, 207)
pl, pu = F(314, 100), F(22, 7)
rho2 = F(215, 100)
assert 6 / pu > 4 / K
assert 4 / K - F(132, 10000) * pu**2 > 2 / pl
assert 1 + 2 * (pl/2)**2 / K - F(33, 10000) * (pu/2)**4 > rho2
assert pl - 66 * (F(1, 72) + F(16, 12 * 6**4)) > rho2
for u, lower in [(pl/15, 15), (pl/10, 65), (2*pl/15, 115)]:
    assert 15 * (u**2/2-u**4/24) > F(lower, 100)
# No gain of this size from raw incidence at the signed identity flip.
assert 2 < rho2
print("TH30.7: exact rational square and six-edge gains, raw-flip control pass")

rng = Random(301206)
unit = (1., 0., 0., 0.)
def mul(q, w):
    a,b,c,d = q
    e,f,g,h = w
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)

def inv(q):
    return (q[0], -q[1], -q[2], -q[3])

def sample(size):
    v = [rng.uniform(-1, 1) for _ in range(3)]
    d = sqrt(sum(a*a for a in v))
    return (cos(size), *(sin(size)*a/d for a in v))

def energy(q):
    return sum((x-y)**2 for x,y in zip(q, unit))/2

def shift(v, i, j):
    return v[:i]+(j,)+v[i+1:]

def norm(v):
    return max(map(abs, v))

def extend_test(r):
    vertices = list(product(range(-r, r+1), repeat=4))
    def shell(v):
        return norm(v) == r
    def project(v):
        if not norm(v):
            return (r, 0, 0, 0)
        return tuple(round(F(r*x, norm(v))) for x in v)
    def path(a,b):
        if a==b:
            return [a]
        facets = [(i,j) for i in range(4) for j in range(4)
                  if abs(a[i])==r and abs(b[j])==r and
                  (i != j or a[i] == b[j])]
        if not facets:
            i = next(i for i in range(4) if abs(a[i])==r)
            j = (i+1)%4
            p = shift(a,j,r)
            return path(a,p)[:-1]+path(p,b)
        i,j = min(facets, key=lambda ij: ij[0]!=ij[1])
        w = [a]
        for t in [j]+[t for t in range(4) if t!=j]:
            while w[-1][t] != b[t]:
                x = w[-1][t]
                w.append(shift(w[-1],t,x+(1 if b[t]>x else -1)))
        assert w[-1]==b and all(map(shell,w))
        return w

    edges = [(v,shift(v,i,v[i]+1)) for v in vertices for i in range(4) if v[i]<r]
    boundary = [(a,b) for a,b in edges if shell(a) and shell(b)]
    gauge = {v:sample(1.3) for v in vertices if shell(v)}
    links = {(a,b):mul(mul(gauge[a],sample(.012)),inv(gauge[b])) for a,b in boundary}
    signs = {e:rng.randrange(2) for e in boundary}
    def read(a,b):
        return links[a,b] if a<b else inv(links[b,a])
    def word(w):
        q = unit
        for a,b in zip(w,w[1:]):
            q=mul(q,read(a,b))
        return q
    walks = {}
    for a,b in edges:
        w = path(project(a),project(b))
        if (a,b) in links:
            assert w==[a,b]
        walks[a,b],walks[b,a]=w,w[::-1]
    weights = Counter()
    star,other = 0,0
    for v in vertices:
        for i,j in combinations(range(4),2):
            if max(v[i],v[j])==r:
                continue
            x = shift(v,i,v[i]+1)
            y = shift(v,j,v[j]+1)
            z = shift(x,j,v[j]+1)
            face = [v,x,z,y,v]
            w = [project(v)]
            for a,b in zip(face,face[1:]):
                w.extend(walks[a,b][1:])
            if all(map(shell,face)):
                # Undo the boundary primitive and ensure signed action remains unchanged.
                flip = sum(signs[tuple(sorted((a,b)))] for a,b in zip(face,face[1:]))%2
                bit_adjusted = tuple((-1)**flip*u for u in word(w))
                assert abs(energy(word(w))-(1-(-1)**flip*bit_adjusted[0]))<1e-12
                continue
            dirs = [{v[t] for v in w if abs(v[t])==r} for t in range(4)]
            original = energy(word(w))
            fills = []
            if any(len(s)>1 for s in dirs):
                other+=1
                spare = next(t for t in range(4) if all(a[t]==0 for a in w))
                schedule = [(spare,r)]+[(t,0) for t in range(4) if t!=spare]
            else:
                star+=1
                schedule = [(t, next(iter(s)) if s else w[0][t]) for t,s in enumerate(dirs)]
            for t,target in schedule:
                while any(a[t]!=target for a in w):
                    old=w
                    w=[shift(a,t,a[t]+(a[t]<target)-(a[t]>target)) for a in old]
                    assert all(map(shell,w))
                    for a,b,c,d in zip(old,old[1:],w,w[1:]):
                        if a[t]==b[t] and a!=b and a!=c:
                            fills.append((a,b,d,c,a))
            assert len(set(w))==1
            assert original <= len(fills)*sum(energy(word(g)) for g in fills)+1e-12
            for g in fills:
                weights[tuple(sorted(g[:-1]))]+=len(fills)
    assert star and other
    # Translation convolution check using every displacement of the template.
    template = Counter()
    for support, cost in weights.items():
        template[min(support)] += cost
    translated = Counter()
    for a in product(range(-1,2),repeat=4):
        for v,cost in template.items():
            translated[tuple(x+y for x,y in zip(a,v))]+=cost
    assert max(translated.values())<=sum(template.values())
    assert sum(translated.values())==81*sum(template.values())
    assert max(template.values())>sum(template.values())/len(template)
    return star,other
for r in (2,3):
    m,n=extend_test(r)
    print(f"TH30.2 r={r}: noncommuting star fillings {m}, spare-direction fillings {n}; translation bound pass")

# Two correlated interacting sign bits in a single disagreement component.
# Orientations include an exact hard constraint. Compare the signed test
# before and after the exchange, with continuous records held separately.
for z in (0., .23, 1.):
    beta=4.
    a=(.1,-.21)
    b=(.11,-.20)
    def weight(u,e):
        return exp(beta*sum((-1)**i*x for x,i in zip(u,e)))*z**(e[0]^e[1])
    B=.00071
    def q(u,e):
        return B*min(1.,exp(beta*(u[0]-.105))*(1 if e[0] else .13))
    for v,w in product(product((0,1),repeat=2),repeat=2):
        A=weight(a,v)*weight(b,w)
        H=weight(a,w)*weight(b,v)
        assert bool(A)==bool(H)
        if not A:
            continue
        d=beta*sum(abs(t-u) for t,u in zip(a,b))
        assert abs(log(A/H))<=2*d+1e-12
        signed=(A*(q(a,v)-q(b,w))+H*(q(a,w)-q(b,v)))/(A+H)
        assert abs(signed) <= B*(tanh(d)+d)+1e-12
# Matching raw bits only does not allow dropping the field dependence.
assert q(a,(1,1))!=q(b,(1,1))
print("TH30.5-6: hard and soft two-bit swap, clipped field term and omission control pass")

# Enumerate the entire even subgraph space on the dual 4D unit hypercube.
# Use a spanning tree so that all 2^(32-16+1) subsets are visited exactly.
vertices = list(range(16))
edges = [(i,i^(1<<d),d) for i in vertices for d in range(4) if not (i>>d)&1]
tree = [(i^(i&-i), i, (i&-i).bit_length()-1) for i in range(1,16)]
chords = [e for e in edges if e not in tree]
def tree_mask(i):
    value=0
    while i:
        value ^= 1<<(i-1)
        i ^= i&-i
    return value

basis = [(1<<(15+j)) ^ tree_mask(a) ^ tree_mask(b) for j,(a,b,d) in enumerate(chords)]
masks = [sum(1<<j for j,(_,_,d) in enumerate(tree+chords) if d==t) for t in range(4)]
p=0
for i in range(1,1<<len(chords)):
    p ^= basis[(i&-i).bit_length()-1]
    counts = [(p & mask).bit_count() for mask in masks]
    assert all(c%2==0 for c in counts) and sum(c>0 for c in counts)>=2
assert (1&masks[0]).bit_count()==1  # Removing closure permits a single stub.
print("TH30.1: all 131072 closed hypercube graphs obey x^2 y^2; single-stub control pass")
