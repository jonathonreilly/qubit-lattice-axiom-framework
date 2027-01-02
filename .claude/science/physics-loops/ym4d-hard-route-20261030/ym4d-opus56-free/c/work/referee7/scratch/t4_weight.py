# Lemma 4.1 on SU(2): r_j=I_{2j+1}/I_1 by backward recurrence; moments of |v| under p^{(n)} from exact character integrals
from math import *
def ratios(x,N):   # rho[nu]=I_{nu+1}/I_nu, nu=0..N, by the continued fraction started far out
    K=N+int(20+3*sqrt(x)*6)+60; rho=[0.0]*(K+2)
    rho[K+1]=0.0
    for nu in range(K,-1,-1): rho[nu]=1.0/(2*(nu+1)/x+rho[nu+1])
    return rho[:N+1]
def J2(m2): # int_0^{2pi} th^2 cos(m th), m=m2/2
    if m2==0: return 8*pi**3/3
    m=m2/2; c=(-1)**m2; return 4*pi*c/m**2
def J4(m2):
    if m2==0: return (2*pi)**5/5
    m=m2/2; c=(-1)**m2; return 32*pi**3*c/m**2-48*pi*c/m**4
def setup(x):
    N=int(12*sqrt(x))+60
    rho=ratios(x,N); r=[1.0]
    for t in range(1,N): r.append(r[-1]*rho[t])   # r[t], t=2j ; r_j=prod_{nu=1}^{2j} I_{nu+1}/I_nu
    return r
def mom(r,n,J):
    return fsum((t+1)*r[t]**n*(J(t)-J(t+2))/(2*pi) for t in range(len(r)))
wc=9;C1=C2=C3=0
print(" beta_L     n   x*beta_L   varpi*beta_L  (n varpi-m2)*b^2/n^2   m2*b/n    m4*b^2/n^2")
for x in (5,6,8,12,20,50,200,1000,10000):
    r=setup(x); vp=mom(r,1,J2)
    # direct quadrature check of varpi
    Nq=20000; num=den=0
    for i in range(Nq):
        th=(i+.5)*2*pi/Nq; w=exp(-x*(1-cos(th/2)))*sin(th/2)**2; num+=th*th*w; den+=w
    assert abs(num/den-vp)<1e-6*vp+1e-9,(x,num/den,vp)
    for t in range(1,len(r)):
        j=t/2
        assert 1-r[t]<=j*(j+1)*vp/6+1e-12
        assert r[t]<=r[1]**t*(1+1e-12)
        if t>1: assert r[t]/r[t-1]<=r[t-1]/(r[t-2])*(1+1e-13)
    X=(1-r[1])*x; wc=min(wc,X); assert r[1]<=exp(-1.4/x)
    n=1
    while n<=64*x:
        m2=mom(r,n,J2); m4=mom(r,n,J4)
        a=(n*vp-m2)*x*x/n/n; b=m2*x/n; c=m4*x*x/n/n
        C1=max(C1,a);C2=max(C2,b);C3=max(C3,c)
        if n in(1,4,64,1024): print("%7g %5d  %8.5f   %8.5f       %9.5f        %9.5f  %9.5f"%(x,n,X,vp*x,a,b,c))
        n*=2
print("min of x*beta_L over beta_L>=5 grid:",wc,"  observed constants in (d):",C1,C2,C3)
print("fine scan of beta_L(1-r_1/2) on [5,400]:",min(((1-setup(5+i*0.05)[1])*(5+i*0.05),5+i*0.05) for i in range(0,7900,5)))
