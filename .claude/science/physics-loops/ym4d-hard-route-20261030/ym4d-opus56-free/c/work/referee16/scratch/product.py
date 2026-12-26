# d=4, only beta_01 and beta_23 nonzero (or d=3, only beta_01): products of 2d gauge theories; everything exact by characters.
# Z(N)= z_a(N0 N1)^(N2 N3) * z_b(N2 N3)^(N0 N1).
import math, random, sys
random.seed(12345)
def bessel_ratios(b, nmax, su2):
    # SU2: r_j=I_{2j+1}/I_1 ; U1: I_n/I_0 (n and -n)
    def I(n,x):
        s=0.0; t=math.exp(n*math.log(x/2)-math.lgamma(n+1)) if x>0 else (1.0 if n==0 else 0.0)
        k=0
        while True:
            s+=t; k+=1; t*= (x/2)**2/(k*(k+n))
            if t<1e-18*s: break
        return s
    if su2: base=I(1,b); return [I(n+1,b)/base for n in range(1,nmax+1)]
    base=I(0,b); return [I(n,b)/base for n in range(1,nmax+1)]
class G2:
    def __init__(s,b,su2):
        s.su2=su2; s.r=[x for x in bessel_ratios(b,14,su2) if x>1e-30] if b>0 else []; s.mult=1 if su2 else 2
    def S(s,A): return s.mult*math.fsum(x**A for x in s.r)
    def O(s,A): return s.mult*math.fsum(x**A for i,x in enumerate(s.r) if i%2==0)   # odd sector
    def l(s,A): return math.log1p(s.S(A))
    def dl(s,A): # 2l(A)-l(2A) = log[(1+S)^2/(1+S')], S'=S(2A)
        S=s.S(A); Sp=s.S(2*A); return math.log1p((2*S+S*S-Sp)/(1+Sp))
    def g2(s,A): # log z/z^tw
        Z=1+s.S(A); return -math.log1p(-2*s.O(A)/Z)
    def lam(s,i): return 1.0 if i==0 else (s.r[i-1] if i-1<len(s.r) else 0.0)
    def W(s,A,a): # Wilson loop of area a on torus of area A, fundamental, normalised
        n=len(s.r)
        if s.su2:
            num=0.0
            for i in range(0,n+1):
                for j in (i-1,i+1):
                    if 0<=j<=n: num+=0.5*(j+1)/(i+1)*s.lam(i)**(A-a)*s.lam(j)**a
            return num/(1+s.S(A))
        num=0.0
        for i in range(-n,n+1):
            j=i+1
            if abs(j)<=n: num+=s.lam(abs(i))**(A-a)*s.lam(abs(j))**a
        return num/(1+s.S(A))
    def c(s,N0,N1,R): # Polyakov correlator
        n=len(s.r); num=0.0
        if s.su2:
            for i in range(0,n+1):
                for j in (i-1,i+1):
                    if 0<=j<=n: num+=0.25*s.lam(i)**(N0*(N1-R))*s.lam(j)**(N0*R)
            return num/(1+s.S(N0*N1))
        for i in range(-n,n+1):
            j=i+1
            if abs(j)<=n: num+=s.lam(abs(i))**(N0*(N1-R))*s.lam(abs(j))**(N0*R)
        return num/(1+s.S(N0*N1))
class Th:
    def __init__(s,d,ba,bb,su2): s.d=d; s.a=G2(ba,su2); s.b=G2(bb if d==4 else 0.0,su2); s.su2=su2
    def d_(s,i,N):
        if s.d==3: N=(N[0],N[1],N[2],1)
        if i<2: return N[2]*N[3]*s.a.dl(N[0]*N[1])
        return N[0]*N[1]*s.b.dl(N[2]*N[3]) if s.d==4 else 0.0
    def g(s,N):
        t=N[2]*(N[3] if s.d==4 else 1); return t*s.a.g2(N[0]*N[1])
    def o(s,N): return -math.expm1(-s.g(N))/2
def eps(th,n): return max(th.d_(i,tuple(n[j] if j==i else 2*n[j] for j in range(th.d))) for i in range(th.d))
worst={}; cnt={}
def rec(name,val,bound,info):
    if bound==0: r=0.0 if val<=0 else float('inf')
    else: r=val/bound
    cnt[name]=cnt.get(name,0)+1
    if name not in worst or r>worst[name][0]: worst[name]=(r,info)
def tune(d,n,su2,target,both):
    # find beta_a with eps=target ; beta_b chosen as fraction
    lo,hi=1e-3,60.0
    f=random.choice([0.0,0.3,0.7,1.0]) if (both and d==4) else 0.0
    def e(b): return eps(Th(d,b,f*b,su2),n)
    if e(hi)<target or e(lo)>target: return None
    for _ in range(70):
        mid=(lo+hi)/2
        if e(mid)>target: hi=mid
        else: lo=mid
    return Th(d,lo,f*lo,su2)
ntheories=0
T0=int(sys.argv[1])
while ntheories<T0:
    d=random.choice([3,4]); su2=random.random()<0.6
    mx=random.choice([2,4,7]); n=tuple(random.randint(1,mx) for _ in range(d))
    th=tune(d,n,su2,random.choice([0.00999999,0.00999999,3e-3,1e-4]),True)
    if th is None: continue
    ntheories+=1
    e=eps(th,n); q=50*e; Qp=lambda p:q**(2.0**p)
    info=(d,'SU2' if su2 else 'U1',n,'eps=%.3g'%e)
    box=lambda *a: tuple(2**a[i]*n[i] for i in range(d))
    B=lambda k,m,p,r: box(k,m,p,r) if d==4 else box(k,m,p)
    for k in range(1,5):
        for m in range(k-1,6):
            for i in range(1,d):
                a=[m+1]*d; a[0]=k; a[i]=m
                rec('C3a',th.d_(i,box(*a)),(0.02 if m==k-1 else 0.004)*Qp(m),(info,k,m,i))
        for m in range(k,6):
            for p in range(m-1,8):
                y=max(th.d_(2,B(k,m,p,p+1)), th.d_(3,B(k,m,p+1,p)) if d==4 else 0)
                rec('C3b',y,(0.02 if p==m-1 else 0.001 if p==m else 3e-6)*Qp(p),(info,k,m,p))
        for m in range(max(1,k-1),6):
            for p in range(m+1,m+7):
                rec('C3c',th.d_(1,B(k,m,p,p)),(0.0041 if m>=k else 0.0201)*4**(p-m-1)*Qp(m),(info,k,m,p))
        for m in range(1,6):
            for p in range(max(k,m),k+m+2):
                rec('C4',th.o(B(k,m,p,p)),0.01*q**(2.0**(k+m-1)),(info,k,m,p))
        rec('Ce',th.o(B(k,k,2*k+2,2*k+2)),0.036*q**(2.0**(2*k-1)),(info,k))
        # Theorem 6(b) finite volume on 2^k n
        N=box(*([k]*d)); s=math.log(1/q)/(2*n[0]*n[1]); F=3.0 if su2 else 2.0
        rec('6b twist',th.g(N),0.03*math.exp(-s*N[0]*N[1]),(info,k))
        for T in range(1,N[0]//2+1):
            for R in range(1,N[1]//2+1):
                rec('6b loop finite',abs(th.a.W(N[0]*N[1],T*R)),F*math.exp(-s*T*R),(info,k,T,R))
                lam=th.a.lam(1) if su2 else th.a.lam(1)
                rec('6b loop infinite',lam**(T*R),math.exp(-s*T*R),(info,T,R))
    # C.5 on arbitrary tori
    for _ in range(20):
        N=tuple(random.randint(1,12) for _ in range(d))
        o=th.o(N)
        for R in range(1,N[1]//2+1):
            c=th.a.c(N[0],N[1],R); rec('C5a',c,(2 if su2 else 3)*o**(R/N[1]),(info,N,R))
            if c<0: print("NEG c",info,N,R)
            for T in range(1,N[0]):
                dl=2 if su2 else 1; pre=8.0 if su2 else 3.0
                rec('C5b',abs(th.a.W(N[0]*N[1],T*R)),pre**(T/N[0])*o**(T*R/(N[0]*N[1])),(info,N,T,R))
        # C.1(d), (Cc), 1.3
        for i in range(2,d):
            E=lambda c: tuple(N[j]*(c if j==i else 1) for j in range(d))
            rec('C1d',th.g(E(4)),3*th.g(E(2))+th.d_(i,N),(info,N,i))
    # (c): side L
    for L in sorted(set([2*n[0],2*n[0]+1,3*n[0],4*n[0]-1,4*n[0],5*n[0]+1,7*n[0]])):
        if L<2*n[0]: continue
        k=int(math.floor(math.log2(L/n[0])+1e-12))
        LB=lambda m,p,r: (L,2**m*n[1],2**p*n[2])+((2**r*n[3],) if d==4 else ())
        for m in range(k,k+4):
            for i in range(1,d):
                b=[m+1]*(d-1); b[i-1]=m
                NN=(L,)+tuple(2**b[j]*n[j+1] for j in range(d-1))
                rec('xL',th.d_(i,NN),0.035*Qp(m),(info,L,k,m,i))
            for p in range(m+1,m+6): rec('d1L',th.d_(1,LB(m,p,p)),0.036*4**(p-m-1)*Qp(m),(info,L,k,m,p))
            X=q**(2.0**(m-1)*L/n[0])
            rec('Cf',th.o(LB(m,k+m+2,k+m+2)),0.037*X,(info,L,k,m))
        s=math.log(1/q)/(2*n[0]*n[1])
        for R in range(1,8): rec('6c',th.a.lam(1)**(L*R)*(0.25 if su2 else 1),(2 if su2 else 3)*math.exp(-s*L*R),(info,L,R))
    # C.6 (b): plaquette in plane (0,1), all d directions or a random subset
    for _ in range(10):
        K=random.randint(0,2); No=tuple(2**K*x for x in n); f=random.randint(1,d); Dset=random.sample(range(d),f)
        u=max(th.d_(i,tuple(No[j] if j==i else (2*No[j] if j in Dset else No[j]) for j in range(d))) for i in Dset)
        if u>4.0**(1-f)/100: continue
        N1=tuple(2*No[j] if j in Dset else No[j] for j in range(d))
        N=tuple((random.choice([2*No[j],2*No[j]+1,3*No[j],5*No[j]+3,17*No[j],random.randint(2*No[j],40*No[j])]) if j in Dset else No[j]) for j in range(d))
        FN=th.a.W(N[0]*N[1],1) ; F1=th.a.W(N1[0]*N1[1],1)
        rec('C6b plaquette',abs(FN-F1),25*(4**f-1)*u,(info,No,Dset,N))
        # (Cc)
        i,j=random.sample(range(d),2); Np=list(No); Np[j]=random.randint(No[j],9*No[j])
        A=lambda M: th.d_(i,tuple(M))
        # S_j(N): eigenvalues of T_j to the power N_j
        def Sj(M,j):
            M4=tuple(M)+((1,) if d==3 else ())
            if j<2: return math.expm1(M4[2]*M4[3]*th.a.l(M4[0]*M4[1]))
            if d==3: return 0.0
            return math.expm1(M4[0]*M4[1]*th.b.l(M4[2]*M4[3]))
        EiN=list(No); EiN[i]*=2
        rec('Cc',A(Np),Np[j]/No[j]*(A(No)+Sj(EiN,j))+2*Sj(No,j),(info,No,i,j,Np[j]))
print("theories",ntheories)
for k in worst: print("%-18s cases %8d worst value/bound %.5g  at %s"%(k,cnt[k],worst[k][0],worst[k][1]))
