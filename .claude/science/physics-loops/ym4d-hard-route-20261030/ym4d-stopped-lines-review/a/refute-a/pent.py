# number of pentagons at filling area 1 from a given one; minimal extra edges for (1993); counts at (1997)
from itertools import combinations
def E(a,b): return (min(a,b),max(a,b))
V=[(x,y,z) for x in range(3) for y in range(3) for z in range(3)]
def nb(v):
    for d in range(3):
        for s in (1,2):
            w=list(v); w[d]=(w[d]+s)%3; yield tuple(w)
edges=sorted({E(v,w) for v in V for w in nb(v)})
print(len(edges))
def cycles(L):
    out=set()
    for v in V:
        stack=[(v,)]
        while stack:
            p=stack.pop()
            if len(p)==L:
                if v in nb(p[-1]): out.add(frozenset(E(p[i],p[(i+1)%L]) for i in range(L)))
                continue
            for w in nb(p[-1]):
                if w not in p: stack.append(p+(w,))
    return out
C3,C4,C5=cycles(3),cycles(4),cycles(5)
print("cycles",len(C3),len(C4),len(C5))
sq=C4
# pentagon pairs whose sym diff is one plaquette, in same plane
P=[p for p in C5 if all(e[0][2]==0 and e[1][2]==0 for e in p)]
def wind(p):
    c=[0,0,0]
    for e in p:
        d=[i for i in range(3) if e[0][i]!=e[1][i]][0]; c[d]+=1
    return tuple(x%2 for x in c)
Px=[p for p in P if wind(p)==(1,0,0)]
print("plane pentagons",len(P),"winding x",len(Px),"max number with sym diff a plaquette",max(sum(1 for q in Px if (p^q) in sq) for p in Px))
def minextra(a,kmax):
    VA={v for e in a for v in e}
    rest=[e for e in edges if e not in a]
    for k in range(1,kmax+1):
        for X in combinations(rest,k):
            d={}
            for e in X:
                for v in e: d[v]=d.get(v,0)+1
            if all(m!=1 or v in VA for v,m in d.items()): return k
    return kmax+1
t=next(iter(C3)); s=next(iter(C4)); q=next(iter(C5))
print("min extra edges without leaf: triangle",minextra(t,2),"(needs>=3) square",minextra(s,1),"(>=2) pentagon",minextra(q,1),"(>=1)")
# internal off-circuit edges, and T+square unions
def internal(a):
    VA={v for e in a for v in e}
    return sum(1 for e in edges if e not in a and e[0] in VA and e[1] in VA)
print("internal off edges",{len(a):max(internal(x) for x in a_) for a_ in (C3,C4,C5) for a in [next(iter(a_))]})
mx=0;cnt={}
for a in C4:
    share=meet=dis=0
    VA={v for e in a for v in e}
    for l in C3:
        if a&l: share+=1; continue
        if len(VA&{v for e in l for v in e})>0: meet+=1
        else: dis+=1
        mx=max(mx,internal(a|l))
    cnt[(share,meet,dis)]=cnt.get((share,meet,dis),0)+1
print("square: lines sharing edge/meeting/missing",cnt,"max internal off edges for T+square",mx,"(claim<=4)")
# paths of length 2 joining two corners through complement
a=next(iter(C4)); VA={v for e in a for v in e}
n=0
for w in V:
    ns=[v for v in nb(w) if v in VA and E(v,w) not in a]
    n+=len(ns)*(len(ns)-1)//2
print("2-paths between corners off the square",n)
