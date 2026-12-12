# Independent exact check of (9): complete U(1) decrement on the (6,3,3,3) torus at p=pi,
# orthogonal convention (1): G = 1/2 log|det S| - log det A_s, S=[[H+DD^T,Q^T],[Q,0]], normalized row.
# In U(1) A_s and D are constant and S'(0)=0, so G''(0) = 1/2 Tr(S0^{-1} S'').
import itertools as it, sys, time
from fractions import Fraction as Fr
from math import factorial
from collections import defaultdict
d=4; P=(6,3,3,3)
sites=list(it.product(*(range(L) for L in P))); sidx={x:i for i,x in enumerate(sites)}
def sh(x,mu,s=1):
    y=list(x); y[mu]=(y[mu]+s)%P[mu]; return tuple(y)
nb=len(sites)*d
bid=lambda x,mu: sidx[x]*d+mu
roots=[x for x in sites if all(c%3==0 for c in x)]
nonroot=[x for x in sites if x not in roots]; gidx={x:i for i,x in enumerate(nonroot)}
w=(5,3,-3,-5,-3,3)
phi1=[0]*nb
for x in sites: phi1[bid(x,1)]=w[x[0]]
# plaquettes
plaq=[]
for x in sites:
    for mu,nu in it.combinations(range(d),2):
        plaq.append(((bid(x,mu),1),(bid(sh(x,mu),nu),1),(bid(sh(x,nu),mu),-1),(bid(x,nu),-1)))
def pval(p,f): return sum(s*f[e] for e,s in p)
# coarse rows: paths
coarse=[]
for j,y in enumerate(roots):
    for mu in range(d):
        paths=[]
        for t in it.product((-1,0,1),repeat=d):
            steps=[(k,s) for k,s in enumerate(t) if s]
            for out in it.permutations(steps):
                wt=24//factorial(len(steps))
                word=list(out)+[(mu,1)]*3+[(k,-s) for k,s in reversed(out)]
                x=y; l=defaultdict(int)
                for k,s in word:
                    if s>0: l[bid(x,k)]+=1; x=sh(x,k)
                    else: x=sh(x,k,-1); l[bid(x,k)]-=1
                assert x==y or True
                l={e:c for e,c in l.items() if c}
                paths.append((wt,l))
        coarse.append((y,mu,paths))
W=1944
nr=len(coarse); n=nb+nr
print("bonds",nb,"rows",nr,"size",n,flush=True)
# flat row times W (integer)
Qw=[defaultdict(int) for _ in range(nr)]
for c,(y,mu,paths) in enumerate(coarse):
    for wt,l in paths:
        for e,co in l.items(): Qw[c][e]+=wt*co
v=[Fr(0)]*nr; lam=[0]*nr
for c,(y,mu,paths) in enumerate(coarse):
    if mu==1:
        sgn=(-1)**(y[0]//3); v[c]=11*sgn; lam[c]=108*sgn
# check the claimed saddle: Q phi1 = v ; H phi1 = Q^T lam ; D^T phi1 = 0
Qphi=[Fr(sum(co*phi1[e] for e,co in Qw[c].items()),W) for c in range(nr)]
print("Q phi1 == v:",Qphi==v)
Hphi=[0]*nb
for p in plaq:
    f=pval(p,phi1)
    for e,s in p: Hphi[e]+=s*f
QTl=[Fr(0)]*nb
for c in range(nr):
    for e,co in Qw[c].items(): QTl[e]+=Fr(co*lam[c],W)
print("H phi1 == Q^T lambda1:",all(Hphi[e]==QTl[e] for e in range(nb)))
div=[0]*len(nonroot)
for x in sites:
    for mu in range(d):
        e=bid(x,mu)
        if x in gidx: div[gidx[x]]-=phi1[e]
        y2=sh(x,mu)
        if y2 in gidx: div[gidx[y2]]+=phi1[e]
print("D^T phi1 == 0:",all(z==0 for z in div),flush=True)
# matrices (rational), scaled by diag(I, W) congruence
S0=defaultdict(Fr); HW=defaultdict(Fr); CUR=defaultdict(Fr); QPP=defaultdict(Fr)
for p in plaq:
    f=pval(p,phi1)
    for e,s in p:
        for g,r in p:
            S0[e,g]+=s*r
            if f: HW[e,g]+=-f*f*s*r
# DD^T
for x in nonroot:
    col={}
    for mu in range(d):
        col[bid(x,mu)]=col.get(bid(x,mu),0)-1        # psi(x+e)-psi(x) on bond (x,mu)
        xm=sh(x,mu,-1); col[bid(xm,mu)]=col.get(bid(xm,mu),0)+1
    for e,a in col.items():
        for g,b in col.items(): S0[e,g]+=a*b
for c in range(nr):
    for e,co in Qw[c].items():
        S0[e,nb+c]+=co; S0[nb+c,e]+=co
# second-order pieces
for c,(y,mu,paths) in enumerate(coarse):
    El=defaultdict(Fr)
    for wt,l in paths:
        for e,co in l.items(): El[e]+=Fr(wt*co,W)
    vbar=sum(Fr(wt,W)*sum(co*phi1[e] for e,co in l.items()) for wt,l in paths)
    assert vbar==v[c]
    EDl=defaultdict(Fr); ED2l=defaultdict(Fr); ED2=Fr(0); EDll=defaultdict(Fr)
    for wt,l in paths:
        Dv=sum(co*phi1[e] for e,co in l.items())-vbar
        if Dv==0: continue
        pw=Fr(wt,W)
        ED2+=pw*Dv*Dv
        for e,co in l.items():
            EDl[e]+=pw*Dv*co; ED2l[e]+=pw*Dv*Dv*co
        if lam[c]:
            for e,a in l.items():
                for g,b in l.items(): EDll[e,g]+=pw*Dv*a*b
    # Q'' = -(E[D^2 l]-E[D^2]El), scaled by W
    for e in set(ED2l)|set(El):
        val=-(ED2l.get(e,0)-ED2*El.get(e,0))*W
        if val: QPP[nb+c,e]+=val; QPP[e,nb+c]+=val
    if lam[c]:
        L=2*lam[c]
        for (e,g),val in EDll.items(): CUR[e,g]+=L*val
        for e,a in EDl.items():
            for g,b in El.items():
                CUR[e,g]-=L*a*b; CUR[g,e]-=L*a*b
print("built; nnz S0",len(S0),"HW",len(HW),"CUR",len(CUR),"QPP",len(QPP),flush=True)

def inverse_mod(Sm,p):
    A=[[0]*n for _ in range(n)]
    for (i,j),val in Sm.items():
        A[i][j]=(val.numerator*pow(val.denominator,-1,p))%p
    inv=[[0]*n for _ in range(n)]
    for i in range(n): inv[i][i]=1
    # Gauss-Jordan on [A|I] with row lists
    rows=[A[i]+inv[i] for i in range(n)]
    for k in range(n):
        piv=next(r for r in range(k,n) if rows[r][k])
        rows[k],rows[piv]=rows[piv],rows[k]
        rk=rows[k]; ivk=pow(rk[k],-1,p)
        rk=[(a*ivk)%p for a in rk]; rows[k]=rk
        nzc=[j for j in range(k,2*n) if rk[j]]
        for r in range(n):
            if r==k: continue
            rr=rows[r]; f=rr[k]
            if f:
                for j in nzc: rr[j]=(rr[j]-f*rk[j])%p
    return [row[n:] for row in rows]
def tr(Xi,M,p):
    s=0
    for (i,j),val in M.items():
        s+=Xi[j][i]*val.numerator*pow(val.denominator,-1,p)
    return s%p
def ratrec(a,m):
    # rational reconstruction
    import math
    r0,r1=m,a%m; s0,s1=0,1
    B=math.isqrt(m//2)
    while r1>B:
        q=r0//r1; r0,r1=r1,r0-q*r1; s0,s1=s1,s0-q*s1
    return Fr(r1,s1)
res={}
for p in (2**61-1,2**89-1):
    t0=time.time()
    Xi=inverse_mod(S0,p)
    tW=tr(Xi,HW,p); tC=tr(Xi,CUR,p); tQ=tr(Xi,QPP,p)
    res[p]=tuple(ratrec(x,p) for x in (tW,tC,tQ))
    print("prime",p,"time",round(time.time()-t0,1),"traces W,CUR,QPP:",res[p],flush=True)
a,b_=res.values()
print("primes agree:",a==b_)
tW,tC,tQ=a
G2=(tW+tC+tQ)/2
bdec=-G2/968
print("G''=",G2," decrement =",bdec," claim (9) 2257249/3633630 ->",bdec==Fr(2257249,3633630))
W4=Fr(34798,455)
print("Wilson half-trace",tW/2," expected -(712/33+22W4/3) =",-(Fr(712,33)+Fr(22,3)*W4), tW/2==-(Fr(712,33)+Fr(22,3)*W4))
print("row+current half-trace",(tC+tQ)/2," current alone",tC/2," Q'' alone",tQ/2)
