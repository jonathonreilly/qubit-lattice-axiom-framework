# Row 2335 falsifiers. Exact rational arithmetic (fractions); the last block is floating point (guide only).
from fractions import Fraction as F
import random, math
c = F(516,515); s = F(1,32768); d = F(1,515)
print("== two-state lag kernel, eigenvalues 1,u: C_n = (1+u^n)/2 ==")
def Q2(u,m): return (1+u)*(1+u**(2*m-1))/(1+u**m)**2
for u in [F(1,2),F(9,10),F(99,100),F(999,1000)]:
    C=lambda n:(1+u**n)/2
    for m in range(1,7):
        assert C(1)*C(2*m-1)/C(m)**2==Q2(u,m)
    q=[Q2(u,m) for m in range(1,40)]
    assert q[0]==1 and all(q[i]<=q[i+1] for i in range(len(q)-1)) and q[-1]<=1+u
    # sandwich  (1+R_k)/(1+R_mk)^2 <= Q_m <= 1+R_k   with R_nk=u^n
    assert all((1+u)/(1+u**m)**2<=Q2(u,m)<=1+u for m in range(1,40))
    print("u=%s  Q_2=%.6f Q_8=%.6f Q_39=%.6f  1+R_k=%.6f ; first m with Q_m>516/515: %s"%(u,q[1],q[7],q[-1],1+u,next((m+1 for m,x in enumerate(q) if x>c),None)))
print("fixed m, u->1: Q_m-1 at u=1-1e-6:",[float(Q2(1-F(1,10**6),m)-1) for m in (2,4,16)]," (R_k=u≈1: a finite-m 'upper' test would pass a bad chain)")
print("== 17-state control of row 2333: q=2^-17, u=2^-10 at lag k ==")
q=F(1,2**17); u=F(1,2**10)
pi0=1-q; pir=q/16
def pdiag(pi,v): return 1-v+v/pi          # normalized diagonal p_t(x,x) with eigenvalue v
Rk0=pdiag(pi0,u)-1; Rkr=pdiag(pir,u)-1
print("R_k(common)=%s (<1/515: %s)  R_k(rare)=%s (>1/515: %s)"%(Rk0,Rk0<d,Rkr,Rkr>d))
for name,v in (("k",u),("2k",u*u)):
    tot=1+16*v
    rare=16*pir*pdiag(pir,v)/tot
    print("period %s: alpha(A)=%s  <=1/32768: %s ; theta=%s"%(name,rare,rare<=s,16*v))
# cylinder test on the 17-state chain: C_n(x) ∝ pi(x) p_{nk}(x,x)
for nm,pi in (("common",pi0),("rare",pir)):
    Cn=lambda n: pi*pdiag(pi,u**n)
    Q=[Cn(1)*Cn(2*m-1)/Cn(m)**2 for m in range(1,8)]
    assert Q[0]==1 and all(Q[i]<=Q[i+1] for i in range(6)) and Q[-1]<=pdiag(pi,u)
    print(nm,"Q_2..Q_4 =",[float(x) for x in Q[1:4]],"limit",float(pdiag(pi,u)),"Q_2>516/515:",Q[1]>c)
print("  => lower test at m=2 under the 2k law already returns the exact alpha_2k(A) here; under the k law it returns the failing 419635/27262976.")
print("== random positive spectral measures: monotonicity and sandwich (exact) ==")
random.seed(2335)
for trial in range(300):
    n=random.randint(2,7)
    lam=[F(1)]+[F(random.randint(0,999),1000) for _ in range(n-1)]
    w=[F(random.randint(1,1000),1000) for _ in range(n)]
    C=lambda t: sum(wi*l**t for wi,l in zip(w,lam))
    R=lambda t: C(t)/w[0]-1
    r=[C(t+1)/C(t) for t in range(1,30)]
    assert all(r[i]<=r[i+1] for i in range(len(r)-1))
    Q=[C(1)*C(2*m-1)/C(m)**2 for m in range(1,15)]
    assert Q[0]==1 and all(Q[i]<=Q[i+1] for i in range(13)) and Q[-1]<=1+R(1)
    for m in range(1,15):
        assert Q[m-1]==(1+R(1))*(1+R(2*m-1))/(1+R(m))**2
        assert (1+R(1))<=Q[m-1]*(1+R(m))**2
        assert Q[-1]*1<= Q[m-1]*(1+R(m))**2
print("300 random trials passed")
print("== rational constants ==")
delta=F(281609,4345181175)
print("delta=theta(2k) ceiling from H4:",float(delta)," 8delta/(1+delta)=",8*delta/(1+delta),float(8*delta/(1+delta)))
print("8delta/(1+delta) < 1/1928:",8*delta/(1+delta)<F(1,1928))
t=F(1,16875521); print("515t+t^2<=1/32768 at t=1/16875521:",515*t+t*t<=s, " fails at 1/16875520:",515*F(1,16875520)+F(1,16875520)**2<=s)
# later-crossing price: eps=(516/515)^(1/4)-1 ; use rational lower bound eps0=1/2063
e0=F(1,2063); print("(1+1/2063)^4 <= 516/515:",(1+e0)**4<=c, " (1+1/2062)^4<=516/515:",(1+F(1,2062))**4<=c)
t2=F(1,135266304); print("(1+2063)*t2 <= 1/65536 at t2=1/(2064*65536)=1/%d: %s"%(2064*65536,2064*F(1,2064*65536)<=F(1,65536)))
print("== 2D SU(2) Wilson circle (exact characters; floating point guide, a scalar control only) ==")
def bessel_ratio(n,b,terms=200):
    def I(n):
        x=b/2; t=x**n/math.factorial(n); s_=t
        for m in range(1,terms):
            t*=x*x/(m*(m+n)); s_+=t
        return s_
    return I(n)/I(1)
def chi(n,th): return math.sin(n*th)/math.sin(th)
for beta,area in ((2.0,4),(4.0,8),(8.0,16)):
    a=[bessel_ratio(n,beta) for n in range(1,60)]   # a[0]=1 (trivial rep n=1)
    def Cn(nn,th): return sum(a[n-1]**(nn*area)*chi(n,th)**2 for n in range(1,60))
    worst=0;bad=0.0;tot=0.0;N=4000
    for i in range(N):
        th=(i+0.5)*math.pi/N; wgt=math.sin(th)**2
        Q=[Cn(1,th)*Cn(2*m-1,th)/Cn(m,th)**2 for m in range(1,6)]
        assert all(Q[j]<=Q[j+1]+1e-12 for j in range(4)) and Q[-1]<=Cn(1,th)+1e-9
        dens=wgt*Cn(2,th); tot+=dens
        if Cn(1,th)>516/515: bad+=dens
    print("beta=%.1f lag area=%d: theta(k)=%.3e alpha_2k(A)=%.3e"%(beta,area,sum(x**area for x in a[1:]),bad/tot))
