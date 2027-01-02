import math, cmath, random
random.seed(7)
def mul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def inv(A):  # det 1
    return (A[3],-A[1],-A[2],A[0])
def tr2(A): return (A[0]+A[3])/2
def prod(*L):
    P=L[0]
    for Q in L[1:]: P=mul(P,Q)
    return P
def rnd():
    q=[random.gauss(0,1) for _ in range(4)]; n=math.sqrt(sum(t*t for t in q)); a,b,c,d=[t/n for t in q]
    return (a+1j*d, 1j*b+c, 1j*b-c, a-1j*d)
def e(z,xi):  # exp(i z xi.sigma/2), z complex
    n=math.sqrt(sum(t*t for t in xi))
    if n==0: return (1,0,0,1)
    w=z*n/2; c=cmath.cos(w); s=1j*cmath.sin(w); h=[t/n for t in xi]
    return (c+s*h[2], s*(h[0]-1j*h[1]), s*(h[0]+1j*h[1]), c-s*h[2])
def rvec(r): 
    v=[random.gauss(0,1) for _ in range(3)]; n=math.sqrt(sum(t*t for t in v)); return [r*t/n for t in v]
I2=(1,0,0,1)
# ---- (A) inequality for the real part, Lemma 3.4
worst=-9; cnt=0
for _ in range(300000):
    xi=rvec(random.random()); xp=rvec(random.random())
    u=random.uniform(-2,2); v=random.uniform(-1,1)
    if random.random()<0.5: # try near-extremal: Z chosen to align
        Z=mul(e(random.uniform(-.3,.3),rvec(1)),I2); Zp=inv(Z)
    else: Z=rnd(); Zp=rnd()
    a=tr2(prod(e(u+1j*v,xi),Z,e(-(u+1j*v),xp),Zp)); b=tr2(prod(e(u,xi),Z,e(-u,xp),Zp))
    q=(sum(t*t for t in xi)+sum(t*t for t in xp))*v*v/2
    if q>1e-6:
        worst=max(worst,(a.real-b.real)/q); cnt+=1
print("A: max (Re tr - tr_real)/(v^2(|xi|^2+|xi'|^2)/2) =",worst,"(must be <=1)",cnt)
# ---- (B) substitution identity with complex z on a (t,x) x Y lattice, d=4
n=4; X=8; M2,M3=2,3
Y=[(p,q) for p in range(M2) for q in range(M3)]
def nb(y,i): return ((y[0]+1)%M2,y[1]) if i==2 else (y[0],(y[1]+1)%M3)
a=2; I1={a+1,a+2}; I2s={2*a+1,2*a+2}
g={y:rnd() for y in Y}; xi={y:rvec(random.random()) for y in Y}
z=(0.3-0.2j,0.7+0.15j)
U={(y,i,t,x):rnd() for y in Y for i in (2,3) for t in range(1,n+1) for x in range(1,X+1)}
f=[{(t,x):(0 if (t==1 or x in (1,X)) else -random.random()) for t in range(1,n+1) for x in range(1,X+1)} for _ in range(2)]
def Ft(t,x): return z[0]*f[0][t,x]+z[1]*f[1][t,x]
W={(y,i,t,x):prod(e(-Ft(t,x),xi[y]),U[y,i,t,x],e(Ft(t,x),xi[nb(y,i)])) for (y,i,t,x) in U}
err=0
for (y,i,t,x) in U:
    yp=nb(y,i)
    # x-bond
    if x<X:
        lhs=tr2(mul(W[y,i,t,x+1],inv(W[y,i,t,x])))
        d=Ft(t,x)-Ft(t,x+1)
        rhs=tr2(prod(e(d,xi[y]),U[y,i,t,x+1],e(-d,xi[yp]),inv(U[y,i,t,x]))); err=max(err,abs(lhs-rhs))
    if t<n:
        lhs=tr2(mul(W[y,i,t+1,x],inv(W[y,i,t,x]))); d=Ft(t,x)-Ft(t+1,x)
        rhs=tr2(prod(e(d,xi[y]),U[y,i,t+1,x],e(-d,xi[yp]),inv(U[y,i,t,x]))); err=max(err,abs(lhs-rhs))
    else:
        zz=z[0] if x in I1 else (z[1] if x in I2s else 0)
        gz=mul(e(zz,xi[y]),g[y]); gzp=mul(e(zz,xi[yp]),g[yp])
        lhs=tr2(prod(gz,W[y,i,1,x],inv(gzp),inv(W[y,i,n,x])))
        d=zz+Ft(n,x)
        rhs=tr2(prod(e(d,xi[y]),mul(mul(g[y],U[y,i,1,x]),inv(g[yp])),e(-d,xi[yp]),inv(U[y,i,n,x]))); err=max(err,abs(lhs-rhs))
def P23(V,y,t,x): return tr2(prod(V[y,2,t,x],V[nb(y,2),3,t,x],inv(V[nb(y,3),2,t,x]),inv(V[y,3,t,x])))
err23=max(abs(P23(W,y,t,x)-P23(U,y,t,x)) for y in Y for t in range(1,n+1) for x in range(1,X+1))
print("B: substitution identity err",err,"  tr U23 invariance (complex z) err",err23)
# ---- (C) direction-2 reading of Lemma 3.6 with twist v at y=0 for x in I
def testC(X,n,M2,M3,bM,bT,I):
    v=rnd()
    sites=[(x,t) for x in range(X) for t in range(n)]
    def w(b,A): return -b*(1-tr2(A).real)
    U2={(s,p,q):rnd() for s in sites for p in range(M2) for q in range(M3)}
    U3={(s,p,q):rnd() for s in sites for p in range(M2) for q in range(M3)}
    # original weight: twist g_y=v at y=(0,0), bonds t=n-1 -> t=0 (site "0" -> "1")
    S=0
    def tw(p,q,x): return v if (p==0 and q==0 and x in I) else I2
    for (x,t) in sites:
        for p in range(M2):
            for q in range(M3):
                for dirn in (0,1):
                    s2=((x+1)%X,t) if dirn==0 else (x,(t+1)%n)
                    for (F,yp) in ((U2,((p+1)%M2,q)),(U3,(p,(q+1)%M3))):
                        A=F[s2,p,q]
                        if dirn==1 and t==n-1: A=prod(tw(p,q,x),A,inv(tw(yp[0],yp[1],x)))
                        S+=w(bM,mul(A,inv(F[(x,t),p,q])))
                S+=w(bT,prod(U2[(x,t),p,q],U3[(x,t),(p+1)%M2,q],inv(U2[(x,t),p,(q+1)%M3]),inv(U3[(x,t),p,q])))
    # reading: layers p; g_p=U2(.,p), with g_{-1} -> g^{-1}
    def V3(p,twisted):
        E=0
        for (x,t) in sites:
            for q in range(M3):
                for dirn in (0,1):
                    s2=((x+1)%X,t) if dirn==0 else (x,(t+1)%n)
                    A=U3[s2,p,q]
                    if twisted and dirn==1 and t==n-1 and x in I:
                        gl=v if q==0 else I2; gr=v if (q+1)%M3==0 else I2
                        A=prod(gl,A,inv(gr))
                    E+=w(bM,mul(A,inv(U3[(x,t),p,q])))
        return E
    def L(g,Phi,Phip,twisted):
        E=0
        for (x,t) in sites:
            for q in range(M3):
                for dirn in (0,1):
                    s2=((x+1)%X,t) if dirn==0 else (x,(t+1)%n)
                    A=g[s2,q]
                    if twisted and dirn==1 and t==n-1 and x in I and q==0: A=mul(v,A)
                    E+=w(bM,mul(A,inv(g[(x,t),q])))
                E+=w(bT,prod(g[(x,t),q],Phip[(x,t),q],inv(g[(x,t),(q+1)%M3]),inv(Phi[(x,t),q])))
        return E
    lay=lambda p:{(s,q):U3[s,p%M2,q] for s in sites for q in range(M3)}
    G=lambda p:{(s,q):U2[s,p%M2,q] for s in sites for q in range(M3)}
    T=0
    # E_v(Phi0,Phi1): V3^{[v]}(0)/2 + L_v(Phi0,Phi1) + V3(1)/2
    T+=V3(0,True)/2+L(G(0),lay(0),lay(1),True)+V3(1%M2,False)/2
    ginv={k:inv(A) for k,A in G(-1).items()}
    T+=V3(0,True)/2+L(ginv,lay(0),lay(-1),True)+V3((-1)%M2,False)/2
    for p in range(1,M2-1):
        T+=V3(p,False)/2+L(G(p),lay(p),lay(p+1),False)+V3(p+1,False)/2
    return abs(S-T),S
for args in ((2,2,2,1),(2,3,3,1),(4,2,4,2),(2,2,3,3),(4,3,2,3)):
    er=testC(*args,1.3,2.7,set(range(args[0]//2)))
    print("C: (X,n,M2,M3)=",args," |log w_orig - log w_read| =",er[0]," (log w=%.2f)"%er[1])
