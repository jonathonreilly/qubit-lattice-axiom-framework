# Lemma 3.2 and 3.5 as inequalities; a=1, rings n in {1,2}, 2a=2, 4a=4, group S3 (all h, all v)
import sys, math, itertools
sys.path.insert(0, sys.argv[1])
from grp import *
def run(name,beta):
    q,mul,inv,e,ht=(Q8() if name=='Q8' else S3()); G=range(q)
    w=[math.exp(-beta*(1-ht[u])) for u in G]
    K1=[[w[mul[u][inv[v]]]/q for v in G] for u in G]; ev,W=jacobi(K1)
    H1=[[sum(math.sqrt(max(ev[k],0))*W[k][i]*W[k][j] for k in G) for j in G] for i in G]
    act=lambda a,u,b: mul[mul[a][u]][inv[b]]
    def tmat(n,g,gp):
        conf=list(itertools.product(G,repeat=n)); HM=[[math.prod(H1[a][b] for a,b in zip(U,Z)) for Z in conf] for U in conf]
        ew=[]
        for U in conf:
            E=0
            for t in range(n):
                u1=U[(t+1)%n]
                if t==0: u1=act(g,u1,gp)
                E+=beta*(1-ht[mul[u1][inv[U[t]]]])
            ew.append(math.exp(-E))
        A=[[HM[i][k]*ew[k] for k in range(len(conf))] for i in range(len(conf))]
        return conf,matmul(A,HM),HM
    # untwisted data
    conf={};lam={};E={}
    for n in (1,2):
        c,T,HM=tmat(n,e,e); E[n],_=jacobi(T); lam[n]=E[n][0]; conf[n]=c
    # lambda(4) by power iteration, sites as tensor
    N4=q**4
    import array
    def K4(v):
        for s in range(4):
            st=q**s; out=[0.0]*N4
            for i in range(N4):
                a=(i//st)%q; base=i-a*st
                out[i]=sum(K1[a][b]*v[base+b*st] for b in G)
            v=out
        return v
    dig=[[(i//q**s)%q for s in range(4)] for i in range(N4)]
    eV=[math.exp(-sum(beta*(1-ht[mul[d[(t+1)%4]][inv[d[t]]]]) for t in range(4))/2) for d in dig]
    v=[1.0]*N4; l4=0
    for it in range(25):
        u=K4([x*y for x,y in zip(eV,v)]); u=[x*y for x,y in zip(eV,u)]
        nr=math.sqrt(sum(x*x for x in u)); l4n=nr/math.sqrt(sum(x*x for x in v)); v=[x/nr for x in u]
        if abs(l4n-l4)<1e-14*l4n: break
        l4=l4n
    lam[4]=l4
    Wt=lambda L,n: sum(x**L for x in E[n]) if n in E else sum(x**n for x in E[L])
    s=max(Wt(1,n)/lam[n]-1 for n in (1,2,4))
    S=lambda L,n: Wt(L,n)/lam[n]**L-1
    # twisted
    Om={};bad32=[0,0,0]
    TT={}
    for n in (1,2):
        for g in G:
            for gp in G:
                c,T,HM=tmat(n,g,gp); evh,Wh=jacobi(T)
                o=Wh[0]
                if sum(sum(HM[i][j]*o[j] for j in range(len(c))) for i in range(len(c)))<0: o=[-x for x in o]
                Om[(n,g,gp)]=o; TT[(n,g,gp)]=T
                for L in (1,2):
                    bad32[0]=max(bad32[0],evh[0]/lam[n]-1)
                    bad32[1]=max(bad32[1],(1-(evh[0]/lam[n])**L)/s)
                    bad32[2]=max(bad32[2],sum(max(x,0)**L for x in evh[1:])/lam[n]**L/s)
    # G_k(v) from the untwisted ring 2a=2
    o2=Om[(2,e,e)]; c2=conf[2]; idx={U:i for i,U in enumerate(c2)}
    Gk=[sum(o2[i]*o2[idx[(mul[inv[v]][U[0]],U[1])]] for i,U in enumerate(c2)) for v in G]
    worst=0; minov=1
    for n in (1,2):
        for g in G:
            for gp in G:
                for vv in G:
                    a=sum(x*y for x,y in zip(Om[(n,g,gp)],Om[(n,mul[vv][g],gp)]))
                    b=sum(x*y for x,y in zip(Om[(n,g,gp)],Om[(n,g,mul[vv][gp])]))
                    minov=min(minov,a,b)
                    worst=max(worst,abs(a*a-Gk[vv]),abs(b*b-Gk[vv]))
    print(name,"beta",beta,"s",s,"| lam0(h)/lam-1 max",bad32[0],"| (1-(l0/l)^L)/s max",bad32[1],"(<=3) | tail/s max",bad32[2],"(<=4) | |gamma^2-G|/s max",worst/s,"(<=17) | min overlap",minov, "| min G",min(Gk))
for b in (0.05,0.1,0.2,0.4,0.8,1.5): run('S3',b)
