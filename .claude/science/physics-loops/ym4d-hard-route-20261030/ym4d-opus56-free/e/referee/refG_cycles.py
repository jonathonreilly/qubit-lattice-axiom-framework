# independent enumeration of simple cycles on K3xK3 (layer) and K3xK3xK3, with winding parity and geometry
import itertools
def graph(d):
    V=list(itertools.product(range(3),repeat=d)); adj={v:[] for v in V}
    for v in V:
        for i in range(d):
            for s in (1,2):
                w=list(v); w[i]=(w[i]+s)%3; adj[v].append(tuple(w))
    return V,adj
def cycles(d,L):
    V,adj=graph(d); idx={v:i for i,v in enumerate(V)}; out=set()
    def rec(path):
        v=path[-1]
        if len(path)==L:
            if path[0] in adj[v]: 
                out.add(frozenset(frozenset((path[i],path[(i+1)%L])) for i in range(L)))
            return
        for w in adj[v]:
            if idx[w]>idx[path[0]] and w not in path: rec(path+[w])
    for v in V: rec([v])
    return out
def dirs(c,d):
    n=[0]*d
    for e in c:
        a,b=tuple(e); 
        for i in range(d):
            if a[i]!=b[i]: n[i]+=1
    return tuple(n)
def par(c,d): # winding parity = parity of number of links in each direction
    return tuple(k%2 for k in dirs(c,d))
if __name__=="__main__":
    from collections import Counter
    for d in (2,3):
        for L in (3,4,5,6):
            C=cycles(d,L); print("d",d,"L",L,"cycles",len(C),"by winding parity",dict(Counter(par(c,d) for c in C)))
    C6=[c for c in cycles(2,6) if par(c,2)==(0,0)]; print("00 six-cycles by direction counts",Counter(dirs(c,2) for c in C6))
    # chord counts of 3,4,5 cycles in 3d, and of triangle+square edge-disjoint unions
    V,adj=graph(3); E=set(frozenset((v,w)) for v in V for w in adj[v]); print("links",len(E))
    for L in (3,4,5):
        cc=Counter()
        for c in cycles(3,L):
            vs=set().union(*c); cc[sum(1 for e in E if e<=vs and e not in c)]+=1
        print("L",L,"internal off-circuit links:",dict(cc))
    T=list(cycles(3,3)); S=list(cycles(3,4)); mx=Counter(); inc=Counter(); perp=Counter()
    for p in S:
        n=Counter()
        for t in T:
            if t&p: n['shares edge']+=1; continue
            vs=set().union(*t)|set().union(*p); u=t|p
            mx[(len(vs),sum(1 for e in E if e<=vs and e not in u))]+=1
            n['share %d vertices'%len(set().union(*t)&set().union(*p))]+=1
        inc[tuple(sorted(n.items()))]+=1
    print("triangle+square: (vertices, internal extra links):",dict(mx)); print("per square:",dict(inc))
    # pentagons in one plane with the same direction: overlaps
    P=[c for c in cycles(2,5) if dirs(c,2)==(3,2)]; print("pentagons of one direction in a plane",len(P))
    faces=[]
    for x in range(3):
        for y in range(3):
            q=[(x,y),((x+1)%3,y),((x+1)%3,(y+1)%3),(x,(y+1)%3)]
            faces.append(frozenset(frozenset((q[i],q[(i+1)%4])) for i in range(4)))
    fill={}
    for k in range(512):
        b=frozenset()
        for i in range(9):
            if k>>i&1: b=b^faces[i]
        a=bin(k).count('1'); a=min(a,9-a); fill[b]=min(fill.get(b,99),a)
    st=Counter()
    for p in P: st[tuple(sorted(Counter(fill[p^q] for q in P if q!=p).items()))]+=1
    print("areas of differences between a pentagon and the other 17:",dict(st))
    tr=[c for c in cycles(2,3) if dirs(c,2)==(3,0)]
    st=Counter(); 
    for p in P: st[tuple(sorted(fill[p^t] for t in tr))]+=1
    print("areas between a pentagon and the three straight lines:",dict(st))
