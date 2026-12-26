# Section 2.1: T_2 >= 0 for the face model with a non-abelian finite group instead of SU(2). slice: X sites in direction 0 (ring), 1 in direction 1, m sites in direction 3
from fg import *
import sys
def T2(G,X,m,bM,bT):
    q=G.q; sites=[(x,y) for x in range(X) for y in range(m)]; ix={s:i for i,s in enumerate(sites)}; k=len(sites)
    wM=G.w(bM); wT=G.w(bT); st=list(itertools.product(range(q),repeat=k))
    ring=[(ix[((x+1)%X,y)],ix[(x,y)]) for x in range(X) for y in range(m)] if X>1 else []
    en=lambda c: math.prod(wM[G.m[c[a]][G.inv[c[b]]]] for a,b in ring)
    W=[en(c) for c in st]; hv=[math.sqrt(v) for v in W]    # both for the spins Phi (e^{-V_3/2}) and for g
    up=[ix[(x,(y+1)%m)] for (x,y) in sites]
    D=len(st); A=[[0.0]*D for _ in range(D)]; idx={c:i for i,c in enumerate(st)}
    # (gPhi')(y)=g(y)Phi'(y)g(y+1)^-1 ; kernel sum_g W(g) prod w_T( (gPhi')(y) Phi(y)^-1 )
    KT=[[math.prod(wT[G.m[a[i]][G.inv[b[i]]]] for i in range(k)) for b in st] for a in st]
    for jp,ph in enumerate(st):
        acc=[0.0]*D
        for gi,g in enumerate(st):
            rot=idx[tuple(G.m[G.m[g[i]][ph[i]]][G.inv[g[up[i]]]] for i in range(k))]
            acc[rot]+=W[gi]
        for ip in range(D):
            row=KT[ip]; A[ip][jp]=hv[ip]*hv[jp]*sum(a*b for a,b in zip(row,acc) if a)/q**(2*k)
    asym=max(abs(A[i][j]-A[j][i]) for i in range(D) for j in range(D))
    ev=jacobi(A)
    return D,asym/ev[0],ev[0],ev[1]/ev[0],ev[-1]/ev[0]
for name,X,m,bM,bT in [("S3",2,1,1.0,1.5),("S3",2,1,4.0,3.0),("S3",1,2,1.0,2.0),("Q8",2,1,1.0,2.0),("Q8",2,1,5.0,4.0)]:
    print(name,"X=%d n_3=%d beta_M=%g beta_T=%g: dim %d, asymmetry %.1e, top %.4g, mu_1 %.4f, smallest eigenvalue/top %.2e"%((X,m,bM,bT)+T2(Grp(name),X,m,bM,bT)),flush=True)
