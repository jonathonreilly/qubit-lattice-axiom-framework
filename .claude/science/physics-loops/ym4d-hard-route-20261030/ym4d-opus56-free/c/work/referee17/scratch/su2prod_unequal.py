# SU(2), d=4 with beta_01=bL, beta_23=bT, all other plane couplings 0 : exactly solvable.
# log Z(n) = extensive + n2 n3 log z_L(n0 n1) + n0 n1 log z_T(n2 n3), z(A)=sum_l r_l^A, r_l=I_l(b)/I_1(b)
# d=3 : only beta_01 (n3 := 1 , bT=0)
import random, sys
from math import exp, log, log1p, expm1, inf, fabs, floor
def ratios(b, lmax=60):
    if b==0: return [0.0]*(lmax-1)
    # ln I_l by series
    def I(l):
        t=1.0
        for i in range(1,l+1): t*= (b/2)/i
        s=0.0; k=0; x=t
        while True:
            s+=x
            k+=1
            x*= (b/2)**2/(k*(k+l))
            if x<= s*1e-18: break
        return s
    i1=I(1)
    return [I(l)/i1 for l in range(2,lmax+1)]
class Model:
    def __init__(s,n,bL,bT,d=4):
        s.n=n; s.d=d; s.rL=[r for r in ratios(bL) if r>0]; s.rT=[r for r in ratios(bT) if r>0] if d==4 else []
    def S(s,rr,A):   # z(A)-1
        t=0.0
        for r in rr:
            x=r**A
            t+=x
            if x<t*1e-18: break
        return t
    def Sodd(s,rr,A): # sum over half-integer spins (l even): rr[0]=l2
        t=0.0
        for i in range(0,len(rr),2):
            x=rr[i]**A; t+=x
            if x<t*1e-18: break
        return t
    def di(s,i,N):
        A=N[0]*N[1]; B=N[2]*N[3]
        if i<2: return B*(2*log1p(s.S(s.rL,A))-log1p(s.S(s.rL,2*A)))
        return A*(2*log1p(s.S(s.rT,B))-log1p(s.S(s.rT,2*B)))
    def Si(s,i,N):
        A=N[0]*N[1]; B=N[2]*N[3]
        if i<2: return expm1(B*log1p(s.S(s.rL,A)))
        return expm1(min(700,A*log1p(s.S(s.rT,B))))
    def g01(s,N):
        A=N[0]*N[1]; B=N[2]*N[3]
        z1=s.S(s.rL,A); od=s.Sodd(s.rL,A)
        return -B*log1p(-2*od/(1+z1))
    def o01(s,N): return -expm1(-s.g01(N))/2
    def cR(s,N,R): # Polyakov lines in direction 0, distance R in direction 1
        A=N[0]; L=N[1]; rr=[1.0]+s.rL; z=1+s.S(s.rL,A*L); t=0.0
        for l in range(len(rr)):
            for lp in (l-1,l+1):
                if 0<=lp<len(rr): t+= rr[l]**(A*(L-R))*rr[lp]**(A*R)
        return t/4/z
    def W(s,N,T,R):
        A=N[0]*N[1]; a=T*R; rr=[1.0]+s.rL; z=1+s.S(s.rL,A); t=0.0
        for l in range(len(rr)):
            for lp in (l-1,l+1):
                if 0<=lp<len(rr): t+= rr[l]**(A-a)*rr[lp]**a*(lp+1)/(l+1)
        return t/2/z
    def eps(s,N,dirs):
        m=0
        for i in dirs:
            M=[2*x for x in N]; 
            for j in range(4):
                if j not in dirs: M[j]=N[j]
            M[i]=N[i]
            m=max(m,s.di(i,M))
        return m
def solve(f,target,lo=0.0,hi=60.0):
    for _ in range(200):
        mid=(lo+hi)/2
        if f(mid)>target: hi=mid
        else: lo=mid
    return lo
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
ntest=int(sys.argv[2]) if len(sys.argv)>2 else 200
worst={}
def rec(name,lhs,rhs,info):
    if rhs<1e-290: return
    r=lhs/rhs
    w=worst.get(name,(0,0,None))
    worst[name]=(max(w[0],r) , w[1]+1, info if r>w[0] else w[2])
for it in range(ntest):
    d=random.choice([3,4])
    n=[random.choice([1,1,1,2,3,5,7,13,24,41]) for _ in range(4)]
    if d==3: n[3]=1
    dirs=list(range(d))
    tgt=0.01*random.choice([1.0,1.0,random.random(),10**(-3*random.random())])
    full=[2*x for x in n]
    if d==3: full[3]=1
    def f0(b):
        M=Model(n,b,0.0,d); N=list(full); N[0]=n[0]; N1=list(full); N1[1]=n[1]
        return max(M.di(0,N),M.di(1,N1))
    bL=solve(f0,tgt*0.999999)
    if d==4:
        def f2(b):
            M=Model(n,0.0,b,d); N=list(full); N[2]=n[2]
            return M.di(2,N)
        bT=solve(f2,tgt*random.choice([0.999999,random.random()]))
    else: bT=0.0
    M=Model(n,bL,bT,d)
    e=M.eps(n,dirs)
    assert e<=0.01
    q=50*e
    if random.random()<0.3: q=min(0.5,q*random.uniform(1,3))
    def bx(a): return [2**a[mu]*n[mu] if mu<d else 1 for mu in range(4)]
    def Q(p): return q**(2**p)
    info=(d,n,round(bL,4),round(bT,4),q)
    # Theorem 6(b)
    for k in range(1,5):
        N=bx([k]*4)
        rec("Thm6b twist g<=0.03q^", M.g01(N), 0.03*q**(N[0]*N[1]/(2*n[0]*n[1])),info+(k,))
        lam=M.rL[0]**N[1]
        rec("Thm6b flux energy", lam, q**(N[1]/(2*n[0]*n[1])),info+(k,))
        for T in sorted(set([1,2,3,N[0]//4 or 1,N[0]//2])&set(range(1,N[0]//2+1))):
            for R in sorted(set([1,2,3,N[1]//4 or 1,N[1]//2])&set(range(1,N[1]//2+1))):
                if T*R>60 and (T!=N[0]//2 or R!=N[1]//2): continue
                rec("Thm6b loop finite 3e^", abs(M.W(N,T,R)), 3*q**(T*R/(2*n[0]*n[1])),info+(k,T,R))
                rec("C.5b", abs(M.W(N,T,R)), 8**(T/N[0])*M.o01(N)**(T*R/(N[0]*N[1])),info+(k,T,R))
        for R in range(1,N[1]//2+1):
            rec("C.5a", M.cR(N,R), 2*M.o01(N)**(R/N[1]), info+(k,R))
    rec("Thm6b loop inf", M.rL[0], q**(1/(2*n[0]*n[1])), info)
    # C.3, C.4
    for k in range(1,5):
        for m in range(1,5):
            for p in range(max(k,m),k+m+2):
                rec("C.4", M.o01(bx([k,m,p,p])), 0.01*q**(2**(k+m-1)), info+(k,m,p))
            for p in range(m+1,m+5):
                if m>=k: rec("C.3c m>=k", M.di(1,bx([k,m,p,p])), 0.0041*4**(p-m-1)*Q(m), info+(k,m,p))
                elif m==k-1: rec("C.3c m=k-1", M.di(1,bx([k,m,p,p])), 0.0201*4**(p-m-1)*Q(m), info+(k,m,p))
        rec("Ce", M.o01(bx([k,k,2*k+2,2*k+2])), 0.036*q**(2**(2*k-1)), info+(k,))
        for m in range(max(k-1,0),k+3):
            x=0
            for i in range(1,d):
                a=[m+1]*4; a[0]=k; a[i]=m; x=max(x,M.di(i,bx(a)))
            rec("C.3a", x, (0.02 if m==k-1 else 0.004)*Q(m), info+(k,m))
    # positive temperature
    for L in [random.randint(2*n[0],14*n[0]) for _ in range(3)]:
        k=0
        while 2**(k+1)*n[0]<=L: k+=1
        assert k>=1 and 2**k*n[0]<=L<2**(k+1)*n[0]
        def bl(a): 
            b=bx([0]+a); b[0]=L; return b
        def X(m): return q**(2**(m-1)*L/n[0])
        xL={}
        for m in range(k,k+4):
            x=0
            for i in range(1,d):
                a=[m+1]*3; a[i-1]=m; x=max(x,M.di(i,bl(a)))
            xL[m]=x
            rec("Step1 x^L", x, 0.035*Q(m), info+(L,m))
            for p in range(m+1,m+5): rec("Step1 d1", M.di(1,bl([m,p,p])), 0.036*4**(p-m-1)*Q(m), info+(L,m,p))
        for m in range(k+1,k+4):
            for p in range(m-1,m+4):
                y=max(M.di(2,bl([m,p,p+1])), M.di(3,bl([m,p+1,p])) if d==4 else 0)
                c=0.035 if p==m-1 else (0.003 if p==m else 3e-5)
                rec("Step1 y^L", y, c*Q(p), info+(L,m,p))
        for m in range(k,k+4):
            N=bl([m,k+m+2,k+m+2])
            rec("Step2 Cf", M.o01(N), 0.037*X(m), info+(L,m))
        for R in range(1,9):
            rec("Thm6c line pairs", M.rL[0]**(L*R)/4, 2*q**(L*R/(2*n[0]*n[1])), info+(L,R))
            for T in sorted(set([1,2,L//2,L-1])&set(range(1,L))):
                rec("Thm6c rect", M.rL[0]**(T*R), 8**(T/L)*q**(T*R/(2*n[0]*n[1])), info+(L,T,R))
        # C.2/C.6 : u(N00)<=4u with odd sides, with N0 = n
    for _ in range(5):
        N0=[random.randint(1,4)*x for x in n]
        if d==3: N0[3]=1
        u=M.eps(N0,dirs)
        if u<=4**(1-d)/100 and u>0:
            j=random.randrange(d); N00=list(N0); N00[j]=random.randint(2*N0[j],4*N0[j]-1)
            rec("C.6 u(N00)<=4u", M.eps(N00,[i for i in dirs if i!=j]), 4*u, info+(N0,N00))
    # remark on long transverse side: direction 2
    for _ in range(5):
        N=bx([random.randint(0,3) for _ in range(4)]); Mm=random.randint(1,6); Mp=random.randint(2*Mm,20*Mm)
        def at(v): 
            b=list(N); b[2]=v; return b
        rec("remark long side", M.g01(at(Mp)), (Mp/Mm-1)*(M.g01(at(2*Mm))+M.Si(2,at(Mm))), info+(N,Mm,Mp))
for k in sorted(worst): print("%-26s worst ratio %.6f   cases %6d   at %s"%(k,worst[k][0],worst[k][1],worst[k][2]))
