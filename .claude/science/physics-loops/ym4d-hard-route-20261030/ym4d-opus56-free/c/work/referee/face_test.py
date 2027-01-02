# Section 2.1: T_2 >= 0 and Z_f = Tr T_2^{n_2}; finite group S3, one longitudinal direction of length X, transverse n_3=L3
import sys, math, itertools, random
sys.path.insert(0, sys.argv[1])
from grp import *
def run(name,bM,bT,X=2,L3=1,n2=2):
    q,mul,inv,e,ht=(Q8() if name=='Q8' else S3()); G=range(q)
    sites=[(x,y) for x in range(X) for y in range(L3)]
    conf=list(itertools.product(G,repeat=len(sites))); pos={s:i for i,s in enumerate(sites)}
    wM=[math.exp(-bM*(1-ht[u])) for u in G]; wT=[math.exp(-bT*(1-ht[u])) for u in G]
    def spin(U): # beta_M weight of one layer of spins in the longitudinal direction
        r=1.0
        for (x,y) in sites: r*=wM[mul[U[pos[((x+1)%X,y)]]][inv[U[pos[(x,y)]]]]]
        return r
    sw=[spin(U) for U in conf]; N=len(conf)
    # kernel T_2(Phi,Phi') = sqrt(sw Phi) avg_g W(g) prod wT( g(x,y) Phi'(x,y) g(x,y+1)^-1 Phi(x,y)^-1 ) sqrt(sw Phi')
    T=[[0.0]*N for _ in range(N)]
    for gi,g in enumerate(conf):
        for j,P1 in enumerate(conf):
            r=[mul[mul[g[pos[(x,y)]]][P1[pos[(x,y)]]]][inv[g[pos[(x,(y+1)%L3)]]]] for (x,y) in sites]
            c=sw[gi]*math.sqrt(sw[j])/N/N
            for i,P0 in enumerate(conf):
                k=c*math.sqrt(sw[i])
                for s in range(len(sites)): k*=wT[mul[r[s]][inv[P0[s]]]]
                T[i][j]+=k
    asym=max(abs(T[i][j]-T[j][i]) for i in range(N) for j in range(N))
    ev,_=jacobi(T)
    tr=sum(x**n2 for x in ev)
    # direct partition function: layers y2=0..n2-1 of (U_2,U_3)
    Z=0.0
    if n2==1:
        for g in conf:
            for P in conf:
                k=spin(g)*spin(P)
                for (x,y) in sites:
                    k*=wT[mul[mul[mul[g[pos[(x,y)]]][P[pos[(x,y)]]]][inv[g[pos[(x,(y+1)%L3)]]]]][inv[P[pos[(x,y)]]]]]
                Z+=k
        Z/=N*N
    print(name,"bM",bM,"bT",bT,"dim",N,"asym",asym,"min eig",min(ev),"max",ev[0],"Tr T^n",tr,"direct",Z)
run('S3',1.0,2.0,2,1,1); run('S3',3.0,1.0,2,1,1); run('Q8',1.5,2.0,2,1,1)
