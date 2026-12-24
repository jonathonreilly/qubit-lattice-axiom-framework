# Lemma 3.6: total action of the twisted torus = layered form with L_v(Phi0,Phi1), L_v(Phi0,Phi_{-1}), T2 kernels elsewhere
# Section 6.1: integrand of Tr_phys(P^n T^n) = product of column kernels;  5.1 rotation moving A into link x.
import random, math, sys
sys.path.insert(0,"(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-c/work/referee2/scratch")
from su2 import *
random.seed(11)
bM=1.3; bT=.37
nx=4; nt=3; I=(1,2)     # interval of columns
def run36(M2,M3):
    Y=[(p,q) for p in range(M2) for q in range(M3)]
    sh=lambda y,i: ((y[0]+1)%M2,y[1]) if i==2 else (y[0],(y[1]+1)%M3)
    U={(x,t,y,i):haar() for x in range(nx) for t in range(nt) for y in Y for i in (2,3)}
    v=haar()
    tw=lambda x,t,y: v if (t==0 and x in I and y==(0,0)) else I2   # factor on bond t->t+1
    # direct energy
    E=0
    for y in Y:
        for i in (2,3):
            for x in range(nx):
                for t in range(nt):
                    E+=bM*(1-htr(prod(tw(x,t,y),U[x,(t+1)%nt,y,i],inv(tw(x,t,sh(y,i))),inv(U[x,t,y,i]))).real)
                    E+=bM*(1-htr(mul(U[(x+1)%nx,t,y,i],inv(U[x,t,y,i]))).real)
        for x in range(nx):
            for t in range(nt):
                E+=bT*(1-htr(prod(U[x,t,y,2],U[x,t,sh(y,2),3],inv(U[x,t,sh(y,3),2]),inv(U[x,t,y,3]))).real)
    # layered form
    def V3(Phi,twisted):
        s=0
        for q in range(M3):
            for x in range(nx):
                for t in range(nt):
                    s+=bM*(1-htr(mul(Phi[(x+1)%nx,t,q],inv(Phi[x,t,q]))).real)
                    l=I2;r=I2
                    if twisted and t==0 and x in I:
                        if q==0: l=v
                        if (q+1)%M3==0: r=inv(v)
                    s+=bM*(1-htr(prod(l,Phi[x,(t+1)%nt,q],r,inv(Phi[x,t,q]))).real)
        return s
    def Lint(gf,Phi,Phip,twisted):   # integrand exponent of L_v(Phi,Phi')
        s=0
        for q in range(M3):
            for x in range(nx):
                for t in range(nt):
                    s+=bM*(1-htr(mul(gf[(x+1)%nx,t,q],inv(gf[x,t,q]))).real)
                    l=v if (twisted and t==0 and x in I and q==0) else I2
                    s+=bM*(1-htr(prod(l,gf[x,(t+1)%nt,q],inv(gf[x,t,q]))).real)
                    s+=bT*(1-htr(prod(gf[x,t,q],Phip[x,t,q],inv(gf[x,t,(q+1)%M3]),inv(Phi[x,t,q]))).real)
        return s
    layer=lambda p:{(x,t,q):U[x,t,(p,q),3] for x in range(nx) for t in range(nt) for q in range(M3)}
    G=lambda p:{(x,t,q):U[x,t,(p,q),2] for x in range(nx) for t in range(nt) for q in range(M3)}
    Phi=[layer(p) for p in range(M2)]
    E2=sum(V3(Phi[p],p==0) for p in range(M2))
    E2+=Lint(G(0),Phi[0],Phi[1%M2],True)
    gt=G(M2-1); gi={k:inv(u) for k,u in gt.items()}
    E2+=Lint(gi,Phi[0],Phi[M2-1],True)
    for p in range(1,M2-1): E2+=Lint(G(p),Phi[p],Phi[p+1],False)
    return abs(E-E2)
for M2,M3 in ((2,2),(3,2),(4,3),(5,2)):
    print("3.6 layered identity, (M2,M3)=",(M2,M3)," |diff| =",run36(M2,M3))
# --- Section 6.1
def run61(n,N,M2,M3):
    Y=[(p,q) for p in range(M2) for q in range(M3)]
    sh=lambda y,i: ((y[0]+1)%M2,y[1]) if i==2 else (y[0],(y[1]+1)%M3)
    A={(x,y):haar() for x in range(N) for y in Y}
    g={(x,y):haar() for x in range(N) for y in Y}
    U={(t,x,y,i):haar() for t in range(n) for x in range(N) for y in Y for i in (2,3)}
    # list of 1/2 tr arguments: direct (slice/time reading)
    D=[]; 
    for y in Y:
        for x in range(N):
            D.append(("p",htr(prod(g[x,y],A[x,y],inv(g[(x+1)%N,y]),inv(A[x,y]))).real))
            for i in (2,3):
                yp=sh(y,i)
                for t in range(n):
                    D.append(("1",htr(prod(A[x,y],U[t,(x+1)%N,y,i],inv(A[x,yp]),inv(U[t,x,y,i]))).real))
                    l,r=(g[x,y],inv(g[x,yp])) if t==0 else (I2,I2)
                    D.append(("0",htr(prod(l,U[(t+1)%n,x,y,i],r,inv(U[t,x,y,i]))).real))
    # column reading: state (g(x),U(.,x)); kernel between column x and rotated column x+1
    C=[]
    for x in range(N):
        gr={y:prod(A[x,y],g[(x+1)%N,y],inv(A[x,y])) for y in Y}
        Ur={(t,y,i):prod(A[x,y],U[t,(x+1)%N,y,i],inv(A[x,sh(y,i)])) for t in range(n) for y in Y for i in (2,3)}
        for y in Y:
            C.append(("p",htr(mul(g[x,y],inv(gr[y]))).real))
            for i in (2,3):
                for t in range(n):
                    C.append(("1",htr(mul(Ur[t,y,i],inv(U[t,x,y,i]))).real))
                    l,r=(g[x,y],inv(g[x,sh(y,i)])) if t==0 else (I2,I2)
                    C.append(("0",htr(prod(l,U[(t+1)%n,x,y,i],r,inv(U[t,x,y,i]))).real))
    D.sort(); C.sort()
    return max(abs(a[1]-b[1]) for a,b in zip(D,C)), len(D)==len(C)
print("6.1 column reading:",run61(4,3,2,3))
# --- 5.1: rotation moving A_y into the link x0; v on A_y(x0) becomes conjugate v' on the twist
N=5
A=[haar() for _ in range(N)]; v=haar(); x0=2
B=A[:]; B[x0]=mul(v,A[x0])
c=[None]*N; c[(x0+1)%N]=I2; j=(x0+1)%N
for _ in range(N-1):
    c[(j+1)%N]=mul(c[j],A[j]); j=(j+1)%N       # c(t)A(t)c(t+1)^-1=1 for t!=x0
Ac=[prod(c[t],A[t],inv(c[(t+1)%N])) for t in range(N)]
Bc=[prod(c[t],B[t],inv(c[(t+1)%N])) for t in range(N)]
d=lambda P,Q: max(abs(P[i][k]-Q[i][k]) for i in (0,1) for k in (0,1))
vp=prod(c[x0],v,inv(c[x0]))
print("5.1: other links trivial:",max(d(Ac[t],I2) for t in range(N) if t!=x0)," twist changes by v'=cvc^-1:",d(Bc[x0],mul(vp,Ac[x0])))
