"""Finite tests of TR28. No Wilson or continuum inference."""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict

# Non-product cut weights. Verify full pair marginal, common anchor,
# conditional autocorrelation, and the direction of the comparison.
laws = [(Q(2, 5), [1, 3, 5, 7], 0), (Q(3, 5), [7, 2, 4, 9], 1)]
pair, recovered, gram = (defaultdict(Q) for _ in range(3))
for weight, counts, t in laws:
    p = [Q(x, sum(counts)) for x in counts]
    for a, b in product(range(4), repeat=2):
        pair[t, a ^ b] += weight*p[a]*p[b]
        for c in range(4):
            recovered[t, (a ^ c) ^ (b ^ c)] += weight*p[a]*p[b]*p[c]
    for c, w, v in product(range(4), repeat=3):
        gram[t, w] += weight*p[c]*p[v ^ c]*p[(v ^ w) ^ c]
assert pair == recovered == gram and sum(gram.values()) == 1
assert all(pair[t, w] <= pair[t, 0] for t, w in pair)
assert sum(x*x for x in [Q(1,4),Q(3,4)]) != Q(1,2)  # independent fair anchors scramble both
print("exact autocorrelation, two cut records:", [str(pair[t,0]) for t in range(2)])
# Pairwise symmetry alone is insufficient. A deterministic nonzero
# offset is symmetric and has a failed triangle for every triple.
assert all(((a ^ b ^ 1) ^ (a ^ c ^ 1) ^ (b ^ c ^ 1)) == 1
           for a,b,c in product(range(4),repeat=3))

# Enumerate simple paths/cycles in the folded dual graph up to n edges.
# Vertices on x=-1,h are distinct terminals for the individual stubs.
n, h = 4, 2
vertices = list(product(range(h), range(n), range(n)))
def neighbors(v):
    x,y,z = v
    if x in (-1,h):
        return
    for s in (-1,1):
        yield (x+s,y,z)
        yield (x,(y+s)%n,z)
        yield (x,y,(z+s)%n)
def fold(v):
    x,y,z = v
    return min(x,n-1-x),y,z
def edge(x,y):
    return frozenset((x,y))
images = defaultdict(set)
for v in product(range(n),repeat=3):
    for i in range(3):
        w = list(v)
        w[i] = (w[i]+1)%n
        w = tuple(w)
        a,b = fold(v),fold(w)
        if a == b:
            b = (-1 if a[0]==0 else h, *a[1:])
        assert b in neighbors(a)
        images[edge(a,b)].add(edge(v,w))
assert max(map(len,images.values())) == 2
assert sum(map(len,images.values())) == 3*n**3
for l,r in images.items():
    for m,s in images.items():
        if any(e & f for e in r for f in s):
            assert l & m
cycles, arcs = [], []
def visit(path, flux):
    a = path[-1]
    if len(path) > n:
        return
    for b in neighbors(a):
        f = flux ^ sum(1<<(k-1) for k in (1,2) if abs(a[k]-b[k])>1)
        if b==path[0] and f:
            cycles.append(len(path))
        elif b[0]==h and path[0][0]==-1:
            arcs.append(len(path))
        elif b not in path and 0<=b[0]<h:
            visit(path+[b], f)
for v in vertices:
    visit([v],0)
    if v[0]==0:
        visit([(-1,*v[1:]),v],0)
assert min(cycles)==n and min(arcs)==h+1
print("folded edges, min winding cycle, min opposite arc:",len(images),min(cycles),min(arcs))
# Massless tensor product. A slow two-state PSD factor cancels in labels.
for m in (2,10,10000):
    p=Q(1,m)
    assert 1-p+p==1 and (1-p)-p==1-2*p
print("symmetric offset and closing-edge controls passed")
