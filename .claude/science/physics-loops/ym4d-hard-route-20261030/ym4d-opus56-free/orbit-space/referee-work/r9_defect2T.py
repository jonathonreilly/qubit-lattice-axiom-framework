# test of the repaired defect version of Theorem 2T: if int Gamma2^sig(h) dnu >= c int|grad h|^2 dnu - K int h^2 dnu for all sig,h then lam(c-lam)<=K , lam=2aE/g0^2
import sys, math, io, contextlib
sys.path.insert(0,'~/ym4d-runs/field-2652/referee-work')
with contextlib.redirect_stdout(io.StringIO()): import r5_thm2T as R
def geneig(A,G): # eigenvalues of A x = m G x
    n=len(A); C=[[0.0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            s=G[i][j]-sum(C[i][k]*C[j][k] for k in range(j)); C[i][j]=math.sqrt(s) if i==j else s/C[j][j]
    def fs(b):
        x=[]
        for i in range(n): x.append((b[i]-sum(C[i][k]*x[k] for k in range(i)))/C[i][i])
        return x
    X=[fs(r) for r in A]; X=[list(c) for c in zip(*X)]; Y=[fs(r) for r in X]; Y=[[.5*(Y[i][j]+Y[j][i]) for j in range(n)] for i in range(n)]
    return sorted(R.jac(Y)[0])
nb=9
for g2,kap in ((2.0,1.0),(1.0,1.5),(4.0,3.0)):
    tau=g2/2; W=[kap*(1-math.cos(x/2))+0.4*math.cos(x) for x in R.th]; E=R.mult([math.exp(-x/2) for x in W]); K=[math.exp(-tau*c) for c in R.cas]; N=R.NM
    T=[[sum(E[a][n]*K[n]*E[n][b] for n in range(N)) for b in range(N)] for a in range(N)]; e,Q=R.jac(T); o=sorted(range(N),key=lambda i:-e[i]); L=e[o[0]]
    phi=[Q[a][o[0]] for a in range(N)]; sg=1 if phi[0]>0 else -1; phi=[sg*x for x in phi]; aE=-math.log(e[o[1]]/L); lam=2*aE/g2; Psi=[sum(E[a][b]*phi[b] for b in range(N)) for a in range(N)]
    bas=[R.ev([1.0*(k==j) for k in range(N)]) for j in range(nb)]; forms=[]
    for i in range(9):
        s=tau*i/8; Ps=R.ev([a*math.exp(-s*c) for a,c in zip(Psi,R.cas)]); Pt=R.ev([a*math.exp(-(tau-s)*c) for a,c in zip(Psi,R.cas)]); nu=[a*b*m/L for a,b,m in zip(Ps[0],Pt[0],R.w)]; lh=R.loghess(Ps)
        G2=[[sum((p[2][i]*r[2][i]+(.5/math.tan(t/2)**2+.5-2*l)*p[1][i]*r[1][i])*m for i,(t,l,m) in enumerate(zip(R.th,lh,nu))) for r in bas] for p in bas]
        F=[[sum(a*b*m for a,b,m in zip(p[1],r[1],nu)) for r in bas] for p in bas]; G=[[sum(a*b*m for a,b,m in zip(p[0],r[0],nu)) for r in bas] for p in bas]; forms.append((G2,F,G))
    out=[]
    for c in (1.1*lam,1.5*lam,2*lam,3*lam):
        Kd=max(-geneig([[a-c*b for a,b in zip(x,y)] for x,y in zip(G2,F)],G)[0] for G2,F,G in forms); out.append("c=%.2f: K=%.4f >= lam(c-lam)=%.4f %s"%(c,Kd,lam*(c-lam),Kd>=lam*(c-lam)-1e-9))
    print("g0^2=%.1f lam=2aE/g0^2=%.4f | "%(g2,lam)+" ; ".join(out))
