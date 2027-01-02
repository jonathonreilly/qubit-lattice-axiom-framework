# d=3 theory, Y=Z_2, N=1 (one site in direction 1), n steps in direction 0; finite non-abelian group.
# checks: (i) Tr_phys(P^n T^n) computed in direction 0 == Tr_inv(P' K' e^{-V'}) read in direction 1 [the identity behind (6.1)]
#         (ii) Lieb-Thirring: Zsf <= Tr_phys(P^n T^n);  (iii) covariance, positivity of overlaps; (iv) lower bound of Prop 5.1 before expansion
from fg import *
import sys
def run(name,beta,eps,bp,ns,dir1=True):
    G=Grp(name); q=G.q; m=G.m; inv=G.inv
    w=G.w(beta); wn=sum(w)/q; w=[x/wn for x in w]          # normalized matter weight
    b=G.w(bp); bn=sum(b)/q; p=[(1-eps)*(q if g==0 else 0)+eps*b[g]/bn for g in range(q)]
    pot=lambda g,gp,U: math.exp(-beta*(1-G.halftr[m[m[g][U]][m[inv[gp]][inv[U]]]]))
    st=list(itertools.product(range(q),repeat=4)); ix={s:i for i,s in enumerate(st)}   # (A0,A1,U0,U1)
    def rot(c,s): 
        A0,A1,U0,U1=s; c0,c1=c
        return (m[m[c0][A0]][inv[c0]],m[m[c1][A1]][inv[c1]],m[m[c0][U0]][inv[c1]],m[m[c1][U1]][inv[c0]])
    orb=[-1]*len(st); reps=[]; mem=[]
    cs=list(itertools.product(range(q),repeat=2))
    for i,s in enumerate(st):
        if orb[i]<0:
            o=len(reps); reps.append(s); S={ix[rot(c,s)] for c in cs}
            for j in S: orb[j]=o
            mem.append(S)
    no=len(reps)
    eV=[pot(s[0],s[1],s[2])*pot(s[1],s[0],s[3]) for s in st]
    def mat(kA,kU,diag):  # operator conv(kA) on A's, conv(kU) on U's times e^{-V} (if diag), on functions of orbits
        M=[[0.0]*no for _ in range(no)]
        for o,s in enumerate(reps):
            ra0=[kA[m[s[0]][inv[a]]]/q for a in range(q)]; ra1=[kA[m[s[1]][inv[a]]]/q for a in range(q)]
            ru0=[kU[m[s[2]][inv[a]]]/q for a in range(q)]; ru1=[kU[m[s[3]][inv[a]]]/q for a in range(q)]
            row=M[o]
            for j,t in enumerate(st):
                x=ra0[t[0]]*ra1[t[1]]
                if x: row[orb[j]]+=x*ru0[t[2]]*ru1[t[3]]*(eV[j] if diag else 1.0)
        return M
    def mm(A,B):
        Bt=list(zip(*B)); return [[sum(a*b for a,b in zip(r,c)) for c in Bt] for r in A]
    delta=[q if g==0 else 0 for g in range(q)]
    M=mat(p,w,True); K=mat(delta,w,True); Pm=mat(p,delta,False)
    tr=lambda A: sum(A[i][i] for i in range(len(A)))
    # sheets: t_{1,(g,g')} on L^2(G)
    kh=G.ker(G.power(w,.5))
    om={}; lam={}; minover=9
    for g in range(q):
        for gp in range(q):
            T=[[sum(kh[a][c]*pot(g,gp,c)*kh[c][d] for c in range(q)) for d in range(q)] for a in range(q)]
            ev,V=jacobi(T,vecs=True); v=V[0]
            chk=[sum(kh[a][c]*v[c] for c in range(q)) for a in range(q)]
            sg=1 if sum(chk)>0 else -1; v=[sg*x for x in v]; chk=[sg*x for x in chk]
            assert min(chk)>0                          # K^{1/2} Omega > 0
            om[g,gp]=v; lam[g,gp]=ev[0]
    ov=lambda a,b: sum(x*y for x,y in zip(om[a],om[b]))
    cov=0
    for g in range(q):
        for gp in range(q):
            for c in range(q):
                for cp in range(q):
                    h=(m[m[c][g]][inv[c]],m[m[cp][gp]][inv[cp]])
                    cov=max(cov,max(abs(om[h][m[m[c][U]][inv[cp]]]-om[g,gp][U]) for U in range(q)))
    minover=min(ov(a,b) for a in om for b in om)
    Lam=lambda A: lam[A[0],A[1]]*lam[A[1],A[0]]
    lmin=min(Lam(A) for A in cs); 
    G2=lambda A,B: ov((A[0],A[1]),(B[0],B[1]))*ov((A[1],A[0]),(B[1],B[0]))
    PP=sum(p[m[A[0]][inv[B[0]]]]*p[m[A[1]][inv[B[1]]]]*G2(A,B) for A in cs for B in cs)/q**4
    print("%s beta=%g eps=%g: %d gauge orbits; covariance defect %.1e; smallest overlap %.4f; <Psi,P Psi>=%.6f"%(name,beta,eps,no,cov,minover,PP))
    Mn=M; Kn=K; Pn=Pm; nn=1
    res={}
    for n in range(1,max(ns)+1):
        if n>1: Mn=mm(Mn,M); Kn=mm(Kn,K); Pn=mm(Pn,Pm)
        if n in ns:
            Z=tr(Mn); LT=sum(Pn[i][j]*Kn[j][i] for i in range(no) for j in range(no)); lo=(lmin*PP)**n
            print("   n=%d: lower bound %.8g <= Z = %.8g <= Tr_phys(P^n T^n) = %.8g   %s"%(n,lo,Z,LT,lo<=Z*(1+1e-12) and Z<=LT*(1+1e-12)))
            res[n]=LT
    if dir1:
        n=2
        pn=G.power(p,n); tot=0.0
        # state of the single column: g0,g1,U_l(t) l=0,1 t=0,1 ; bond t=0->1 twisted by g, bond 1->0 plain ; then rotate by A0,A1
        nt=lambda g,gp,U1,U0: math.exp(math.log(w[m[m[g][U1]][m[inv[gp]][inv[U0]]]]))
        R=range(q)
        for A0 in R:
            for A1 in R:
                # factorized over sheets for given g0,g1
                for g0 in R:
                    for g1 in R:
                        f=pn[m[m[g0][A0]][m[inv[g0]][inv[A0]]]]*pn[m[m[g1][A1]][m[inv[g1]][inv[A1]]]]
                        if f==0: continue
                        def sheet(A,Ap,g,gp):
                            s=0.0
                            dg=[pot(A,Ap,U) for U in R]
                            for U0 in R:
                                for U1 in R:
                                    s+=dg[U0]*dg[U1]*w[m[m[g][U1]][m[inv[gp]][inv[U0]]]]*w[m[U0][inv[U1]]]
                            return s/q/q
                        tot+=f*sheet(A0,A1,g0,g1)*sheet(A1,A0,g1,g0)
        tot/=q**4
        print("   n=2: same trace read in direction 1: %.10g ; relative difference %.1e"%(tot,abs(tot-res[2])/tot))
run("S3",0.8,0.05,1.0,(1,2,4,8))
run("S3",2.0,0.30,1.0,(1,2,4,8))
run("Q8",1.0,0.10,1.5,(1,2,4,8))
