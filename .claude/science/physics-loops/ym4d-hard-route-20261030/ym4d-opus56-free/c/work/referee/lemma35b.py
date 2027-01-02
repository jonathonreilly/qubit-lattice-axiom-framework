# Lemma 3.2/3.5 with a=2 (ring n=2, ring 2a=4): only the S(L;n) values that the two proofs use
import sys, math, itertools
sys.path.insert(0, sys.argv[1])
from grp import *
def run(name,beta):
    q,mul,inv,e,ht=(Q8() if name=='Q8' else S3()); G=range(q)
    w=[math.exp(-beta*(1-ht[u])) for u in G]
    K1=[[w[mul[u][inv[v]]]/q for v in G] for u in G]; ev,W=jacobi(K1)
    H1=[[sum(math.sqrt(max(ev[k],0))*W[k][i]*W[k][j] for k in G) for j in G] for i in G]
    act=lambda a,u,b: mul[mul[a][u]][inv[b]]
    conf=list(itertools.product(G,repeat=2)); nn=len(conf)
    HM=[[H1[U[0]][Z[0]]*H1[U[1]][Z[1]] for Z in conf] for U in conf]
    def tmat(g,gp):
        ew=[math.exp(-beta*(1-ht[mul[act(g,U[1],gp)][inv[U[0]]]])-beta*(1-ht[mul[U[0]][inv[U[1]]]])) for U in conf]
        A=[[HM[i][k]*ew[k] for k in range(nn)] for i in range(nn)]
        return matmul(A,HM)
    T0=tmat(e,e); E2,_=jacobi(T0); lam2=E2[0]
    N4=q**4
    def app(M,v):
        for s in range(4):
            st=q**s; out=[0.0]*N4
            for i in range(N4):
                a=(i//st)%q; base=i-a*st
                r=M[a]; out[i]=sum(r[b]*v[base+b*st] for b in G)
            v=out
        return v
    dig=[[(i//q**s)%q for s in range(4)] for i in range(N4)]
    eV=[math.exp(-sum(beta*(1-ht[mul[d[(t+1)%4]][inv[d[t]]]]) for t in range(4))) for d in dig]
    v=[1.0]*N4; l=0       # power iteration for t_4 = K^{1/2} e^{-V} K^{1/2}: iterate on Omega_*
    for it in range(30):
        u=app(H1,v); u=[x*y for x,y in zip(eV,u)]; u=app(H1,u)
        nr=math.sqrt(sum(x*x for x in u)); v=[x/nr for x in u]
        if abs(nr-l)<1e-14*nr: break
        l=nr
    lam4=nr
    W24=sum(x**4 for x in E2); W22=sum(x**2 for x in E2)
    s=max(W24/lam4**2-1, W22/lam2**2-1, W24/lam2**4-1)
    st1=q
    Gk=[]
    for vv in G:
        iv=inv[vv]; tot=0.0
        for i in range(N4):
            d=dig[i]; a0=mul[iv][d[0]]; a1=mul[iv][d[1]]
            tot+=v[i]*v[i+(a0-d[0])+(a1-d[1])*q]
        Gk.append(tot)
    Om={}
    m0=m1=m2=0
    for g in G:
        for gp in G:
            T=tmat(g,gp); evh,Wh=jacobi(T); o=Wh[0]
            if sum(sum(HM[i][j]*o[j] for j in range(nn)) for i in range(nn))<0: o=[-x for x in o]
            Om[(g,gp)]=o
            m0=max(m0,evh[0]/lam2-1); m1=max(m1,(1-(evh[0]/lam2)**2)/s); m2=max(m2,sum(max(x,0)**2 for x in evh[1:])/lam2**2/s)
    worst=0
    for (g,gp),o in Om.items():
        for vv in G:
            a=sum(x*y for x,y in zip(o,Om[(mul[vv][g],gp)])); b=sum(x*y for x,y in zip(o,Om[(g,mul[vv][gp])]))
            worst=max(worst,abs(a*a-Gk[vv]),abs(b*b-Gk[vv]))
    print(name,"beta",beta,"s",round(s,6),"| lam0(h)<=lam:",m0<1e-12,"| (1-l^a)/s",round(m1,4),"<=3 | tail/s",round(m2,4),"<=4 | |g^2-G|/s",round(worst/s,6),"<=17 | min G",round(min(Gk),6))
for b in (0.2,0.4,0.7,1.0): run('S3',b)
run('Q8',0.5)
