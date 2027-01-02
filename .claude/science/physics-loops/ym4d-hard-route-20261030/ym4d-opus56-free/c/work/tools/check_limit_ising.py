# Test of Lemma C.6 (b) (one limit state, no condition on the ratios of the sides) on the exactly solvable Ising model on tori.
# d = 2, transfer operators in both directions, F = mean of the two bond energies at a site (|F| <= 1), Kaufman's formula, complex step derivative.
import cmath,math,random
def logZ(K,M,N):
    # returns complex log Z for complex K (principal branch pieces, additive form)
    s2=cmath.sinh(2*K); c2=cmath.cosh(2*K)
    def gam(l):
        if l==0: return 2*K+cmath.log(cmath.tanh(K))
        return cmath.acosh(c2*c2/s2-math.cos(math.pi*l/M))
    def lc(x):  # log 2cosh x
        return x+cmath.log(1+cmath.exp(-2*x)) if x.real>=0 else -x+cmath.log(1+cmath.exp(2*x))
    def ls(x):  # log |2 sinh x| and sign
        if x.real>=0: return x+cmath.log(1-cmath.exp(-2*x)),1
        return -x+cmath.log(1-cmath.exp(2*x)),-1
    a=b=c=e=0; sg=1
    for r in range(M):
        go=gam(2*r+1); ge=gam(2*r)
        a+=lc(N*go/2); b+=ls(N*go/2)[0]
        c+=lc(N*ge/2); t,si=ls(N*ge/2); e+=t; sg*=si
    m=max(a.real,b.real,c.real,e.real)
    S=cmath.exp(a-m)+cmath.exp(b-m)+cmath.exp(c-m)+sg*cmath.exp(e-m)
    return M*N/2*cmath.log(2*s2)-math.log(2)+m+cmath.log(S)
cache={}
def L(K,M,N):
    if M>N: M,N=N,M
    k=(K,M,N)
    if k not in cache:
        h=1e-20; z=logZ(complex(K,h),M,N); cache[k]=(z.real,z.imag/h/(2*M*N))
    return cache[k]
# brute force control of the formula
def brute(K,M,N):
    Z=0;E=0
    for c in range(1<<(M*N)):
        s=[1-2*((c>>i)&1) for i in range(M*N)]; e=0
        for x in range(M):
            for y in range(N):
                e+=s[x*N+y]*(s[((x+1)%M)*N+y]+s[x*N+(y+1)%N])
        w=math.exp(K*e); Z+=w; E+=e*w
    return math.log(Z),E/Z/(2*M*N)
for K,M,N in ((0.3,2,3),(0.2,3,3),(0.35,3,4)):
    b=brute(K,M,N); l=L(K,M,N); assert abs(b[0]-l[0])<1e-10 and abs(b[1]-l[1])<1e-10,(b,l)
print("formula agrees with brute force on 2x3, 3x3, 3x4")
random.seed(5)
def d(K,a,b): return 2*L(K,a,b)[0]-L(K,2*a,b)[0]      # doubling of the first side
cases=viol=0; worst=0; wu=wu2=0; ex=None
for K in (0.05,0.1,0.15,0.2,0.25,0.3,0.33,0.36,0.38):
    for a in range(2,40):
        for b in (a,a+1,2*a,max(2,a//2)):
            if b>60: continue
            u2=max(d(K,a,2*b),d(K,b,2*a))
            if u2<=1/400 and u2>1e-9:
                E1=L(K,2*a,2*b)[1]
                for _ in range(6):
                    Na=random.choice([2*a,2*a+1,3*a,random.randint(2*a,4*a),random.randint(2*a,400)]); Nb=random.choice([2*b,2*b+1,random.randint(2*b,4*b),random.randint(2*b,400)])
                    diff=abs(L(K,Na,Nb)[1]-E1); cases+=1; r=diff/(375*u2); viol+=(r>1)
                    if r>worst: worst=r; ex=(K,a,b,Na,Nb,u2,diff)
                    wu=max(wu,diff/u2); wu2=max(wu2,diff/u2**2)
            # f = 1: side b fixed, direction a grows
            u1=d(K,a,b)
            if 1e-9<u1<=1/100:
                E1=L(K,2*a,b)[1]
                for _ in range(4):
                    Na=random.randint(2*a,400); diff=abs(L(K,Na,b)[1]-E1); cases+=1; r=diff/(75*u1); worst=max(worst,r); viol+=(r>1)
print("cases",cases,"violations",viol,"largest ratio difference/bound %.3g; difference/u %.3g; difference/u^2 %.3g; example"%(worst,wu,wu2),ex)
# control: from the box N° itself (side a, not 2a) the difference is of the order u, so the test sees finite size effects
K,a,b=0.3,5,5
print("control", max(d(K,a,2*b),d(K,b,2*a)), abs(L(K,a,b)[1]-L(K,400,400)[1]), abs(L(K,2*a,2*b)[1]-L(K,400,400)[1]))
