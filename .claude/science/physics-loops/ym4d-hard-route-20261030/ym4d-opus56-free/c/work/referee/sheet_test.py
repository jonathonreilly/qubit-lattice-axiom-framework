# exact check of (3.1), Lemma 3.2 and Lemma 3.5 on finite non-abelian groups
import sys, math, itertools, random
sys.path.insert(0, sys.argv[1])
from grp import *
def run(name,beta,a=1):
    n0,mul,inv,e,ht=(Q8() if name=='Q8' else S3())
    w=[math.exp(-beta*(1-ht[u])) for u in range(n0)]
    # w^{1/2}-kernel on one site: matrix square root of convolution (via group algebra eigen-decomp by jacobi)
    K1=[[w[mul[u][inv[v]]]/n0 for v in range(n0)] for u in range(n0)]
    ev,V=jacobi(K1)
    assert min(ev)>-1e-14,(name,min(ev))
    H1=[[sum(math.sqrt(max(ev[k],0))*V[k][i]*V[k][j] for k in range(n0)) for j in range(n0)] for i in range(n0)]
    G=range(n0)
    def bond(g,u1,gp,u0):  # half trace of g u1 gp^{-1} u0^{-1}
        return ht[mul[mul[mul[g][u1]][inv[gp]]][inv[u0]]]
    def tmat(n,h):
        conf=list(itertools.product(G,repeat=n))
        g,gp=h
        ew=[]
        for U in conf:
            E=0
            for t in range(n):
                u0=U[t]; u1=U[(t+1)%n]
                E+=beta*(1-(bond(g,u1,gp,u0) if t==0 else bond(e,u1,e,u0)))
            ew.append(math.exp(-E))
        N=len(conf)
        # K^{1/2} on n sites
        def H(U,Vv):
            r=1.0
            for x,y in zip(U,Vv): r*=H1[x][y]
            return r
        HM=[[H(U,Vv) for Vv in conf] for U in conf]
        T=[[0.0]*N for _ in range(N)]
        A=[[HM[i][k]*ew[k] for k in range(N)] for i in range(N)]
        return conf,matmul(A,HM)
    def rot(conf,h,I=None,vv=None):
        # (R psi)(U)=psi(g^-1 U g'), then R_I(v): (R_I(v) psi)(U)=psi(v^-1 U_x, x in I)
        idx={U:i for i,U in enumerate(conf)}
        g,gp=h; out=[]
        for U in conf:
            W=[]
            for x,u in enumerate(U):
                z=u
                if I is not None and x in I: z=mul[inv[vv]][z]
                W.append(mul[mul[inv[g]][z]][gp])
            out.append(idx[tuple(W)])
        return out      # (R psi)(U_i)=psi(U_{out[i]})
    def trR(M,perm): # Tr(M R): sum_i sum_j M[i][j] R[j][i], R[j][i]=1 if perm[j]==i
        return sum(M[perm[j]][j] for j in range(len(perm)))
    e0=(e,e)
    t={}
    for n in (1,2): t[n]=tmat(n,e0)
    random.seed(1)
    hs=[(random.choice(G),random.choice(G)) for _ in range(6)]
    # (3.1): Tr t_{n,h}^L = Tr(t_L^n R(h))
    err=0
    for h in hs:
        for n in (1,2):
            _,tn=tmat(n,h)
            for L in (1,2):
                conf,tL=t[L]
                P=tL
                for _ in range(n-1): P=matmul(P,tL)
                lhs=matpow_trace(tn,L); rhs=trR(P,rot(conf,h))
                err=max(err,abs(lhs-rhs)/abs(rhs))
    print(name,beta,"(3.1) max rel err",err)
    # Lemma 3.5 identity: Tr(t_{n,h}^a t_{n,vh}^a)=Tr(t_{2a}^n R_I(v)R(h)), a=1
    err=0
    conf,t2=t[2]
    for n in (1,2):
        P=t2
        for _ in range(n-1): P=matmul(P,t2)
        for h in hs[:4]:
            for v in [random.choice(G) for _ in range(3)]:
                _,A=tmat(n,h); _,B=tmat(n,(mul[v][h[0]],h[1]))
                lhs=trace(matmul(A,B)); rhs=trR(P,rot(conf,h,I={0},vv=v))
                err=max(err,abs(lhs-rhs)/abs(rhs))
    print(name,beta,"Lemma 3.5 torus identity max rel err",err)
run('S3',0.7); run('S3',2.0); run('Q8',1.0)
