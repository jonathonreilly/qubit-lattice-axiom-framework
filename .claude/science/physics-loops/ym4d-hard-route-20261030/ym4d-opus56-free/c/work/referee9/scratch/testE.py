# Test E: step (1) of B.9. All flat fields on small tori with values in S_3 or Q_8:
# (i) number of flat fields = |Hom(Z^2,G)| |G|^(V-1); (ii) every flat field is gauge equivalent to a seam field (g0,g1) with g0 g1 = g1 g0;
# (iii) commuting pairs in Q_8 lie in a common cyclic subgroup (as in SU(2), where they lie in a common torus).
import itertools
def S3():
    P=[(0,1,2),(1,2,0),(2,0,1),(1,0,2),(0,2,1),(2,1,0)]
    return [[P.index(tuple(a[b[i]] for i in range(3))) for b in P] for a in P]
def Q8():
    t=[[0,1,2,3],[1,0,3,2],[2,3,0,1],[3,2,1,0]]; s=[[0,0,0,0],[0,1,0,1],[0,1,1,0],[0,0,1,1]]
    return [[2*t[a>>1][b>>1]+((a&1)^(b&1)^s[a>>1][b>>1]) for b in range(8)] for a in range(8)]
def run(name,mul,N0,N1):
    G=range(len(mul)); inv=[mul[g].index(0) for g in G]
    sites=[(i,j) for i in range(N0) for j in range(N1)]
    flat=set()
    # generate flat fields by a depth first search over edges, checking the plaquettes as soon as they are complete
    edges=[(x,m) for x in sites for m in (0,1)]; idx={e:i for i,e in enumerate(edges)}
    pl=[]
    for (i,j) in sites:
        e=[idx[((i,j),0)],idx[(((i+1)%N0,j),1)],idx[((i,(j+1)%N1),0)],idx[((i,j),1)]]; pl.append(e)
    last={}
    for p in pl: last.setdefault(max(p),[]).append(p)
    a=[0]*len(edges); out=[]
    def rec(k):
        if k==len(edges): out.append(tuple(a)); return
        for g in G:
            a[k]=g; ok=True
            for p in last.get(k,[]):
                if mul[mul[a[p[0]]][a[p[1]]]][mul[inv[a[p[2]]]][inv[a[p[3]]]]]!=0: ok=False;break
            if ok: rec(k+1)
        a[k]=0
    rec(0)
    comm=[(g,h) for g in G for h in G if mul[g][h]==mul[h][g]]
    assert len(out)==len(comm)*len(mul)**(len(sites)-1), (len(out),len(comm))
    bad=0
    for f in out:
        # c_x = product of a along the path (0,0)->(i,0)->(i,j) inside the fundamental domain; a'_e = c_x a_e c_{x+mu}^{-1}
        c={(0,0):0}
        for i in range(1,N0): c[(i,0)]=mul[c[(i-1,0)]][f[idx[((i-1,0),0)]]]
        for i in range(N0):
            for j in range(1,N1): c[(i,j)]=mul[c[(i,j-1)]][f[idx[((i,j-1),1)]]]
        g=[None,None]
        for (i,j) in sites:
            for m in (0,1):
                y=((i+1)%N0,j) if m==0 else (i,(j+1)%N1)
                v=mul[mul[c[(i,j)]][f[idx[((i,j),m)]]]][inv[c[y]]]
                seam=(i==N0-1) if m==0 else (j==N1-1)
                if not seam:
                    if v!=0: bad+=1
                else:
                    if g[m] is None: g[m]=v
                    elif g[m]!=v: bad+=1
        if mul[g[0]][g[1]]!=mul[g[1]][g[0]]: bad+=1
    cyc=0
    for (g,h) in comm:
        ok=False
        for r in G:
            sub={0}; x=0
            for _ in range(12): x=mul[x][r]; sub.add(x)
            if g in sub and h in sub: ok=True
        cyc+=not ok
    print(name,(N0,N1),'flat fields',len(out),'commuting pairs',len(comm),'violations of the seam form',bad,'commuting pairs not in a cyclic subgroup',cyc)
run('S3',S3(),2,2); run('Q8',Q8(),2,2); run('S3',S3(),2,3)
