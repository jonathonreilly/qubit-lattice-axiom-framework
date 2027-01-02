# Independent test of the g-dependent items in the proof of Proposition 7.5 (Step 2 (b), (f)), for ALL twists g = (a,b):
#  1. flatness of V^g on the twisted box; commuting tau's; L_0^g diagonal in the colours with the claimed phases
#  2. exact identity  det(H on the complement of ran t) det(L_0^g)^2 = det(t* t) det(Q_V)
#     (H = curl* W curl on the 1-forms that vanish on the comb tree; Q_V = curl* W curl + D D*), W = 1 and W = 1 + al * lap
#  3. |t om|^2 / (|om|^2 s^3) between fixed constants also for g != 0
# Colours decouple because Ad(i), Ad(j), Ad(w_g) are diagonal, so each colour is a U(1)-like problem with signs.
import math, itertools
def logdet_sym(A):
    n=len(A);A=[r[:] for r in A];s=0.0
    for c in range(n):
        p=A[c][c]
        assert p>0,('not positive',c,p)
        s+=math.log(p)
        for r in range(c+1,n):
            f=A[r][c]/p
            if f:
                Ar=A[r];Ac=A[c]
                for k in range(c,n): Ar[k]-=f*Ac[k]
    return s
def matmulT(B,C):   # B^T C for lists of rows (rows = output index)
    n=len(B[0]);m=len(C[0]);R=[[0.0]*m for _ in range(n)]
    for rb,rc in zip(B,C):
        nz=[(j,x) for j,x in enumerate(rc) if x]
        for i,x in enumerate(rb):
            if x:
                Ri=R[i]
                for j,y in nz: Ri[j]+=x*y
    return R
def mm(A,B):
    n=len(A);m=len(B[0]);R=[[0.0]*m for _ in range(n)]
    for i in range(n):
        for k,x in enumerate(A[i]):
            if x:
                Bk=B[k];Ri=R[i]
                for j in range(m): Ri[j]+=x*Bk[j]
    return R
# Ad(q) on (i,j,k)
AD={'1':(1,1,1),'i':(1,-1,-1),'j':(-1,1,-1),'k':(-1,-1,1)}
WG={(0,0):'1',(1,0):'j',(0,1):'i',(1,1):'k'}
def test(dims,g,al):
    sites=list(itertools.product(*[range(d) for d in dims]));idx={s:i for i,s in enumerate(sites)};v=len(sites)
    hol=['i','j',WG[g],'1'];out=[];tnorm=[]
    for c in range(3):
        ph=[AD[h][c] for h in hol]
        def shift(s,mu):
            t=list(s);t[mu]+=1;sg=1
            if t[mu]==dims[mu]: t[mu]=0;sg=ph[mu]
            return tuple(t),sg
        # gradient D (links x sites): (D w)_mu(x) = tau_mu w - w
        links=[(s,mu) for s in sites for mu in range(4)];li={l:i for i,l in enumerate(links)}
        Dm=[[0.0]*v for _ in links]
        for (s,mu),r in li.items():
            t,sg=shift(s,mu);Dm[r][idx[t]]+=sg;Dm[r][idx[s]]-=1
        L0=matmulT(Dm,Dm)
        # curl (plaquettes x links)
        pl=[(s,mu,nu) for s in sites for mu in range(4) for nu in range(mu+1,4)];pi={p:i for i,p in enumerate(pl)}
        d=[[0.0]*len(links) for _ in pl]
        for (s,mu,nu),r in pi.items():
            t,sg=shift(s,mu);d[r][li[(t,nu)]]+=sg;d[r][li[(s,nu)]]-=1
            t,sg=shift(s,nu);d[r][li[(t,mu)]]-=sg;d[r][li[(s,mu)]]+=1
        # flat: d D = 0
        z=0
        for r in range(len(pl)):
            nz=[(j,x) for j,x in enumerate(d[r]) if x]
            for k in range(v): z=max(z,abs(sum(x*Dm[j][k] for j,x in nz)))
        # W = 1 + al * L0 acting on each plaquette type
        if al:
            Wd=[[0.0]*len(links) for _ in pl]
            for (s,mu,nu),r in pi.items():
                for t in sites:
                    x=(1.0 if t==s else 0.0)+al*L0[idx[s]][idx[t]]
                    if x:
                        q=d[pi[(t,mu,nu)]]
                        for j,y in enumerate(q):
                            if y: Wd[r][j]+=x*y
        else: Wd=d
        dWd=matmulT(d,Wd)
        # DD*
        Q=[row[:] for row in dWd]
        for i in range(len(links)):
            nz=[(k,x) for k,x in enumerate(Dm[i]) if x]
            for j in range(len(links)):
                Q[i][j]+=sum(x*Dm[j][k] for k,x in nz)
        # comb tree
        def intree(s,mu):
            if s[mu]==dims[mu]-1: return False
            return all(s[nu]==0 for nu in range(mu+1,4))
        free=[li[(s,mu)] for s in sites for mu in range(4) if not intree(s,mu)]
        assert len(free)==3*v+1
        H=[[dWd[a][b] for b in free] for a in free]
        t=[0.0]*len(free)
        for n_,a in enumerate(free):
            s,mu=links[a]
            if s[mu]==dims[mu]-1: t[n_]=1-ph[mu]
        tt=sum(x*x for x in t)
        Ht=max(abs(sum(H[i][j]*t[j] for j in range(len(free)))) for i in range(len(free)))
        # det(H on complement of t) = det(H + t t^T/|t|^2)
        H2=[[H[i][j]+t[i]*t[j]/tt for j in range(len(free))] for i in range(len(free))]
        lhs=logdet_sym(H2)+2*logdet_sym(L0);rhs=math.log(tt)+logdet_sym(Q)
        # momentum formula for det L0
        k=[[(2*math.pi*j+(math.pi if ph[mu]<0 else 0))/dims[mu] for j in range(dims[mu])] for mu in range(4)]
        lm=sum(math.log(sum(4*math.sin(x/2)**2 for x in q)) for q in itertools.product(*k))
        out.append((abs(lhs-rhs),abs(lm-logdet_sym(L0)),z,Ht));tnorm.append(tt)
    return [max(o[i] for o in out) for i in range(4)],tnorm
for dims in ((2,2,2,2),(2,2,3,2),(2,2,2,3),(2,3,2,2)):
    for g in ((0,0),(1,0),(0,1),(1,1)):
        for al in (0.0,0.3):
            r,t=test(dims,g,al)
            print(dims,'g',g,'al',al,'identity %.1e  det L0 vs momenta %.1e  dD %.0e  Ht %.0e  |t|^2 per colour'%tuple(r),t,flush=True)
