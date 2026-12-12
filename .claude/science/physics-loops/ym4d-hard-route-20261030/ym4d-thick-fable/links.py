# Row 2150. Vertex-link counts in the ray graph (8 signed unit rays, edges = perpendicular pairs), integers/Fractions only.
# Recount of row 2148's two exact table rows and root cycle counts, and the one-vertex sums WITHOUT inducedness.
# Run: python3 -I -B links.py
from fractions import Fraction as Fr
from itertools import combinations
rays=[(a,s) for a in range(4) for s in (1,-1)]
def perp(x,y): return x[0]!=y[0]
adj={x:[y for y in rays if perp(x,y)] for x in rays}
# all simple cycles (as frozenset of edges)
cycles=set()
def ext(path):
    last=path[-1]
    for y in adj[last]:
        if y==path[0] and len(path)>=3:
            cycles.add(frozenset(frozenset((path[i],path[(i+1)%len(path)])) for i in range(len(path))))
        elif y not in path and y>path[0]:
            ext(path+[y])
for x in rays: ext([x])
bylen={}
for c in cycles: bylen[len(c)]=bylen.get(len(c),0)+1
print("simple cycles by length:",dict(sorted(bylen.items())))
def E(x,y): return frozenset((x,y))
def completions(K):
    # number of cycles containing edge set K, by number of new edges
    out={}
    for c in cycles:
        if K<=c: out[len(c)-len(K)]=out.get(len(c)-len(K),0)+1
    return out
b=(0,1)
Kperp=frozenset([E((1,1),b),E(b,(2,1))])
Kopp=frozenset([E((1,1),b),E(b,(1,-1))])
print("two-edge path, perpendicular ends:",dict(sorted(completions(Kperp).items())))
print("two-edge path, opposite ends:",dict(sorted(completions(Kopp).items())))
# worst one-vertex sum over ALL path-forest K (each component a path, at least one with >= 2 edges), no inducedness
alledges=[E(x,y) for x,y in combinations(rays,2) if perp(x,y)]
def is_path_forest(K):
    deg={}
    for e in K:
        for v in e: deg[v]=deg.get(v,0)+1
    if any(d>2 for d in deg.values()): return False
    # no cycle: components = vertices - edges
    par={v:v for v in deg}
    def find(v):
        while par[v]!=v: par[v]=par[par[v]]; v=par[v]
        return v
    for e in K:
        a,b2=tuple(e); ra,rb=find(a),find(b2)
        if ra==rb: return False
        par[ra]=rb
    return True
def onevertex(x):
    # K ranges over proper subsets of cycles that contain a two-edge path; this is every K that has a completion
    seen={}
    worst=(Fr(0),None)
    for c in cycles:
        cl=sorted(c,key=lambda e:sorted(e))
        n=len(cl)
        for mask in range(1,(1<<n)-1):
            K=frozenset(cl[i] for i in range(n) if mask>>i&1)
            if K in seen: continue
            deg={}
            for e in K:
                for v in e: deg[v]=deg.get(v,0)+1
            if max(deg.values())<2: seen[K]=None; continue
            comp=completions(K)
            s=sum(Fr(m)*x**j for j,m in comp.items())
            seen[K]=s
            if s>worst[0]: worst=(s,comp)
    return worst
for x in (Fr(2,7),Fr(3,11),Fr(1,4)):
    w,comp=onevertex(x)
    print("x =",x,"worst one-vertex sum over incomplete K with a two-edge path:",w,"= %.6f"%float(w),"at",dict(sorted(comp.items())))
    root=sum(Fr(m)*x**d for d,m in bylen.items())
    print("   root sum over full cycles:",root,"= %.6f"%float(root))
