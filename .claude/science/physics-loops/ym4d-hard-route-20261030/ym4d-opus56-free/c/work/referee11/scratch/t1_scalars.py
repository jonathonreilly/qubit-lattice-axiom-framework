# scalar inequalities of Sections 1,2,3.1,6.5,7.3 and the 7.4 version of Lemma 3.1
import math, random
from decimal import Decimal as D, getcontext
getcontext().prec=60
getcontext().Emin=-10**17; getcontext().Emax=10**17
random.seed(1)
# Lemma 1.2: random spectra x_k in [0,1]
bad=0; worst_b=0; worst_c=0
for _ in range(200000):
    m=random.choice([1,2,3,10,100])
    s=10**random.uniform(-6,0)
    x=[random.random()**random.choice([1,3,10])*s for _ in range(m)]
    S=sum(x); S1=sum(t*t for t in x); S2=sum(t**4 for t in x)
    d=2*math.log1p(S)-math.log1p(S1); d1=2*math.log1p(S1)-math.log1p(S2)
    if d<0: bad+=1
    if 0<d<=0.1:
        worst_b=max(worst_b,S/d); worst_c=max(worst_c,d1/d**2)
print("Lemma 1.2: neg d",bad," max S/d",worst_b," max d'/d^2",worst_c)
# extreme for S/d : single... S^2=S' (one eigenvalue): S/d at d=.1
def f(S): return 2*math.log1p(S)-math.log1p(S*S)
lo,hi=0,0.5
for _ in range(100):
    mid=(lo+hi)/2
    if f(mid)<0.1: lo=mid
    else: hi=mid
print("  sup S at d=.1:",lo," ratio",lo/0.1, " 2S^2/d^2",2*lo*lo/0.01)
# Theorem 1 chain
def chain(e):
    s2=2*e+0.6*e*e
    s3=2*s2+0.6*s2*s2
    s4=2*s3+0.6*s3*s3
    s5=0.6*s4*s4
    return s2/e,s3/e,s4/e,s5/e/e,s4
print("Theorem 1 chain at eps=.01:",chain(0.01))
# 2.2, 2.3
z0=2.0**-10; z1=0.6*(2*z0+0.6*z0*z0)**2
print("2.2: zeta1",z1,"<=",2.5*2**-20," 8zeta1",8*z1, " eps bound",2e-5+128*3e-5,"50eps",50*(2e-5+128*3e-5), "log5/2",math.log(5)/2)
# Lemma 3.1 recursion with general seed eps_i<=5^{-2^i}/50 ; independent of M0
five=D(5)
def eps(i): return five**(-(2**i))/50
ok=True; maxa=0;maxb=0;maxc=0;maxmu=0
for b in range(1,8):
    # worst-case recursion for p_l
    p={}
    i=b-1
    e=eps(i)
    s2=2*e+D('0.6')*e*e; s3=2*s2+D('0.6')*s2*s2
    p[i]=s3
    K=14
    for l in range(i,K+3):
        dd=2*p[l]+D('0.6')*p[l]**2
        p[l+1]=D('0.6')*dd**2
    def s(k):
        a1=D('0.54')*p[k]
        a2=D('0.54')*(2*p[k]+D('0.6')*p[k]**2)
        a3=(D('0.54')*p[k-1])**2
        return max(a1,a2,a3)
    for k in range(b,K+1):
        r=s(k)/five**(-(2**k)); maxa=max(maxa,r)
    # (b)
    Dl=eps(b)
    val={b+1:Dl}
    for l in range(b+1,K+1):
        val[l+1]=4*val[l]+6*five**(-(2**l))
    for k in range(b,K+1):
        maxb=max(maxb, val[k+1]/(D(4)**k*five**(-(2**b))))
    # (c) with 2^b>=max(8,4k), k>=b
    if 2**b>=8:
        e=eps(b-1); Dl=2*e+D('0.6')*e*e
        v={b:Dl}
        for l in range(b,K+1):
            v[l+1]=4*v[l]+6*five**(-(2**l))
        for k in range(b,K+1):
            if 2**b>=4*k:
                d2=2*v[k]+2*five**(-(2**k))
                S=D('0.54')*d2
                bound=D(4)**k*five**(-(2**(b-1)))
                assert d2<=D('0.1')
                maxc=max(maxc,S/bound)
                assert bound<=1
                mu=(bound.ln()*2/D(2**b)).exp()   # = mu_1^{M_0}
                maxmu=max(maxmu,mu)
print("3.1(a) max s_k/5^-2^k",float(maxa)," (b) max ratio",float(maxb)," (c) max S/bound",float(maxc)," mu1^{M0}<=",float(maxmu))
# number checks 3.2, 6.5, 7.3
print("log4<=4(log5-1):",math.log(4),4*(math.log(5)-1))
print("1-rho>=.9/R at R=8:",8*(1-math.exp(-1/8)))
print("quotient at .45:",0.55/-math.log(.45)," .95*.688",.95*.688," .65*1.4",.65*1.4)
print("kappa_j lower: 1-.5/.95=",1-.5/.95)
print("7.3: log2/10",math.log(2)/10," .069/8",.069/8,"  .069/5.66",.069/5.66," sqrt32",math.sqrt(32))
print("b(k)<=k-1 for k>=", next(k for k in range(1,50) if all(2**math.floor(math.log2(8*j-1e-9))<=2**(j-1) for j in range(k,200))))
