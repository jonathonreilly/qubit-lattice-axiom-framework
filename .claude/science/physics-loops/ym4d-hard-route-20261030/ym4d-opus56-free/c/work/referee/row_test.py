# exact check of (6.1): identity between the two readings, direction of the Lieb-Thirring step,
# and of the eigenvalue comparison (6.2)/Lemma 6.2, on a finite non-abelian group. |Y|=1 (sheet joins y to itself), N=2, n=2.
import sys, math, itertools
sys.path.insert(0, sys.argv[1])
from grp import *
def run(name,bL,bM,N=2,n=2,full=True):
    q,mul,inv,e,ht=(Q8() if name=='Q8' else S3())
    G=range(q)
    w=[math.exp(-bM*(1-ht[u])) for u in G]
    p=[math.exp(-bL*(1-ht[u])) for u in G]; m=sum(p)/q; p=[x/m for x in p]     # density w.r.t. normalized counting
    def conv(a,b): return [sum(a[x]*b[mul[inv[x]][u]] for x in G)/q for u in G]
    pn=p
    for _ in range(n-1): pn=conv(pn,p)
    act=lambda a,u,b: mul[mul[a][u]][inv[b]]     # a u b^{-1}
    # ---------- direction 0 : exact Zfrak = Tr_phys (P K e^{-V})^n, n=2, slice (A(x),U(x)), x in Z_N
    confA=list(itertools.product(G,repeat=N)); confU=confA
    def V(A,U): return sum(bM*(1-ht[mul[act(A[x],U[(x+1)%N],A[x])][inv[U[x]]]]) for x in range(N))
    X=[(A,U) for A in confA for U in confU]
    eV={x:math.exp(-V(*x)) for x in X}
    def gauge(g,x):
        A,U=x
        return (tuple(act(g[t],A[t],g[(t+1)%N]) for t in range(N)), tuple(act(g[t],U[t],g[t]) for t in range(N)))
    if full:
        seen=set(); reps=[]
        for x in X:
            if x in seen: continue
            orb={gauge(g,x) for g in confA}; seen|=orb; reps.append((x,len(orb)))
        kern=lambda x,y: math.prod(p[mul[x[0][t]][inv[y[0][t]]]]*w[mul[x[1][t]][inv[y[1][t]]]] for t in range(N))/q**(2*N)
        Z=0.0
        for x,mult in reps:
            # avg over gauge group of kern(x', g x)
            orbg={}
            for g in confA:
                y=gauge(g,x); orbg[y]=orbg.get(y,0)+1.0/len(confA)
            s=0.0
            for y in X:
                a=kern(x,y)
                if a<1e-18: continue
                s+=a*eV[y]*sum(c*kern(y,z) for z,c in orbg.items())
            Z+=mult*s*eV[x]
    # ---------- right side read in direction 0
    def TA(A): # e^{-V(A)} K on U, matrix
        return [[math.exp(-V(A,U))*math.prod(w[mul[U[t]][inv[W[t]]]] for t in range(N))/q**N for W in confU] for U in confU]
    iU={U:i for i,U in enumerate(confU)}
    rhs0=0.0
    for A in confA:
        M=TA(A); P=M
        for _ in range(n-1): P=matmul(P,M)
        for g in confA:
            c=math.prod(pn[mul[act(g[t],A[t],g[(t+1)%N])][inv[A[t]]]] for t in range(N))
            if c<1e-18: continue
            gU=[iU[tuple(act(g[t],U[t],g[t]) for t in range(N))] for U in confU]
            rhs0+=c*sum(P[gU[i]][i] for i in range(len(confU)))
    rhs0/=len(confA)**2
    # ---------- right side read in direction 1: space (g ; U(t), t in Z_n), D(g)=t_{n,(g,g)}
    confT=list(itertools.product(G,repeat=n))
    K1=[[w[mul[u][inv[v]]]/q for v in G] for u in G]; ev,W=jacobi(K1)
    H1=[[sum(math.sqrt(max(ev[k],0))*W[k][i]*W[k][j] for k in G) for j in G] for i in G]
    HM=[[math.prod(H1[a][b] for a,b in zip(U,Z1)) for Z1 in confT] for U in confT]
    def tw(g):
        ew=[]
        for U in confT:
            E=0
            for t in range(n):
                u1=U[(t+1)%n]
                if t==0: u1=act(g,u1,g)
                E+=bM*(1-ht[mul[u1][inv[U[t]]]])
            ew.append(math.exp(-E))
        A=[[HM[i][k]*ew[k] for k in range(len(confT))] for i in range(len(confT))]
        return matmul(A,HM)
    tg=[tw(g) for g in G]
    eigs=[jacobi(tg[g]) for g in G]
    lam=max(eigs[e][0]); d=len(confT)
    # sqrt of D(g)
    sq=[]; Om=[]; ell=[]; rho=0
    for g in G:
        ev,Wv=eigs[g]; ev=[max(x,0)/lam for x in ev]
        sq.append([[sum(math.sqrt(ev[k])*Wv[k][i]*Wv[k][j] for k in range(d)) for j in range(d)] for i in range(d)])
        ell.append(ev[0]); rho=max(rho,ev[1])
        o=Wv[0]
        ho=[sum(HM[i][j]*o[j] for j in range(d)) for i in range(d)]
        if sum(ho)<0: o=[-x for x in o]; ho=[-x for x in ho]
        assert min(ho)>0
        Om.append(o)
    # invariant subspace: orbit basis under g->aga^-1,U->aUa^-1
    S=[(g,U) for g in G for U in confT]; iS={x:i for i,x in enumerate(S)}
    seen=set(); orbs=[]
    for x in S:
        if x in seen: continue
        o=sorted({(act(a,x[0],a),tuple(act(a,u,a) for u in x[1])) for a in G}); seen|=set(o); orbs.append(o)
    m_=len(orbs)
    # B kernel: B((g,U),(g',U')) = sum_{U''} sq[g][U][U''] pn(g g'^-1)/q sq[g'][U''][U']
    iT={U:i for i,U in enumerate(confT)}
    sqsq={}
    for g in G:
        for g2 in G:
            c=pn[mul[g][inv[g2]]]/q
            M=matmul(sq[g],sq[g2]); sqsq[(g,g2)]=[[c*x for x in r] for r in M]
    Bm=[[0.0]*m_ for _ in range(m_)]
    for a,oa in enumerate(orbs):
        g,U=oa[0]
        for b,ob in enumerate(orbs):
            s=sum(sqsq[(g,g2)][iT[U]][iT[U2]] for g2,U2 in ob)
            Bm[a][b]=s*math.sqrt(len(oa)/len(ob))      # orthonormal orbit vectors
    asym=max(abs(Bm[i][j]-Bm[j][i]) for i in range(m_) for j in range(m_))
    evB,_=jacobi(Bm)
    rhs1=lam**N*sum(max(x,0)**N for x in evB)
    print(name,"bL",bL,"bM",bM,"dim inv",m_,"asym",asym)
    print("   right side, direction 0:",rhs0," direction 1:",rhs1," rel diff",abs(rhs0-rhs1)/rhs1)
    if full: print("   exact Z:",Z,"  Z<=rhs:",Z<=rhs1*(1+1e-12),"  1-Z/rhs",1-Z/rhs1)
    # ---------- (6.2)
    Gam=[[sum(x*y for x,y in zip(Om[g],Om[mul[V1][g]])) for V1 in G] for g in G]
    assert min(min(r) for r in Gam)>0
    vg=[sum(pn[V1]/q*(1-Gam[g][V1]) for V1 in G) for g in G]
    ww=0
    for g in G:
        avg=[sum(pn[V1]/q*Om[mul[V1][g]][i] for V1 in G) for i in range(d)]
        c=sum(x*y for x,y in zip(avg,Om[g])); ww=max(ww,math.sqrt(max(sum(x*x for x in avg)-c*c,0)))
    th0=(1-rho)/2; rhop=(1+rho)/2
    best=None
    for Sset in ([e],list(G)):
        eps=max(1-Gam[g][V1] for g in G for V1 in Sset); pS=1-sum(pn[V1]/q for V1 in Sset)
        eta=min(vg)-2*pS-2*ww*ww/th0; gam=1-eps-8*max(vg)/th0
        print("   S size",len(Sset),"rho",round(rho,4),"v_min",min(vg),"v_max",max(vg),"w",ww,"eta",eta,"gamma",gam)
        if gam>0:
            # class functions: characters of the group from diagonalising convolution with pn on class functions
            cls=[]; sn=set()
            for x in G:
                if x in sn: continue
                c=sorted({act(a,x,a) for a in G}); sn|=set(c); cls.append(c)
            C=[[sum(pn[mul[ca[0]][inv[y]]] for y in cb)/q*math.sqrt(len(ca)/len(cb)) for cb in cls] for ca in cls]
            kap,_=jacobi(C)
            f=[1-eta-gam*(1-k) for k in kap]
            top=[x for x in evB if x>rhop]
            print("   eig(B)>rho':",[round(x,8) for x in top]," f_j:",[round(x,8) for x in f]," dominated:",all(x<=y+1e-12 for x,y in zip(top,f)) and len(top)<=len(f))
    # sharper test of (6.2)'s structure: the block form Q(psi) vs exact
run('S3',4.0,0.15); run('S3',8.0,0.15); run('S3',3.0,0.8)
