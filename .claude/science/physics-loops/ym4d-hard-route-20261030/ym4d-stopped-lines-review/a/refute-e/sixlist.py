"""closed words of length 4 and 6 through a complementary link: marks, residues, multiplicities."""
import sys,os
from collections import Counter
from itertools import product
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geom import *
cache={}
def A_(l):
    if l not in cache: cache[l]=arcs(l)
    return cache[l]
def words(l,n):
    """rooted oriented cyclic nonbacktracking words whose first arc is on a plaquette through the complementary link l"""
    starts=[]
    for p in plaqs_at_link(l):
        s=[q for q in plaq_links(*p) if colour(*q) in SEL]
        for q in s:
            for a in A_(q):
                if a[0]==p: starts.append((q,)+a)
    assert len(starts)==12
    res=[]
    for a0 in starts:
        def rec(path):
            if len(path)==n:
                if path[-1][2]==a0[0] and path[-1][1]!=a0[1]: res.append(path)
                return
            for b in A_(path[-1][2]):
                if b[0]!=path[-1][1]: rec(path+[(path[-1][2],)+b])
        rec([a0])
    return res
def mark(p):
    m=set()
    for a in p: m^=set(a[3])
    return frozenset(m)
def residue(m):
    r=set()
    for (x,i) in m: r^={(tuple(c%2 for c in x),i)}
    return frozenset(r)
seen=set()
for x in product(range(2),repeat=4):
    for i in range(4):
        if colour(x,i) in SEL: continue
        l=(tuple(c+4 for c in x),i)
        w4=words(l,4); w6=words(l,6)
        m4=Counter(map(mark,w4)); m6=Counter(map(mark,w6)); r6=Counter(residue(mark(p)) for p in w6)
        z=frozenset()
        nz=[c for r,c in r6.items() if r!=z]
        sig=(len(w4),len(w6),max(m4.values()),len(m4),all(residue(m)==z for m in m4),m6[z],r6[z],max(c for m,c in m6.items() if m!=z),max(nz),bool(set(m4)&set(m6)))
        seen.add(sig)
        # all nonzero 6-marks have nonzero residue
        assert all(residue(m)!=z for m in m6 if m!=z)
        # linear independence of the four perimeters
        ms=[set(m) for m in m4]
        for mask in range(1,16):
            s=set()
            for b in range(4):
                if mask>>b&1: s^=ms[b]
            assert s
print('(#4-words, #6-words, max mult of a 4-mark, #4-marks, 4-marks have zero residue, #6 zero mark, #6 zero residue, max mult nonzero 6-mark, max mult nonzero residue, 4/6 marks intersect):')
print(seen)
