# Section 1.1 on degenerate tori, S3 gauge theory in d=3 with three different couplings.
import sys, math, itertools
sys.path.insert(0, sys.argv[1])
from grp import *
q,mul,inv,e,ht=S3(); G=range(q)
def wt(b): return [math.exp(-b*(1-ht[u])) for u in G]
def plaq(a,b,c,d): return mul[mul[mul[a][b]][inv[c]]][inv[d]]      # a b c^-1 d^-1
def brute(n,B):
    sites=list(itertools.product(*[range(k) for k in n])); d=len(n)
    L=[(x,m) for x in sites for m in range(d)]; ix={l:i for i,l in enumerate(L)}
    def sh(x,m): y=list(x); y[m]=(y[m]+1)%n[m]; return tuple(y)
    P=[(ix[(x,m)],ix[(sh(x,m),k)],ix[(sh(x,k),m)],ix[(x,k)],wt(B[(m,k)])) for x in sites for m in range(d) for k in range(m+1,d)]
    Z=0.0
    for U in itertools.product(G,repeat=len(L)):
        r=1.0
        for a,b,c,dd,w in P: r*=w[plaq(U[a],U[b],U[c],U[dd])]
        Z+=r
    return Z/q**len(L)
def transfer(n,B,mu):
    # returns matrix of T_mu = P e^{-V/2} K e^{-V/2} on the slice orthogonal to mu
    d=len(n); dirs=[k for k in range(d) if k!=mu]; ns=[n[k] for k in dirs]
    sites=list(itertools.product(*[range(k) for k in ns])); L=[(x,j) for x in sites for j in range(len(dirs))]; ix={l:i for i,l in enumerate(L)}
    def sh(x,j): y=list(x); y[j]=(y[j]+1)%ns[j]; return tuple(y)
    b=lambda i,j: B[(min(i,j),max(i,j))]
    P=[(ix[(x,i)],ix[(sh(x,i),j)],ix[(sh(x,j),i)],ix[(x,j)],wt(b(dirs[i],dirs[j]))) for x in sites for i in range(len(dirs)) for j in range(i+1,len(dirs))]
    conf=list(itertools.product(G,repeat=len(L))); N=len(conf)
    def eV2(U):
        r=1.0
        for a,b1,c,dd,w in P: r*=math.sqrt(w[plaq(U[a],U[b1],U[c],U[dd])])
        return r
    ev=[eV2(U) for U in conf]
    wl=[wt(b(mu,dirs[j])) for (x,j) in L]
    si={x:i for i,x in enumerate(sites)}
    gl=[(si[x],si[sh(x,j)]) for (x,j) in L]
    gs=list(itertools.product(G,repeat=len(sites)))
    T=[[0.0]*N for _ in range(N)]
    for jn,U1 in enumerate(conf):
        for g in gs:
            gU=[mul[mul[g[a]][u]][inv[g[b1]]] for u,(a,b1) in zip(U1,gl)]
            rows=[ [wl[l][mul[inv[gU[l]]][u]] for u in G] for l in range(len(L))]   # w(U gU'^{-1}) , class function
            c=ev[jn]/len(gs)/N
            for i,U in enumerate(conf):
                k=c*ev[i]
                for l,u in enumerate(U): k*=rows[l][u]
                T[i][jn]+=k
    return T
B={(0,1):1.3,(0,2):0.6,(1,2):0.9}
for n in ((1,1,1),(2,1,1)):
    zb=brute(n,B); out=[]
    for mu in range(3):
        if n==(2,1,1) and mu!=0: 
            T=transfer(n,B,mu); out.append(trace(T)); continue
        T=transfer(n,B,mu); out.append(matpow_trace(T,n[mu]) if len(T)<=36 else None)
        ev,_=jacobi(T); print("   n",n,"mu",mu,"min eig",min(ev),"asym",max(abs(T[i][j]-T[j][i]) for i in range(len(T)) for j in range(len(T))))
    print("n",n,"brute",zb,"Tr T_mu^n_mu",out)
