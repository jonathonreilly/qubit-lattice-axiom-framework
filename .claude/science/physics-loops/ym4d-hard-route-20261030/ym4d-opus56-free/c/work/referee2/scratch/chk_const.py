# Elementary constants, Sections 1-3 and Lemma 4.1 (Bessel functions, moments)
import math, random
random.seed(1)
print("== 1.2 constants ==")
print("e^0.1-1 =", math.exp(.1)-1, " bound S<=", 1.0113*1.0518/2, " 2*0.54^2=", 2*.54**2)
# adversarial test of 1.2 (b),(c),(a)
worst_b=0; worst_c=0; mn=1e9
for _ in range(400000):
    m=random.randint(1,6)
    xs=[random.random()**random.choice([1,3,8,20])*random.choice([1,.3,.1,.03]) for _ in range(m)]
    S=sum(xs);S1=sum(x*x for x in xs);S2=sum(x**4 for x in xs)
    d=2*math.log(1+S)-math.log(1+S1); d1=2*math.log(1+S1)-math.log(1+S2)
    mn=min(mn,d)
    if 0<d<=.1:
        worst_b=max(worst_b,S/d); worst_c=max(worst_c,d1/d**2)
print("sup S/d (must be <=.54):",worst_b," sup d'/d^2 (<=.6):",worst_c," min d:",mn)
print("== Theorem 1 chain ==")
e=.01
s2=2*e+.6*e*e; s3=2*2.006*e+.6*(2.006*e)**2; s4=2*4.04*e+.6*(4.04*e)**2; s5=.6*(8.2*e)**2
print(s2/e,s3/e,s4/e,s5/e**2)
print("== 2.2/2.3 ==")
z0=2**-10
print("2+.6 z0 =",2+.6*z0," zeta1/zeta0^2 <=",.6*2.001**2," 8 zeta1 <=",8*2.5*2**-20)
eps=2e-5+128*3e-5
print("eps(face) <=",eps," 50 eps =",50*eps," log(1/(50eps)) =",math.log(1/(50*eps)), "log5/2=",math.log(5)/2)
print("== 3.1 ==")
print("4.04/50=",4.04/50," /5=",4.04/50/5," 2.5*.081=",2.5*.081," .21/2.5=",.21/2.5, " .6*2.02^2=",.6*2.02**2)
def s_bound(b,k):  # check (b),(c) with worst values
    M=2**b
    l5=math.log(5)
    D=math.exp(-M*l5)/50
    for l in range(b+1,k+1):
        D=4*D+6*math.exp(-2**l*l5)
    rb=D/(4**k*math.exp(-M*l5))
    D2=2.006/50*math.exp(-M/2*l5)
    for l in range(b,k):
        D2=4*D2+6*math.exp(-2**l*l5)
    d2=2*D2+2*math.exp(-2**k*l5)
    rc=d2/(.06*4**k*math.exp(-M/2*l5))
    return rb,rc
mb=mc=0
for b in range(1,8):
    for k in range(b,40):
        if 2**b*math.log(5)>600: continue
        rb,rc=s_bound(b,k)
        mb=max(mb,rb)
        if 2**b>=max(8,4*k): mc=max(mc,rc)
print("(b): max ratio lhs/rhs =",mb,"  (c): max ratio d2/(.06 4^k 5^{-M/2}) =",mc)
print("3.2: log4=",math.log(4)," 4(log5-1)=",4*(math.log(5)-1)," 2(log5-1)=",2*(math.log(5)-1))
print("1-e^{-1/R} >= .9/R at R=8:",8*(1-math.exp(-1/8)))
print("log5/5=",math.log(5)/5)
print("== Lemma 4.1 ==")
def besI(nu,x):
    # scaled e^{-x} I_nu(x) by numerical integration (integer nu): (1/pi) int e^{x(cos t -1)} cos(nu t) dt
    N=4000
    if x>50: N=20000
    h=math.pi/N
    s=0.5*(1+math.exp(-2*x)*math.cos(nu*math.pi))
    for i in range(1,N):
        t=i*h
        a=x*(math.cos(t)-1)
        if a<-745: break
        s+=math.exp(a)*math.cos(nu*t)
    return s*h/math.pi
for x in [1,2,3,4,4.5,4.9,5,6,8,10,20,50,100,1000]:
    r=besI(2,x)/besI(1,x)
    print(x," beta*(1-r)=",x*(1-r)," -beta*log r=",-x*math.log(r))
