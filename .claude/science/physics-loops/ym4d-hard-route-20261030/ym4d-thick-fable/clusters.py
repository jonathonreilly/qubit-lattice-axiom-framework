# Row 2150. Exact counts of unions of 2 or 3 unit 3-cubes in Z^4 that meet only at sites or links.
# Integers only. Run: python3 -I -B clusters.py
from itertools import combinations, product
import sys
AX=range(4)
def cube(corner, axes):
    pts=[]
    for bits in product((0,1),repeat=3):
        p=list(corner)
        for b,a in zip(bits,axes): p[a]+=b
        pts.append(tuple(p))
    return frozenset(pts)
def norm(g):
    m=min(g)  # lexicographic minimum as translation anchor
    return frozenset(tuple(x-y for x,y in zip(p,m)) for p in g)
def faces(g):
    out=0
    for p in g:
        for i,j in combinations(AX,2):
            q=list(p); q[i]+=1; r=list(p); r[j]+=1; s=list(p); s[i]+=1; s[j]+=1
            if tuple(q) in g and tuple(r) in g and tuple(s) in g: out+=1
    return out
def ncubes(g):
    out=0
    for p in g:
        for axes in combinations(AX,3):
            if cube(p,axes)<=g: out+=1
    return out
ORI=list(combinations(AX,3))
def touching(c):
    # all cubes sharing at least one site with c, other than c
    res=set()
    for p in c:
        for axes in ORI:
            for bits in product((0,1),repeat=3):
                corner=list(p)
                for b,a in zip(bits,axes): corner[a]-=b
                d=cube(tuple(corner),axes)
                if d!=c: res.add(d)
    return res
base=[cube((0,0,0,0),axes) for axes in ORI]
# sanity: cubes through a site
thru=set()
for axes in ORI:
    for bits in product((0,1),repeat=3):
        corner=[0,0,0,0]
        for b,a in zip(bits,axes): corner[a]-=b
        thru.add(cube(tuple(corner),axes))
print("cubes through a site:",len(thru))
print("cubes touching a cube:",len(touching(base[0])))
pairs={}   # normalised union -> (size, kind)
facepairs=set()
for c1 in base:
    for c2 in touching(c1):
        k=len(c1&c2)
        g=norm(c1|c2)
        if k==4:
            facepairs.add(g); continue
        assert k in (1,2)
        if faces(g)==12 and ncubes(g)==2:
            pairs[g]=k
        else:
            pairs.setdefault(('bad',g),k)
good=[(g,k) for g,k in pairs.items() if not isinstance(g,tuple)]
bad=[g for g in pairs if isinstance(g,tuple)]
print("classes of two cubes sharing a square:",len(facepairs),"rooted",sum(len(g) for g in facepairs))
from collections import Counter
cnt=Counter((len(g),k) for g,k in good)
print("pair classes meeting at site/link with exactly 12 induced faces, by (size, shared sites):",dict(cnt))
print("rooted pair counts by size:",{s:sum(len(g) for g,k in good if len(g)==s) for s in (14,15)})
print("pair classes with extra induced faces or cubes (not used):",len(bad))
if len(sys.argv)>1 and sys.argv[1]=="triples":
    tri=set(); tbad=0
    for c1 in base:
        t1=touching(c1)
        for c2 in t1:
            if len(c1&c2)>2: continue
            for c3 in t1|touching(c2):
                if c3==c1 or c3==c2: continue
                if len(c3&c1)>2 or len(c3&c2)>2: continue
                u=c1|c2|c3
                g=norm(u)
                if g in tri: continue
                if faces(g)==18 and ncubes(g)==3: tri.add(g)
                else: tbad+=1
    c3=Counter(len(g) for g in tri)
    print("triple classes (pairwise at most a link, connected, exactly 18 induced faces, 3 cubes) by size:",dict(sorted(c3.items())))
    print("rooted triple counts by size:",{s:s*n for s,n in sorted(c3.items())})
    print("triple candidates rejected (extra faces/cubes), with repeats:",tbad)
