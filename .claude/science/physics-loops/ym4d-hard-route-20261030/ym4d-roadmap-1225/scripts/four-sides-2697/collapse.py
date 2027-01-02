# Checks the elimination order behind the upper bound Z_0(L^4) <= c_0^(3M-1) * zeta^2.
# Builds the plaquette set P = T_12 + T_34 + private plaquettes and verifies, in reverse order,
# that every private plaquette contains a link that lies in no plaquette still present.
import sys, itertools
def run(L):
    S=list(itertools.product(range(L),repeat=2))
    def add(a,i): 
        b=list(a); b[i]=(b[i]+1)%L; return tuple(b)
    def link(x,mu): return (x,mu)                     # x=(y1,y2,z1,z2)
    def plaq(x,mu,nu):
        s=lambda x,m: tuple((x[j]+(1 if j==m else 0))%L for j in range(4))
        return frozenset([link(x,mu),link(s(x,mu),nu),link(s(x,nu),mu),link(x,nu)])
    # spanning tree of the L x L torus graph: parent[z]=(z',a,base) ; edge from base in direction a
    order=[]; parent={}
    seen={(0,0)}; queue=[(0,0)]
    while queue:
        u=queue.pop(0); order.append(u)
        for a in (0,1):
            for sgn in (1,-1):
                v=list(u); v[a]=(v[a]+sgn)%L; v=tuple(v)
                if v not in seen:
                    seen.add(v); parent[v]=(u,a,u if sgn==1 else v); queue.append(v)
    tree={(parent[v][2],parent[v][1]) for v in parent}
    chords=[(z,a) for z in S for a in (0,1) if (z,a) not in tree]
    T=[plaq((y[0],y[1],0,0),0,1) for y in S]+[plaq((0,0,z[0],z[1]),2,3) for z in S]
    priv=[]                                           # (new link, private plaquette) in order of construction
    for z in order[1:]:
        zp,a,base=parent[z]
        for y in S:
            for i in (0,1):
                priv.append((link(y+z,i), plaq(y+base,i,2+a)))
    for y in order[1:]:
        yp,i,base=parent[y]
        for (z,a) in chords:
            priv.append((link(y+z,2+a), plaq(base+z,i,2+a)))
    M=L**4
    allp=T+[p for _,p in priv]
    assert len(set(allp))==len(allp)==3*M-1, (len(set(allp)),len(allp),3*M-1)
    count={}
    for p in allp:
        assert len(p)==4
        for l in p: count[l]=count.get(l,0)+1
    for l,p in reversed(priv):
        assert l in p and count[l]==1, ("not private",l)
        for q in p: count[q]-=1
    rest={l for l in count if count[l]>0}
    t12={l for p in T[:L*L] for l in p}; t34={l for p in T[L*L:] for l in p}
    assert rest==t12|t34 and not (t12&t34) and len(t12)==len(t34)==2*L*L
    print("L=%d: %d plaquettes = 3M-1, all %d private links eliminated, two disjoint plane tori left"%(L,len(allp),len(priv)))
for L in (2,3,4,6): run(L)
