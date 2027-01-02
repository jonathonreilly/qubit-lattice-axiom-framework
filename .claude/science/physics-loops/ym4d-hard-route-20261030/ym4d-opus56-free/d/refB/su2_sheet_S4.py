# SU(2)xSU(2)-covariant sheet, single-site space truncated to harmonics of degree<=1 on S^3 (dim 5: 1, 2x_1..2x_4).
# S_{U,V}=K^{1/2} A^* A K^{1/2}, A=prod_u exp((beta/2) sum_ij O_u(ij) X_i(u) X_j(u+1)), O_u: q -> U(u) q V(u)^*.
# Test: sigma(link)=sum_a ||D_a Omega||^2 for random NON-commuting backgrounds: spread over links/backgrounds as w grows,
# left vs right links, and gap mu2/mu1.
import random, sys
from math import *
random.seed(7)
def qm(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
def cj(a): return (a[0],-a[1],-a[2],-a[3])
def rnd():
    v=[random.gauss(0,1) for _ in range(4)]; n=sqrt(sum(x*x for x in v)); return tuple(x/n for x in v)
E=[(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
def I(n,x):
    s=0.0; t=(x/2)**n/factorial(n)
    for m in range(60): s+=t; t*=(x/2)**2/((m+1)*(m+1+n))
    return s
# X_i on C^5
X=[[[0.0]*5 for _ in range(5)] for _ in range(4)]
for i in range(4): X[i][0][i+1]=X[i][i+1][0]=0.5
def mm(A,B):
    Bt=list(zip(*B)); return [[sum(x*y for x,y in zip(r,c)) for c in Bt] for r in A]
def bond(U,V,beta):
    # O_ij = <e_i, U e_j V*>
    O=[[sum(a*b for a,b in zip(E[i],qm(qm(U,E[j]),cj(V)))) for j in range(4)] for i in range(4)]
    B=[[0.0]*25 for _ in range(25)]
    for i in range(4):
        for j in range(4):
            c=0.5*beta*O[i][j]
            for a in range(5):
                for a2 in range(5):
                    if X[i][a][a2]==0: continue
                    for b in range(5):
                        for b2 in range(5):
                            if X[j][b][b2]!=0: B[5*a+b][5*a2+b2]+=c*X[i][a][a2]*X[j][b][b2]
    R=[[float(i==j) for j in range(25)] for i in range(25)]; T=[r[:] for r in R]
    for k in range(1,18):
        T=mm(T,B); T=[[x/k for x in r] for r in T]
        R=[[x+y for x,y in zip(r,s)] for r,s in zip(R,T)]
    return R      # symmetric 25x25 (site u, site u+1)
class Sheet:
    def __init__(s,w,beta):
        s.w=w; s.b=beta; s.n=5**w; s.st=[5**(w-1-u) for u in range(w)]
        k=[sqrt(2*I(1,beta)/beta),sqrt(2*I(2,beta)/beta)]
        s.d=[]
        for i in range(s.n):
            p=1.0
            for u in range(w): p*=k[0] if (i//s.st[u])%5==0 else k[1]
            s.d.append(p)
        s.blocks=[]
        for u in range(w):
            a,b=s.st[u],s.st[(u+1)%w]
            s.blocks.append([[i+a*p+b*q for p in range(5) for q in range(5)] for i in range(s.n) if (i//a)%5==0 and (i//b)%5==0])
    def app(s,M,u,v):
        o=[0.0]*s.n
        for bl in s.blocks[u]:
            x=[v[i] for i in bl]
            if not any(x): continue
            for r,i in zip(M,bl): o[i]=sum(a*b for a,b in zip(r,x))
        return o
    def S(s,Ms,v):
        v=[a*b for a,b in zip(v,s.d)]
        for u in range(s.w): v=s.app(Ms[u],u,v)
        for u in range(s.w-1,-1,-1): v=s.app(Ms[u],u,v)
        return [a*b for a,b in zip(v,s.d)]
    def top(s,Ms,v0=None,it=200,tol=1e-14,orth=None):
        v=v0[:] if v0 else [1.0]+[0.0]*(s.n-1)
        lam=0
        for k in range(it):
            if orth:
                c=sum(a*b for a,b in zip(orth,v)); v=[a-c*b for a,b in zip(v,orth)]
            nn=sqrt(sum(a*a for a in v)); v=[a/nn for a in v]
            y=s.S(Ms,v); l2=sum(a*b for a,b in zip(v,y)); v=y
            if abs(l2-lam)<tol*l2 and k>8: break
            lam=l2
        nn=sqrt(sum(a*a for a in v)); return l2,[a/nn for a in v]
def expi(a,t):
    v=[0.0]*4; v[0]=cos(t); v[a]=sin(t); return tuple(v)
def sigma(sh,U,V,Ms,v0,side,u,h=0.02):
    tot=0.0
    for a in (1,2,3):
        r=[]
        for sg in (1,-1):
            U2,V2=U[u],V[u]
            if side=='L': U2=qm(expi(a,sg*h),U2)
            else: V2=qm(expi(a,sg*h),V2)
            M2=Ms[:]; M2[u]=bond(U2,V2,sh.b); r.append(sh.top(M2,v0,it=60)[1])
        tot+=(2-2*abs(sum(x*y for x,y in zip(*r))))/(4*h*h)
    return tot
for beta in (1.5,):
    for w in (2,3,4,5):
        sh=Sheet(w,beta); vals=[]; mus=[]; gaps=[]
        nb=4 if w<5 else 2
        for t in range(nb+2):
            if t==0: U=[E[0]]*w; V=[E[0]]*w
            elif t==1: U=[E[0]]*(w-1)+[(-1,0,0,0)]; V=[E[0]]*w     # antiperiodic (centre) holonomy
            else: U=[rnd() for _ in range(w)]; V=[rnd() for _ in range(w)]
            Ms=[bond(U[u],V[u],beta) for u in range(w)]
            lam,v=sh.top(Ms); mus.append(lam)
            if t<2 or w<5:
                r0=[random.gauss(0,1) for _ in range(sh.n)]
                l2,_=sh.top(Ms,r0,it=60,tol=1e-5,orth=v); gaps.append(l2/lam)
            links=[('L',0),('R',w-1)] if w>3 else [('L',0),('L',1),('R',0),('R',w-1)]
            vals.append([sigma(sh,U,V,Ms,v,sd,u) for sd,u in links])
        fl=[x for r in vals for x in r]
        print("beta=%.1f w=%d: sigma range [%.6f, %.6f] rel.spread %.2e ; log(mu_max/mu_min)=%.3e ; max mu2/mu1=%.3f"%(beta,w,min(fl),max(fl),(max(fl)-min(fl))/max(fl),log(max(mus)/min(mus)),max(gaps)))
        sys.stdout.flush()
