# Small exact tests for the ingredients of Appendix B (pure python).
import math,random,cmath,itertools
random.seed(7)
ok=True
def report(name,cond,extra=""):
    global ok
    ok=ok and cond
    print(("PASS " if cond else "FAIL ")+name+("  "+extra if extra else ""))
# quaternions
def qm(a,b): return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
def qi(a): return (a[0],-a[1],-a[2],-a[3])
# 1. diamagnetic inequality Z(t)<=Z(1), spins in Q8, twists in Q8, torus n0 x 2
Q8=[]
for k in range(4):
    for s in (1,-1):
        v=[0,0,0,0]; v[k]=s; Q8.append(tuple(v))
def w(a,b,beta): return math.exp(beta*(sum(x*y for x,y in zip(a,b))-1))
def Zt(beta,n0,t0,t1):   # t0[j][x], t1[j][x] twists (indices j=0..n0-1, x=0,1)
    S=[(a,b) for a in Q8 for b in Q8]; n=len(S)
    M=None
    for j in range(n0):
        A=[]
        for s in S:
            v=w(s[0],qm(t1[j][0],s[1]),beta)*w(s[1],qm(t1[j][1],s[0]),beta)
            A.append([v*w(s[0],qm(t0[j][0],u[0]),beta)*w(s[1],qm(t0[j][1],u[1]),beta) for u in S])
        if M is None: M=A
        else:
            At=list(zip(*A)); M=[[sum(x*y for x,y in zip(r,c)) for c in At] for r in M]
    return sum(M[i][i] for i in range(n))
one=(1,0,0,0); worst=-9
for beta in (0.7,2.5):
    for n0 in (2,3):
        Z1=Zt(beta,n0,[[one,one]]*n0,[[one,one]]*n0)
        for rep in range(6):
            t0=[[random.choice(Q8) for x in range(2)] for j in range(n0)]; t1=[[random.choice(Q8) for x in range(2)] for j in range(n0)]
            worst=max(worst,Zt(beta,n0,t0,t1)/Z1)
report("diamagnetic inequality on Q8 tori",worst<=1+1e-9,"largest ratio %.6f"%worst)
# 2. chessboard with reflections through sites, s=2, torus 4x4, Ising spins with a field-free symmetric weight and an a priori weight
s=2; N=2; n=s*N; bet=0.6; pri=[1.0,0.4]
sites=[(i,j) for i in range(n) for j in range(n)]; ix={p:k for k,p in enumerate(sites)}
def cellmap(k,z):
    r=[]
    for mu in (0,1): r.append((s*k[mu]+(z[mu] if k[mu]%2==0 else s-z[mu]))%n)
    return ix[tuple(r)]
Q=[(i,j) for i in range(s+1) for j in range(s+1)]
cells=[(a,b) for a in range(N) for b in range(N)]
maps={k:[cellmap(k,z) for z in Q] for k in cells}
edges=[(ix[p],ix[((p[0]+1)%n,p[1])]) for p in sites]+[(ix[p],ix[(p[0],(p[1]+1)%n)]) for p in sites]
tabs=[[ (random.random()**4) for _ in range(2**len(Q))] for k in cells]
conf=[]
Z=0; full=0; single=[0]*4
for c in range(2**(n*n)):
    sp=[(c>>i)&1 for i in range(n*n)]
    E=sum(1 if sp[a]==sp[b] else -1 for a,b in edges)
    W=math.exp(bet*E)
    for x in sp: W*=pri[x]
    Z+=W
    code=[sum(sp[m]<<i for i,m in enumerate(maps[k])) for k in cells]
    p=1.0
    for a in range(4): p*=tabs[a][code[a]]
    full+=W*p
    for a in range(4):
        q=1.0
        for b in range(4): q*=tabs[a][code[b]]
        single[a]+=W*q
lhs=full/Z; rhs=1.0
for a in range(4): rhs*=(single[a]/Z)**0.25
report("chessboard estimate, closed cells, s=2",lhs<=rhs*(1+1e-12),"lhs %.5f rhs %.5f"%(lhs,rhs))
# 3. removal of the winding: exp(pi psi J1) exp(w f J3) exp(-pi psi J1) = exp(4 pi w eta J3)
def st(u):
    if u<=0: return 0.0
    if u>=1: return 1.0
    a=math.exp(-1/u); b=math.exp(-1/(1-u)); return a/(a+b)
def eta(t): return 0.5*st((t-0.2)/0.2)+0.5*st((t-0.6)/0.2)
def psi(t): return st((t-0.4)/0.2)*(1-st((t-0.8)/0.1))
def f(t): return 4*math.pi*eta(t) if t<=0.5 else 4*math.pi*(1-eta(t))
def ex(k,a):  # exp(a J_k), J_k=-i sigma_k/2 = unit quaternion/2 up to sign convention
    v=[math.cos(a/2),0,0,0]; v[k]=math.sin(a/2); return tuple(v)
err=0
for ww in (-2,-1,0,1,2):
    for i in range(1001):
        t=i/1000.0
        L=qm(qm(ex(1,math.pi*psi(t)),ex(3,ww*f(t))),ex(1,-math.pi*psi(t)))
        R=ex(3,4*math.pi*ww*eta(t))
        err=max(err,max(abs(x-y) for x,y in zip(L,R)))
report("winding removed by conjugation",err<1e-12,"error %.1e"%err)
report("eta(1-t)=1-eta(t)",max(abs(eta(1-i/1000.)-1+eta(i/1000.)) for i in range(1001))<1e-12)
# 4. local family: sum over p, +- of S(f,fbar) = -i (lam/s)[phi+ phi+ - phi- phi-] on edges in direction m, 0 in the other direction; two-site functions
jq=8; s=64; lam=math.log(s)
P=[(p1,p2) for p1 in range(-jq,jq+1) for p2 in range(-jq,jq+1) if (p1,p2)!=(0,0)]
nm=lambda p:max(abs(p[0]),abs(p[1]))
lq=jq*sum(nm(p)**-3*math.sin(2*math.pi*p[0]/(16*jq)) for p in P if p[0]>0)
report("lambda_q >= (1/2) log j_q",lq>=0.5*math.log(jq),"lambda_q %.3f, half log %.3f"%(lq,0.5*math.log(jq)))
pts=[(i,j) for i in range(6) for j in range(6)]
err=0
for m in (0,1):
    php={x:random.random() for x in pts}; phm={x:random.random() for x in pts}
    def fam(sign,p,x):
        ph=php if sign>0 else phm
        k=2*math.pi/(16*jq)
        return math.sqrt(lam*jq/(lq*s))*nm(p)**-1.5*ph[x]*cmath.exp(1j*k*(p[0]*x[0]+p[1]*x[1]))
    for x in pts:
        for i in (0,1):
            y=(x[0]+(i==0),x[1]+(i==1))
            if y not in php: continue
            tot=0
            for sign in (1,-1):
                for p in P:
                    if sign*p[m]>0:
                        a=fam(sign,p,x); b=fam(sign,p,y)
                        tot+=0.5*(a*b.conjugate()-a.conjugate()*b)
            want=-1j*(lam/s)*(php[x]*php[y]-phm[x]*phm[y]) if i==m else 0
            err=max(err,abs(tot-want))
report("wave family gives -i(lam/s)[phi+phi+ - phi-phi-]",err<1e-12,"error %.1e"%err)
k=-0.37; a=math.sqrt(lam*abs(k)); fx=a; fy=a*1j*math.copysign(1,k)
S=0.5*(fx*complex(fy).conjugate()-complex(fx).conjugate()*fy)
report("two-site function gives -i lam k",abs(S-(-1j*lam*k))<1e-12)
print("ALL PASS" if ok else "SOMETHING FAILED")
