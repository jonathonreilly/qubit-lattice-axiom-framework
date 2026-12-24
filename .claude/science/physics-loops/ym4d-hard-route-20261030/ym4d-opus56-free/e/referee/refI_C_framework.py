# refI tests C, D, E, G. Standard library only. Run: python3 -I refI_C_framework.py
import math, cmath, random
from fractions import Fraction as Fr
random.seed(5)

# ------------------------------------------------------------------
# C. Light-front identities (1305),(1328),(1334),(1335),(1337),(1338) on free two-particle states,
#    one transverse dimension, periodic spectral grid. A(g)=sum K_i g(y_i), L=sum (p_i^2+m^2)/K_i, K=K1+K2.
# ------------------------------------------------------------------
N=48; Ly=2*math.pi*2.2            # box
ys=[-Ly/2+Ly*j/N for j in range(N)]
ps=[2*math.pi/Ly*(k if k<N//2 else k-N) for k in range(N)]
E=[[cmath.exp(-1j*ps[k]*ys[j])/math.sqrt(N) for j in range(N)] for k in range(N)]
Ec=[[E[k][j].conjugate() for k in range(N)] for j in range(N)]
def mat(M,v): return [sum(a*b for a,b in zip(row,v)) for row in M]
def ft(psi,M):   # both axes
    t=[mat(M,row) for row in psi]
    cols=[mat(M,[t[i][j] for i in range(N)]) for j in range(N)]
    return [[cols[j][i] for j in range(N)] for i in range(N)]
def ip(a,b): return sum(x.conjugate()*y for r,s in zip(a,b) for x,y in zip(r,s))
def run(K1,K2,m,q):
    c=[[random.gauss(0,1)+1j*random.gauss(0,1) for _ in range(3)] for _ in range(2)]
    psi=[[0]*N for _ in range(N)]
    for i,y1 in enumerate(ys):
        for j,y2 in enumerate(ys):
            u=(c[0][0]+c[0][1]*y1+c[0][2]*y1*y2)*cmath.exp(-0.9*(y1-0.3)**2-0.8*(y2+0.2)**2+0.7j*y1-0.4j*y2)
            w=(c[1][0]+c[1][1]*y2+c[1][2]*y2*y2)*cmath.exp(-0.7*(y1+0.5)**2-1.0*(y2-0.4)**2-0.3j*y1*y2)
            psi[i][j]=u+w
    n=math.sqrt(ip(psi,psi).real); psi=[[x/n for x in r] for r in psi]
    K=K1+K2
    Lv=[[(ps[a]**2+m*m)/K1+(ps[b]**2+m*m)/K2 for b in range(N)] for a in range(N)]
    Pv=[[ps[a]+ps[b] for b in range(N)] for a in range(N)]
    def L(v,f=lambda x:x):
        t=ft(v,E); t=[[t[a][b]*f(Lv[a][b]) for b in range(N)] for a in range(N)]; return ft(t,Ec)
    def Mm(v): # expectation of KL-P^2
        t=ft(v,E); return sum(abs(t[a][b])**2*(K*Lv[a][b]-Pv[a][b]**2) for a in range(N) for b in range(N))
    def Msq(v):
        t=ft(v,E); t=[[t[a][b]*(K*Lv[a][b]-Pv[a][b]**2) for b in range(N)] for a in range(N)]; return ft(t,Ec)
    def A(g,v): return [[(K1*g(ys[i])+K2*g(ys[j]))*v[i][j] for j in range(N)] for i in range(N)]
    # periodic q
    k0=2*math.pi/Ly; q=k0*max(1,round(q/k0))
    e=lambda y:cmath.exp(1j*q*y); eb=lambda y:cmath.exp(-1j*q*y)
    Lp=L(psi); Aq=A(e,psi); Am=A(eb,psi)
    lhs=ip(Aq,L(Aq)).real+ip(Am,L(Am)).real-2*ip(A(e,Lp),Aq).real
    r1305=lhs/(2*q*q*K)
    B=[[x/K for x in r] for r in Aq]; Bm=[[x/K for x in r] for r in Am]
    C=[[x/K for x in r] for r in A(eb,B)]
    l=0.5*(Mm(B)+Mm(Bm))+q*q*ip(psi,C).real; r=q*q+ip(Msq(psi),C).real
    # Hermitian X=A(f), f = sin-type periodic with bounded gradient
    a1,a2=random.uniform(-1,1),random.uniform(-1,1)
    f=lambda y:a1*math.sin(k0*y)+a2*math.cos(2*k0*y)
    df=lambda y:k0*a1*math.cos(k0*y)-2*k0*a2*math.sin(2*k0*y)
    G=max(abs(df(Ly*t/4000)) for t in range(4000))
    X=A(f,psi)
    comm=(1j*(ip(Lp,X)-ip(X,Lp))).real         # <i[L,X]>
    Lexp=ip(psi,Lp).real
    F=2*ip(X,L(X)).real-2*ip(X,A(f,Lp)).real   # F(f,f), first line of (1328)
    Fex=2*sum(abs(psi[i][j])**2*(K1*df(ys[i])**2+K2*df(ys[j])**2) for i in range(N) for j in range(N))
    t=1.3
    ph=[[cmath.exp(1j*t*(K1*f(ys[i])+K2*f(ys[j])))*psi[i][j] for j in range(N)] for i in range(N)]
    s2=math.sqrt(ip(ph,L(ph)).real)
    return r1305,l/r,abs(comm)/(math.sqrt(8*K*Lexp)*G),F/Fex,F/(4*G*G*K),s2/(math.sqrt(Lexp)+math.sqrt(2*K)*t*G)
print("C: free two-particle light-front states (one transverse dimension)")
print("   columns: (1305) lhs/rhs | (1335) lhs/rhs | |<i[L,X]>|/bound(1337) | F/(2 int f'^2 dmu) (1332) | F/bound(1334) | (1338) lhs/rhs")
for args in ((0.7,1.1,0.4,1.0),(0.2,2.0,0.0,2.0),(1.5,0.05,1.0,0.5),(1.0,1.0,0.3,3.0)):
    print("   K1=%.2f K2=%.2f m=%.1f q~%.1f :"%args," ".join("%.9f"%x for x in run(*args)))

# ------------------------------------------------------------------
# D. Phase space behind (1265),(1267),(1283): exact shell integrals, mass m
#    d^3p/(2E)=dK d^2p_T/(2K), L=(p_T^2+m^2)/K
# ------------------------------------------------------------------
def simpson(f,a,b,n=4000):
    h=(b-a)/n; return h/3*(f(a+1e-300)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))
print("D: int d^3p/E over {K<=a, L<=b} divided by pi a b (must be <=1; =1 massless)")
for m in (0.0,0.1,0.5):
    out=[]
    for a,b in ((0.1,1),(0.01,1),(1e-3,10),(0.2,0.2),(1e-4,1e-2)):
        f=lambda K: max(0.0,b*K-m*m)*math.pi/K if K>0 else math.pi*b*(m==0)
        out.append(simpson(f,0,a)/(math.pi*a*b))
    print("   m=%.1f:"%m," ".join("%.6f"%x for x in out))
print("D: int d^3p/E over {K<=a, E<=R} / (pi a R) ; and weight K^4: int K^4 d^3p/(2E) / (R a^5) for (1267)")
for m in (0.0,0.3):
    o1=[];o2=[]
    for a,R in ((0.5,2),(0.1,2),(0.01,2),(0.001,50)):
        g=lambda K:max(0.0,K*(2*R-K)-m*m)*math.pi/K if K>0 else 2*R*math.pi*(m==0)
        o1.append(simpson(g,0,a)/(math.pi*a*R)); o2.append(simpson(lambda K:K**4*g(K)/2,0,a)/(R*a**5))
    print("   m=%.1f: "%m," ".join("%.6f"%x for x in o1)," | "," ".join("%.6f"%x for x in o2))

# ------------------------------------------------------------------
# E. vacuum + two-particle superposition, free scalar on the null line v=0 at one transverse point y.
#    u_j(s)=int dK/(2K) K^{a_j} e^{-K(b_j+is)} = Gamma(a_j)/(2 (b_j+is)^{a_j}); transverse factor at the point absorbed.
#    T_nn(minimal)=:(d_s phi)^2: ; improvement -xi d_s^2 :phi^2:
# ------------------------------------------------------------------
print("E: state cos(t)|0>+sin(t) e^{i chi}|u,w>, free scalar, with/without improvement")
def pk(a,b,z=1.0):
    G=math.gamma(a)/2
    return (lambda s:z*G/(b+1j*s)**a, lambda s:z*G*(-1j*a)/(b+1j*s)**(a+1), lambda s:z*G*(-1j)**2*a*(a+1)/(b+1j*s)**(a+2))
u=pk(2,1.0,1.0); w=pk(3,1.4,0.8*cmath.exp(0.4j))
# one-particle inner products: int dK/(2K) K^{a+a'} e^{-K(b+b')} (transverse overlaps set to numbers)
def olap(a,b,ap,bp,t): return t*math.gamma(a+ap)/(2*(b+bp)**(a+ap))
uu=olap(2,1.0,2,1.0,1.0); ww=olap(3,1.4,3,1.4,1.0)*0.64; uw=olap(2,1.0,3,1.4,0.55)*0.8*cmath.exp(0.4j)
nrm=uu*ww+abs(uw)**2
def dens(s,th,chi,xi):
    al=math.cos(th); be=math.sin(th)*cmath.exp(1j*chi)/math.sqrt(nrm)
    U0,U1,U2=(f(s) for f in u); W0,W1,W2=(f(s) for f in w)
    def bil(f,g,F,Gv): # <:phi_1 phi_2:> with derivative orders: cross + diagonal
        cross=2*(al*be*(f*Gv+F*g)).real
        diag=abs(be)**2*2*(((f.conjugate()*F)*ww+(g.conjugate()*Gv)*uu+(f.conjugate()*Gv)*uw.conjugate()+(g.conjugate()*F)*uw).real)
        return cross+diag
    mn=bil(U1,W1,U1,W1)
    # d_s^2 phi^2 = 2 (d phi)^2 + 2 phi d^2 phi
    dd=2*bil(U1,W1,U1,W1)+bil(U0,W0,U2,W2)+bil(U2,W2,U0,W0)
    return mn-xi*dd
def integ(S,th,chi,xi,n=20000):
    h=2*S/n; return h/3*sum((1 if i in(0,n) else 4 if i%2 else 2)*dens(-S+i*h,th,chi,xi) for i in range(n+1))
for th,chi in ((0.05,0.0),(0.05,2.0),(0.4,1.0)):
    for xi in (0.0,1/6,-1.0):
        mn=min(dens(-6+0.01*i,th,chi,xi) for i in range(1201)); mx=max(dens(-6+0.01*i,th,chi,xi) for i in range(1201))
        print("   theta=%.2f chi=%.1f xi=% .3f  min density % .3e  max % .3e   int_{-S}^S, S=5,20,80: %s"%(th,chi,xi,mn,mx," ".join("% .6e"%integ(S,th,chi,xi) for S in(5,20,80))))

# ------------------------------------------------------------------
# G. exponent bookkeeping, exact rationals.  Each quantity is a dict of exponents.
# ------------------------------------------------------------------
print("G: exact exponents")
def mul(*xs):
    d={}
    for x,p in xs:
        for k,v in x.items(): d[k]=d.get(k,0)+Fr(v)*Fr(p)
    return {k:v for k,v in d.items() if v}
h,Z,S,Q={'h':1},{'Z':1},{'S':1},{'Q':1}
# (1286): S * S^{-1/2} * (h/Z) * r_h^{-8} r_h^2 * sqrt(h/(S Z)), r_h=sqrt(h/Z)
rh=mul((h,Fr(1,2)),(Z,Fr(-1,2)))
print("   (1286):",mul((S,1),(S,Fr(-1,2)),(h,1),(Z,-1),(rh,-8),(rh,2),(h,Fr(1,2)),(S,Fr(-1,2)),(Z,Fr(-1,2)))," T: Z^{3/2} h^{-3/2}")
D1,D2={'D1':1},{'D2':1}
print("   (1290) with n=2:",mul((Q,2),(Z,-2),(Z,-1),(D1,1),(D2,1),(Z,Fr(3,2)),(D1,Fr(-3,2)),(Z,Fr(3,2)),(D2,Fr(-3,2)))," T: Q^2 (D1 D2)^{-1/2}")
d={'d':1}
for i in (4,5,6):  # (1282): Q^2 Z^{-2} b^{i} r^{i-4}, b=sqrt(Zd), r=sqrt(d/Z)
    b=mul((Z,Fr(1,2)),(d,Fr(1,2))); r=mul((d,Fr(1,2)),(Z,Fr(-1,2)))
    print("   (1282) i=%d:"%i,mul((Q,2),(Z,-2),(b,i),(r,i-4))," T: Q^2 d^{i-2}")
def arm(S,L,beta): # S (S L)^{beta/2} r^{-3}, r=sqrt(S/L)
    return mul((S,1),(S,Fr(beta,2)),(L,Fr(beta,2)),(S,Fr(-3,2)),(L,Fr(3,2)))
print("   (1302) beta=-2:",arm(S,Z,-2)," T: Z^{1/2} S^{-3/2}")
La={'Lam':1}
print("   (1311) TT arm x Lam^{-3/2}:",mul((arm(S,La,0),1),(La,Fr(-3,2)))," T: S^{-1/2}")
R={'R':1}
print("   (1331): T_ni:",arm(R,Z,-1)," T_nbarn/R:",mul((arm(R,Z,0),1),(R,-1))," T_nbar i/(RZ):",mul((arm(R,Z,1),1),(R,-1),(Z,-1))," T: Z/R,(Z/R)^{3/2},Z/R")
m_={'m':1};q0=mul((Z,Fr(1,2)),(S,Fr(-1,2)))
sh=mul((La,Fr(1,2)),(S,Fr(-3,2)))
pl=[mul((q0,2),(La,Fr(-1,2))),mul((q0,1),(S,-1)),mul((La,Fr(1,2)),(S,Fr(-3,2))),mul((La,-1))]
print("   (1321) entries S<=Lam<=Z:",[mul((S,2),(Z,-2),(La,1),(sh,1),(x,1)) for x in pl]," T: Lam/Z S^{-1/2}; (Lam/Z)^{3/2}/S; (Lam/Z)^2/S; small")
u_={'u':1};dl={'del':1};w_={'w':1};dd=mul((dl,1),(u_,1))
print("   (1339) scalar, vector, traceless:",[mul((w_,1),(dd,3),(u_,-1),(u_,1),(dl,-p)) for p in (2,3,2)]," T: del w u^3 ; w u^3 ; del w u^3")
