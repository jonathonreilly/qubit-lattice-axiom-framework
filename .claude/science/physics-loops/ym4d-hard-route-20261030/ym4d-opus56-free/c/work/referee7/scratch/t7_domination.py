# Sections 6.2-6.5 (algebra): group S3, d=3, Y=Z_2, circle of n=2 sites.
# (1) (6.2): form Q(psi) <= <psi,F psi> as 36x36 matrices on L^2(G^Y), for several choices of the splitting set
# (2) eigenvalues of B on the invariant subspace above rho' are dominated one by one by f_j = 1-eta-gamma(1-kappa_j)
# (3) Lemma 6.2 itself with the exact Q-form (sharper than F)
from fg import *
import sys
G=Grp("S3"); q=6; m=G.m; inv=G.inv; R=range(q); n=2
def run(beta,eps,bp):
    w=G.w(beta); wn=sum(w)/q; w=[x/wn for x in w]
    b=G.w(bp); bn=sum(b)/q; p=[(1-eps)*(q if g==0 else 0)+eps*b[g]/bn for g in R]
    pn=G.power(p,n); r=[x for x in G.hat(pn)]
    kh=G.ker(G.power(w,.5)); k1=G.ker(w)
    S=list(itertools.product(R,repeat=2))      # (U(0),U(1)) of one sheet
    def sheet(g,gp):  # t_{2,(g,g')}: bond 0->1 twisted, bond 1->0 plain
        v=[math.log(w[m[m[g][U1]][m[inv[gp]][inv[U0]]]])+math.log(w[m[U0][inv[U1]]]) for U0,U1 in S]
        return [math.exp(x) for x in v]
    om={}; l0={}; l1={}
    for g in R:
        for gp in R:
            d=sheet(g,gp)
            # T = K^{1/2} e^{-V} K^{1/2}, 36x36
            KH=[[kh[a[0]][c[0]]*kh[a[1]][c[1]] for c in S] for a in S]
            T=[[sum(KH[i][k]*d[k]*KH[k][j] for k in range(36)) for j in range(36)] for i in range(36)]
            ev,V=jacobi(T,vecs=True); v=V[0]; c=sum(sum(KH[i][k]*v[k] for k in range(36)) for i in range(36))
            om[g,gp]=[x if c>0 else -x for x in v]; l0[g,gp]=ev[0]; l1[g,gp]=ev[1]
    lam=l0[0,0]**2
    H=list(itertools.product(R,repeat=2))     # twists h=(g0,g1)
    L=lambda h: l0[h]*l0[h[1],h[0]]/lam
    rho=max(max(l1[h]*l0[h[1],h[0]],l0[h]*l1[h[1],h[0]]) for h in H)/lam
    assert max(L(h) for h in H)<=1+1e-12
    ov=lambda a,b: sum(x*y for x,y in zip(om[a],om[b]))
    O=[[ov(a,b)*ov((a[1],a[0]),(b[1],b[0])) for b in H] for a in H]
    P=[[pn[m[b[0]][inv[a[0]]]]*pn[m[b[1]][inv[a[1]]]]/36 for b in H] for a in H]   # P_0 (a=g,b=Vg)
    N=36; th=(1-rho)/2; rp=(1+rho)/2
    dg=[sum(P[a][c]*(1-O[a][c]) for c in range(N)) for a in range(N)]
    dmin,dmax=min(dg),max(dg)
    w2=max(sum(P[a][c]*P[a][d]*O[c][d] for c in range(N) for d in range(N))-sum(P[a][c]*O[a][c] for c in range(N))**2 for a in range(N))
    # exact form Q(psi)=<psi Om,P' psi Om>+ th^-1 ||Q P' psi Om||^2 ; <..>= int dg over H (mean)
    PO=[[P[a][c]*O[a][c] for c in range(N)] for a in range(N)]
    PPO=[[0.0]*N for _ in range(N)]
    for c in range(N):
        for d in range(N):
            PPO[c][d]=sum(P[a][c]*P[a][d] for a in range(N))*O[c][d]-sum(PO[a][c]*PO[a][d] for a in range(N))
    Q=[[PO[a][c]+PPO[a][c]/th for c in range(N)] for a in range(N)]
    out=[]
    for name,small in (("{1}",lambda a,c:a==c),("all",lambda a,c:True),("one site",lambda a,c: H[a][0]==H[c][0] or H[a][1]==H[c][1])):
        er=max(1-O[a][c] for a in range(N) for c in range(N) if small(a,c)); pr=max(sum(P[a][c] for c in range(N) if not small(a,c)) for a in range(N))
        eta=dmin-2*pr-2*w2/th; gam=1-er-8*dmax/th
        F=[[(1-eta-gam)*(a==c)+gam*P[a][c] for c in range(N)] for a in range(N)]
        gapmin=jacobi([[F[a][c]-Q[a][c] for c in range(N)] for a in range(N)])[-1]
        fj=sorted((1-eta-gam*(1-x*y) for x in r for y in r),reverse=True)
        out.append((name,eta,gam,gapmin,fj))
    print("beta=%g eps=%g: rho=%.4f rho'=%.4f, min Lambda=%.4f, d_min=%.3e d_max=%.3e w^2=%.2e"%(beta,eps,rho,rp,min(L(h) for h in H),dmin,dmax,w2))
    for name,eta,gam,gapmin,fj in out: print("   split set %-9s eta=%.3e gamma=%.4f  min spec(F-Q)=%.2e %s"%(name,eta,gam,gapmin,"ok" if gapmin>-1e-12 else "VIOLATED"))
    # class functions: eigenvalues of Lambda^{1/2} Q Lambda^{1/2} restricted (Lemma 6.2 sharp)
    cl=[0,1,1,1,2,2]; cls=[[g for g in R if G.halftr[g]==h] for h in (1,0,-.5)]
    basis=[(x,y) for x in range(3) for y in range(3)]
    ind=lambda bb:[ (1/math.sqrt(len(cls[bb[0]])*len(cls[bb[1]]))) if (H[a][0] in cls[bb[0]] and H[a][1] in cls[bb[1]]) else 0.0 for a in range(N)]
    Bs=[ind(bb) for bb in basis]; sL=[math.sqrt(L(h)) for h in H]
    QL=[[sum(Bs[i][a]*sL[a]*Q[a][c]*sL[c]*Bs[j][c] for a in range(N) if Bs[i][a] for c in range(N) if Bs[j][c]) for j in range(9)] for i in range(9)]
    qe=jacobi(QL)
    # B on the invariant subspace: spectrum of e^{-V'/2}P'K'e^{-V'/2}/lam on functions constant on orbits
    st=list(itertools.product(R,repeat=6)); ix={s:i for i,s in enumerate(st)}   # g0,g1,U_0(0),U_0(1),U_1(0),U_1(1)
    orb=[-1]*len(st); reps=[]; size=[]
    for i,s in enumerate(st):
        if orb[i]<0:
            o=len(reps); reps.append(s); mm=set()
            for a in R:
                for c in R:
                    ai,ci=inv[a],inv[c]
                    mm.add(ix[(m[m[a][s[0]]][ai],m[m[c][s[1]]][ci],m[m[a][s[2]]][ci],m[m[a][s[3]]][ci],m[m[c][s[4]]][ai],m[m[c][s[5]]][ai])])
            for j in mm: orb[j]=o
            size.append(len(mm))
    no=len(reps)
    sh={(g,gp):sheet(g,gp) for g in R for gp in R}
    dV=[math.sqrt(sh[s[0],s[1]][s[2]*6+s[3]]*sh[s[1],s[0]][s[4]*6+s[5]]) for s in reps]
    kp=G.ker(pn); M=[]
    # reduced kernel on orbits, symmetric normalisation sqrt(size_o/size_o')
    orbA=orb
    for o,s in enumerate(reps):
        row=[0.0]*no; i=0
        k=[kp[s[0]],kp[s[1]],k1[s[2]],k1[s[3]],k1[s[4]],k1[s[5]]]
        for a0 in k[0]:
            for a1 in k[1]:
                x1=a0*a1
                for a2 in k[2]:
                    x2=x1*a2
                    for a3 in k[3]:
                        x3=x2*a3
                        for a4 in k[4]:
                            x4=x3*a4
                            for a5 in k[5]:
                                row[orbA[i]]+=x4*a5; i+=1
        f=dV[o]*math.sqrt(size[o])/lam
        M.append([f*x*dV[j]/math.sqrt(size[j]) for j,x in enumerate(row)])
    # block power iteration
    import operator
    nb=14; random.seed(1)
    X=[[random.gauss(0,1) for _ in range(no)] for _ in range(nb)]
    def ortho(X):
        Y=[]
        for v in X:
            for _ in range(2):
                for y in Y:
                    c=sum(map(operator.mul,v,y)); v=[a-c*e for a,e in zip(v,y)]
            nn=math.sqrt(sum(a*a for a in v)); Y.append([a/nn for a in v])
        return Y
    X=ortho(X); 
    for it in range(40):
        Z=[[sum(map(operator.mul,row,v)) for row in M] for v in X]
        if it==39: break
        X=ortho(Z)
    T=[[sum(map(operator.mul,X[i],Z[j])) for j in range(nb)] for i in range(nb)]
    T=[[.5*(T[i][j]+T[j][i]) for j in range(nb)] for i in range(nb)]
    be=jacobi(T)
    print("   invariant orbits %d; top eigenvalues of B      :"%no," ".join("%.5f"%x for x in be[:11]))
    print("   Lemma 6.2 bound (class functions, exact form) :"," ".join("%.5f"%x for x in qe))
    for name,eta,gam,gapmin,fj in out: print("   f_j, split set %-9s                       :"%name," ".join("%.5f"%x for x in fj))
    good=all(be[i]<=qe[i]+1e-9 for i in range(9) if be[i]>rp) and sum(x>rp for x in be)<=9
    for name,eta,gam,gapmin,fj in out:
        if gam>0: good=good and all(be[i]<=fj[i]+1e-9 for i in range(9) if be[i]>rp)
    print("   domination above rho':",good,flush=True)
run(0.5,0.02,1.0)
run(0.9,0.03,0.5)
