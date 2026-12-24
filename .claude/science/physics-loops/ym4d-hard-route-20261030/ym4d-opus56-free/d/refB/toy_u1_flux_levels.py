# U(1) analogue, w=6, v=2,E=2: several leading eigenvalues of X in the sector n0+n1=0, transverse winding 0,
# compared with (4.8): 1-X_a  vs  1-c_a^{2w}(1-eps w E s_w)
import sys,time
from math import *
import toy_u1_first_order as F
from toy_u1_sheet import I
def levels(w,beta,eps,km,amax,lev,its):
    ks=F.configs(w,km); N=amax+4*w*km+5; c=F.ratios(1/eps,N)
    st=[]
    for k0 in ks:
        for k1 in ks:
            for a in range(-amax,amax+1):
                n=[a]
                for u in range(1,w): n.append(n[-1]+k1[u]-k0[u])
                st.append((tuple(n),k0,k1))
    ix={t:i for i,t in enumerate(st)}
    Ik=[I(k,beta) for k in range(km+1)]; sq=[]
    for n,k0,k1 in st:
        p=1.0
        for u in range(w): p*=c[abs(n[u])]**2*Ik[abs(k0[u])]*Ik[abs(k1[u])]
        sq.append(sqrt(p))
    tr=[]
    for e in (0,1):
        for u in range(w):
            t=[]
            for j in range(-2*km,2*km+1):
                src=[];dst=[]
                for i,(n,k0,k1) in enumerate(st):
                    k=list(k1 if e else k0); k[(u+1)%w]+=j; k[u]-=j
                    if abs(k[u])>km or abs(k[(u+1)%w])>km: continue
                    nn=list(n); nn[u]+=(-j if e else j)
                    q=ix.get((tuple(nn),k0 if e else tuple(k),tuple(k) if e else k1))
                    if q is not None: src.append(i);dst.append(q)
                if src: t.append((I(j,beta/2),src,dst))
            tr.append(t)
    def ap(v,seq):
        for t in seq:
            o=[0.0]*len(v)
            for Ij,src,dst in t:
                for i,q in zip(src,dst): o[q]+=Ij*v[i]
            v=o
        return v
    def X(v):
        v=[a*b for a,b in zip(v,sq)]; v=ap(ap(v,tr),tr[::-1]); return [a*b for a,b in zip(v,sq)]
    zero=tuple([0]*w); V=[]
    for a in range(-lev,lev+1):
        v=[0.0]*len(st); v[ix[(tuple([a]*w),zero,zero)]]=1.0; V.append(v)
    def orth(V):
        O=[]
        for v in V:
            for o in O:
                s=sum(a*b for a,b in zip(o,v)); v=[b-s*a for a,b in zip(o,v)]
            nn=sqrt(sum(a*a for a in v)); O.append([a/nn for a in v])
        return O
    for it in range(its): V=orth([X(v) for v in V])
    XV=[X(v) for v in V]
    M=[[sum(a*b for a,b in zip(V[i],XV[j])) for j in range(len(V))] for i in range(len(V))]
    n=len(M)
    for sweep in range(60):
        if sum(M[i][j]**2 for i in range(n) for j in range(n) if i!=j)<1e-28: break
        for p in range(n):
            for q in range(p+1,n):
                if abs(M[p][q])<1e-18: continue
                th=0.5*atan2(2*M[p][q],M[q][q]-M[p][p]); cs,sn=cos(th),sin(th)
                for k in range(n):
                    a,b=M[k][p],M[k][q]; M[k][p]=cs*a-sn*b; M[k][q]=sn*a+cs*b
                for k in range(n):
                    a,b=M[p][k],M[q][k]; M[p][k]=cs*a-sn*b; M[q][k]=sn*a+cs*b
    return sorted([M[i][i] for i in range(n)],reverse=True),c
w,beta,km=6,0.2,1
sh=F.SheetT(w,beta,km); mu0,_=sh.top([0.0]*w); s0=F.sig(sh,[0.0]*w,0,0.02)
a=[0.0]*w; v=[complex(x) for x in sh.sq]
print("mu1=%.9f s_w=%.5e"%(mu0,s0))
for eps in (0.01,):
    t=time.time(); ev,c=levels(w,beta,eps,km,3,2,6)
    for lv,x in enumerate(ev):
        A=(lv+1)//2; X=x/mu0**2; fl=c[A]**(2*w)
        print("eps=%g flux %d: 1-X=%.6e  1-c^{2w}=%.6e  (X/c^{2w}: 1-..)=%.4e  eps w E s_w=%.4e"%(eps,A,1-X,1-fl,1-X/fl,eps*w*2*s0))
    print("%.0fs"%(time.time()-t))
