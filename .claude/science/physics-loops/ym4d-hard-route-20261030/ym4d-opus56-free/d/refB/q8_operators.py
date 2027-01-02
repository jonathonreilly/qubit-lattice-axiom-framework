# Finite non-abelian test group Q8 in SU(2) (unit quaternions +-1,+-i,+-j,+-k), <A,B>=Re(A B*).
# (A) Section 3: T_3 = w^{1/2} K A w^{1/2}: symmetric, commuting factors, spectrum >=0, Z=Tr T_3^{M3} vs brute force.
# (B) Section 4: T_1 = P m K1 C m vs brute-force partition function and isospectrality with C^{1/2} S C^{1/2} (gauge-inv. trace, powers 1..3).
import itertools, random
from math import *
def qm(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
G=[]
for i in range(4):
    for s in (1,-1):
        v=[0]*4; v[i]=s; G.append(tuple(v))
ix={g:i for i,g in enumerate(G)}; N=8
M=[[ix[qm(a,b)] for b in G] for a in G]
inv=[ix[(a[0],-a[1],-a[2],-a[3])] for a in G]
ip=[[sum(x*y for x,y in zip(a,b)) for b in G] for a in G]
def jacobi(A):
    n=len(A); A=[r[:] for r in A]
    for sw in range(40):
        off=sum(A[i][j]**2 for i in range(n) for j in range(i))
        if off<1e-24: break
        for p in range(n):
            for q in range(p+1,n):
                if abs(A[p][q])<1e-16: continue
                th=0.5*atan2(2*A[p][q],A[q][q]-A[p][p]); c,s=cos(th),sin(th)
                Ap,Aq=A[p],A[q]
                for k in range(n):
                    a,b=A[k][p],A[k][q]; A[k][p]=c*a-s*b; A[k][q]=s*a+c*b
                for k in range(n):
                    a,b=Ap[k],Aq[k]; Ap[k]=c*a-s*b; Aq[k]=s*a+c*b
    return sorted(A[i][i] for i in range(n))
def matmul(A,B):
    Bt=list(zip(*B)); return [[sum(x*y for x,y in zip(r,c)) for c in Bt] for r in A]
def tr(A): return sum(A[i][i] for i in range(len(A)))

def T3(n1,M4,beta,lam):
    # slice variables Q(u,x4), u in Z/n1 (n2=1), g(u,x4). sites s=(u,x4)
    S=[(u,x) for u in range(n1) for x in range(M4)]; si={s:i for i,s in enumerate(S)}
    conf=list(itertools.product(range(N),repeat=len(S)))
    # mixed couplings: directions 1 (n1) and 2 (n2=1: self bond, constant beta)
    def mixed(q): return beta*sum(ip[q[si[(u,x)]]][q[si[((u+1)%n1,x)]]]+1 for u,x in S)
    w=[exp(mixed(q)/2) for q in conf]; f=[exp(mixed(g)) for g in conf]
    ci={c:i for i,c in enumerate(conf)}
    act=[[ci[tuple(M[M[g[si[(u,x)]]][q[si[(u,x)]]]][inv[g[si[(u,(x+1)%M4)]]]] for u,x in S)] for q in conf] for g in conf]
    n=len(conf); vol=N**len(S)
    K=[[exp(lam*sum(ip[a][b] for a,b in zip(p,q))) for q in conf] for p in conf]
    # K normalized with Haar: operator K phi(Q)=1/vol sum K(Q,Q')phi(Q'); A phi(Q)=1/vol sum_g f(g) phi(g^{-1}Q)
    A=[[0.0]*n for _ in range(n)]
    for gi in range(n):
        for q in range(n): A[act[gi][q]][q]+=f[gi]/vol      # (R_g phi)(gQ')=phi(Q')
    Kop=[[x/vol for x in r] for r in K]
    KA=matmul(Kop,A); AK=matmul(A,Kop)
    comm=max(abs(x-y) for r,s in zip(KA,AK) for x,y in zip(r,s))
    T=[[w[i]*KA[i][j]*w[j] for j in range(n)] for i in range(n)]
    asym=max(abs(T[i][j]-T[j][i]) for i in range(n) for j in range(i))
    return T,comm,asym
def brute3(n1,M3,M4,beta,lam):
    S=[(u,x,y) for u in range(n1) for x in range(M3) for y in range(M4)]; si={s:i for i,s in enumerate(S)}; m=len(S)
    tot=0.0
    nb1=[si[((u+1)%n1,x,y)] for u,x,y in S]; nb3=[si[(u,(x+1)%M3,y)] for u,x,y in S]; nb4=[si[(u,x,(y+1)%M4)] for u,x,y in S]
    for c in itertools.product(range(N),repeat=2*m):
        e=0.0
        for i in range(m):
            e+=beta*(ip[c[i]][c[nb1[i]]]+1+ip[c[m+i]][c[m+nb1[i]]]+1)
            e+=lam*ip[M[M[c[i]][c[m+nb3[i]]]][inv[c[nb4[i]]]]][c[m+i]]
        tot+=exp(e)
    return tot/N**(2*m)
beta,lam=0.6,0.8
for n1,M4 in ((2,1),(1,2)):
    T,comm,asym=T3(n1,M4,beta,lam); ev=jacobi(T); T2=matmul(T,T)
    print("(A) n1=%d M4=%d: ||[K,A]||=%.1e asym=%.1e min eig=%.3e max eig=%.6f"%(n1,M4,comm,asym,ev[0],ev[-1]))
    print("    M3=1: Tr T=%.10f brute=%.10f"%(tr(T),brute3(n1,1,M4,beta,lam)))
T,_,_=T3(1,1,beta,lam); print("(A) n1=1 M4=1 M3=2: Tr T^2=%.10f brute=%.10f"%(tr(matmul(T,T)),brute3(1,2,1,beta,lam)))

# (B) d=3, circle w=1, transverse side 2: slice variables U0,U1,q0,q1  (edge0: 0->1, edge1: 1->0)
def B(beta,eps):
    conf=list(itertools.product(range(N),repeat=4)); ci={c:i for i,c in enumerate(conf)}; n=len(conf)
    rho=[exp((G[a][0]-1)/eps) for a in range(N)]; nr=sum(rho)/N; rho=[r/nr for r in rho]
    k1=[[exp(beta*ip[a][b]) for b in range(N)] for a in range(N)]
    def msq(c):
        U=c[:2]; q=c[2:]
        return exp(beta*(ip[q[0]][M[M[U[0]][q[0]]][inv[U[1]]]]+ip[q[1]][M[M[U[1]][q[1]]][inv[U[0]]]]))
    m2=[msq(c) for c in conf]; m=[sqrt(x) for x in m2]
    # tensor factors as 8x8 operators (Haar normalised)
    Cop=[[rho[M[b][inv[a]]]/N for b in range(N)] for a in range(N)]
    Kop=[[k1[a][b]/N for b in range(N)] for a in range(N)]
    def sqrtm(A):
        # Denman-Beavers-free: Newton via eigen decomposition by Jacobi with vectors
        n=len(A); A=[r[:] for r in A]; V=[[float(i==j) for j in range(n)] for i in range(n)]
        for sw in range(60):
            if sum(A[i][j]**2 for i in range(n) for j in range(i))<1e-28: break
            for p in range(n):
                for q in range(p+1,n):
                    if abs(A[p][q])<1e-18: continue
                    th=0.5*atan2(2*A[p][q],A[q][q]-A[p][p]); c,s=cos(th),sin(th)
                    for k in range(n):
                        a,b=A[k][p],A[k][q]; A[k][p]=c*a-s*b; A[k][q]=s*a+c*b
                        a,b=V[k][p],V[k][q]; V[k][p]=c*a-s*b; V[k][q]=s*a+c*b
                    for k in range(n):
                        a,b=A[p][k],A[q][k]; A[p][k]=c*a-s*b; A[q][k]=s*a+c*b
        d=[sqrt(max(A[i][i],0)) for i in range(n)]
        return [[sum(V[i][k]*d[k]*V[j][k] for k in range(n)) for j in range(n)] for i in range(n)]
    Ch,Kh=sqrtm(Cop),sqrtm(Kop)
    st=[N**3,N**2,N,1]
    def ap(op,pos,v):
        o=[0.0]*n; s=st[pos]
        for i in range(n):
            a=(i//s)%N; base=i-a*s
            r=op[a]; o[i]=sum(r[b]*v[base+b*s] for b in range(N))
        return o
    gact=[]
    for g in itertools.product(range(N),repeat=2):
        gact.append([ci[(M[M[g[0]][c[0]]][inv[g[0]]],M[M[g[1]][c[1]]][inv[g[1]]],M[M[g[0]][c[2]]][inv[g[1]]],M[M[g[1]][c[3]]][inv[g[0]]])] for c in conf])
    def P(v):
        o=[0.0]*n
        for a in gact:
            for i in range(n): o[i]+=v[a[i]]
        return [x/len(gact) for x in o]
    def T1(v):   # P m K1 C m
        v=[a*b for a,b in zip(v,m)]
        for pos in (0,1): v=ap(Cop,pos,v)
        for pos in (2,3): v=ap(Kop,pos,v)
        return P([a*b for a,b in zip(v,m)])
    def X(v):    # P C^{1/2}K1^{1/2} m^2 K1^{1/2} C^{1/2}
        for pos in (0,1): v=ap(Ch,pos,v)
        for pos in (2,3): v=ap(Kh,pos,v)
        v=[a*b for a,b in zip(v,m2)]
        for pos in (2,3): v=ap(Kh,pos,v)
        for pos in (0,1): v=ap(Ch,pos,v)
        return P(v)
    # compare moments <f,T^k f'> via traces with random gauge invariant probes is not a trace; use exact trace for k=1 and
    # spectral comparison of the leading eigenvalue + Hutchinson with common random numbers replaced by exact orbit-basis trace:
    seen=[-1]*n; orb=[]
    for i in range(n):
        if seen[i]<0:
            o=sorted(set(a[i] for a in gact))
            for j in o: seen[j]=len(orb)
            orb.append(o)
    def matrix(op):
        R=[]
        for o in orb:
            v=[0.0]*n
            for j in o: v[j]=1/sqrt(len(o))
            y=op(v); R.append([sum(y[j] for j in p)/sqrt(len(p)) for p in orb])
        return R
    return conf,rho,k1,orb,matrix,T1,X
import sys
def brute4(beta,rho,k1):
    # n=1: links U1(x) (g), U2(x) (U), q_e ; plaquettes 12: U1 U2 U1* U2*, (1,e), (2,e)
    tot=0.0
    for g0,g1,U0,U1,q0,q1 in itertools.product(range(N),repeat=6):
        p=rho[M[M[M[g0][U0]][inv[g0]]][inv[U0]]]*rho[M[M[M[g1][U1]][inv[g1]]][inv[U1]]]
        e=ip[M[M[g0][q0]][inv[g1]]][q0]+ip[M[M[g1][q1]][inv[g0]]][q1]+ip[M[M[U0][q0]][inv[U1]]][q0]+ip[M[M[U1][q1]][inv[U0]]][q1]
        tot+=p*exp(beta*e)
    return tot/N**6
conf,rho,k1,orb,matrix,T1,X=B(0.7,0.9)
print("(B) gauge orbits:",len(orb)); sys.stdout.flush()
MT=matrix(T1); MX=matrix(X)
print("    Tr T1=%.10f Tr X=%.10f brute(n=1)=%.10f"%(tr(MT),tr(MX),brute4(0.7,rho,k1))); sys.stdout.flush()
a,b=MT,MX
def tr2(A): return sum(A[i][j]*A[j][i] for i in range(len(A)) for j in range(len(A)))
print("    Tr T1^2=%.10f Tr X^2=%.10f"%(tr2(MT),tr2(MX)))
