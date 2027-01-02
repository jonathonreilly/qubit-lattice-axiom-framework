# Section B.5 on small coarse lattices, spins in Z_{2m} (rotations about the axis 3 only are used there), s=2.
# For FIXED omega on Gamma: sum over alpha of prod_{k notin S} m_k prod_{k in S}(u_k-m_k) O(Phi omega) O'(Phi omega) must vanish
# whenever S does not connect V-set of O with V-set of O'; and all terms must be >=0; total = prod u_k.
import random, math, cmath, itertools, sys
random.seed(21)
def test(NC,q,trials,posi):
    s=2; L=(s*NC[0],s*NC[1])
    # spins sigma in Z_q (q=4j), alpha in even residues, ell(alpha'-alpha) in [-q/2,q/2) even, eta(1/2)=1/2 -> integer shift
    wt=[math.exp(1.3*math.cos(2*math.pi*a/q)+.4*math.cos(4*math.pi*a/q)) for a in range(q)]
    Qs=[(a,b) for a in range(3) for b in range(3)]
    r=lambda k,z: tuple(((s*k[m]+z[m]) if k[m]%2==0 else (s*(k[m]+1)-z[m]))%L[m] for m in (0,1))
    cells=[(a,b) for a in range(NC[0]) for b in range(NC[1])]
    V=[(s*a,s*b) for a in range(NC[0]) for b in range(NC[1])]; vi={X:i for i,X in enumerate(V)}
    ell=lambda x: (x+q//2)%q-q//2
    def Phi(al,x):
        i,j=x
        if i%2==0 and j%2==0: return al[vi[x]]
        if j%2==0: a=al[vi[(i-1,j)]]; b=al[vi[((i+1)%L[0],j)]]
        else: a=al[vi[(i,j-1)]]; b=al[vi[(i,(j+1)%L[1])]]
        d=ell(b-a); assert d%2==0
        return (a+d//2)%q
    bd=[z for z in Qs if z!=(1,1)]
    ringe=[((0,0),(1,0)),((1,0),(2,0)),((2,0),(2,1)),((2,1),(2,2)),((2,2),(1,2)),((1,2),(0,2)),((0,2),(0,1)),((0,1),(0,0))]
    def cal(o):
        zq=sum(wt[(t-o[(1,0)])%q]*wt[(t-o[(1,2)])%q]*wt[(t-o[(0,1)])%q]*wt[(t-o[(2,1)])%q] for t in range(q))
        return zq*math.sqrt(math.prod(wt[(o[a]-o[b])%q] for a,b in ringe))
    gam=[(i,j) for i in range(L[0]) for j in range(L[1]) if i%2==0 or j%2==0]
    corners=[sorted({r(k,z) for z in ((0,0),(0,2),(2,0),(2,2))}) for k in cells]
    alphas=list(itertools.product(range(0,q,2),repeat=len(V)))
    worst=0; neg=0; totmis=0; nz=0
    for t in range(trials):
        om={x:random.randrange(q) for x in gam}
        cache={}
        us=[]
        for al in alphas:
            row=[]
            for ci,k in enumerate(cells):
                key=(ci,)+tuple(al[vi[X]] for X in corners[ci])
                if key not in cache:
                    cache[key]=cal({z:(Phi(al,r(k,z))+om[r(k,z)])%q for z in bd})
                row.append(cache[key])
            us.append(row)
        m=[min(v for kk,v in cache.items() if kk[0]==ci) for ci in range(len(cells))]
        X0=V[0]; X1=V[-1] if posi=='far' else V[1]
        O=[cmath.exp(2j*math.pi*((al[vi[X0]]+om[X0])%q)/q) for al in alphas]
        # O' : function of the spins on the boundary of one cell containing X1 (depends on its four corners)
        ck=[ci for ci in range(len(cells)) if X0 not in corners[ci]][0]
        tab={}
        def Op(al):
            v=tuple((Phi(al,r(cells[ck],z))+om[r(cells[ck],z)])%q for z in bd)
            return tab.setdefault(v,random.uniform(-1,1))
        Ov=[Op(al) for al in alphas]; Vp=corners[ck]
        for S in itertools.product((0,1),repeat=len(cells)):
            par=list(range(len(V)))
            def fd(a):
                while par[a]!=a: a=par[a]
                return a
            for ci,on in enumerate(S):
                if on:
                    c0=vi[corners[ci][0]]
                    for X in corners[ci][1:]: par[fd(vi[X])]=fd(c0)
            conn=any(fd(vi[X0])==fd(vi[X]) for X in Vp)
            val=0; ab=0
            for a in range(len(alphas)):
                p=1.0
                for ci,on in enumerate(S): p*=(us[a][ci]-m[ci]) if on else m[ci]
                if p<-1e-12: neg+=1
                val+=p*O[a]*Ov[a]; ab+=p
            if not conn and ab>0: worst=max(worst,abs(val)/ab); nz+=1
    print('coarse %s, q=%d, O at one vertex, O\' on one cell: disconnected terms tested %d, max |term|/weight = %.1e, negative weights %d'%(NC,q,nz,worst,neg))
test((4,2),4,4,'far')
test((4,2),6,1,'far')
