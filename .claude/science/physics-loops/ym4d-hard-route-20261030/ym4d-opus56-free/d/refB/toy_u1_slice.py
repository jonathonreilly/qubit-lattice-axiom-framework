# U(1) analogue of the slice operator X=C^{1/2} S C^{1/2} of Section 4.3, d=3, transverse side 2 (v=2,E=2), circle w.
# gauge-invariant flux basis: n0(u), n1(u)=S-n0(u), k0(u), k1(u) with n0(u)-n0(u-1)+k0(u)-k1(u)=0 (Gauss law).
import sys, time
from math import *
from toy_u1_sheet import I, Sheet, sigma
def run(w,beta,eps,kmax,amax,lev=3,its=14):
    y=1/eps
    # c_n = I_n(y)/I_0(y) by recurrence
    N=amax+4*w*kmax+5
    r=0.0; rr={}
    for nu in range(N+200,0,-1):
        r=1.0/(2*nu/y+r); rr[nu-1]=r
    c=[1.0]
    for n in range(1,N): c.append(c[-1]*rr[n-1])
    ks=[]
    def rec(p):
        if len(p)==w:
            if sum(p)==0: ks.append(tuple(p))
            return
        for k in range(-kmax,kmax+1): rec(p+[k])
    rec([])
    states=[]
    for k0 in ks:
        for k1 in ks:
            for a in range(-amax,amax+1):
                n=[a]
                for u in range(1,w): n.append(n[-1]+k1[u]-k0[u])
                states.append((tuple(n),k0,k1))
    idx={s:i for i,s in enumerate(states)}
    Ik=[I(k,beta) for k in range(kmax+1)]
    half=[]
    for n,k0,k1 in states:
        p=1.0
        for u in range(w): p*=c[abs(n[u])]**2*Ik[abs(k0[u])]*Ik[abs(k1[u])]
        half.append(sqrt(p))
    # plaquette (e,u): k_e(u+1)+=j,k_e(u)-=j ; e=0: n0(u)+=j (n1-=j) ; e=1: n1(u)+=j => n0(u)-=j
    trans=[]
    for e in (0,1):
        for u in range(w):
            t=[]
            for j in range(-3,4):
                src=[];dst=[]
                for i,(n,k0,k1) in enumerate(states):
                    k=[list(k0),list(k1)]; nn=list(n)
                    k[e][(u+1)%w]+=j; k[e][u]-=j
                    nn[u]+= j if e==0 else -j
                    q=idx.get((tuple(nn),tuple(k[0]),tuple(k[1])))
                    if q is not None: src.append(i);dst.append(q)
                if src: t.append((I(j,beta),src,dst))
            trans.append(t)
    def X(v):
        v=[a*b for a,b in zip(v,half)]
        for t in trans:
            o=[0.0]*len(v)
            for Ij,src,dst in t:
                for i,q in zip(src,dst): o[q]+=Ij*v[i]
            v=o
        return [a*b for a,b in zip(v,half)]
    # start vectors: flux a at site 0 and -a at site 1, matter in k=0
    zero=tuple([0]*w)
    V=[]
    for a in range(-lev,lev+1):
        v=[0.0]*len(states); v[idx[(tuple([a]*w),zero,zero)]]=1.0; V.append(v)
    def orth(V):
        O=[]
        for v in V:
            for o in O:
                s=sum(a*b for a,b in zip(o,v)); v=[b-s*a for a,b in zip(o,v)]
            nn=sqrt(sum(a*a for a in v)); O.append([a/nn for a in v])
        return O
    for it in range(its):
        V=orth([X(v) for v in V])
    XV=[X(v) for v in V]
    M=[[sum(a*b for a,b in zip(V[i],XV[j])) for j in range(len(V))] for i in range(len(V))]
    # Jacobi
    n=len(M)
    for sweep in range(60):
        off=sum(M[i][j]**2 for i in range(n) for j in range(n) if i!=j)
        if off<1e-28: break
        for p in range(n):
            for q in range(p+1,n):
                if abs(M[p][q])<1e-18: continue
                th=0.5*atan2(2*M[p][q],M[q][q]-M[p][p]); cs,sn=cos(th),sin(th)
                for k in range(n):
                    a,b=M[k][p],M[k][q]; M[k][p]=cs*a-sn*b; M[k][q]=sn*a+cs*b
                for k in range(n):
                    a,b=M[p][k],M[q][k]; M[p][k]=cs*a-sn*b; M[q][k]=sn*a+cs*b
    return len(states),sorted([M[i][i] for i in range(n)],reverse=True),c
if __name__=="__main__":
    w=int(sys.argv[1]); beta=float(sys.argv[2]); kmax=int(sys.argv[3]); amax=int(sys.argv[4])
    epss=[float(x) for x in sys.argv[5:]]
    sh=Sheet(w,beta,3 if w>2 else 5)
    a0=[0.0]*w; mu0,_=sh.top(a0); s0=sigma(sh,a0,0)
    api=[0.0]*w; api[0]=pi; mupi,_=sh.top(api); spi=sigma(sh,api,0)
    print("w=%d beta=%g mu1(0)=%.10f mu1(pi)=%.10f sigma(0)=%.6g sigma(pi)=%.6g"%(w,beta,mu0,mupi,s0,spi))
    for eps in epss:
        t=time.time(); ns,ev,c=run(w,beta,eps,kmax,amax)
        out=[]
        for lv,x in enumerate(ev[:5]):
            a=(lv+1)//2
            flux=c[a]**(2*w)
            X=x/mu0**2
            out.append("a=%d: (1-X)/eps=%.5f pred=%.5f"%(a,(1-X)/eps,(1-flux*(1-eps*w*2*s0))/eps))
        print(" eps=%g states=%d %.0fs  "%(eps,ns,time.time()-t)+" | ".join(out))
