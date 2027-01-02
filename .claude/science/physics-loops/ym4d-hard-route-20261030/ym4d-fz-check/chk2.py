from fractions import Fraction as F
from math import factorial
import cmath, math
def Aser(n,t,J=60):  # exact rational series in t=z^2/4
    return sum(F(factorial(n),factorial(j)*factorial(n+j))*t**j for j in range(J))
x=F(9,50); L=F(77,2000)
print("L check", 2*(F(3,400)+F(1,1000))+F(3,400)+F(7,500)==L)
thr=x*(1-L); print("x(1-L)=",thr, thr==F(17307,100000))
# disc
u0=F(63,100); t=u0**2/4; print("t<1/10",t<F(1,10))
A2b=1+(F(1,10)/3)/(1-F(1,10)/8); print("A2 bound",A2b, A2b==F(245,237), "true A2(u0)<=",float(Aser(2,t)), Aser(2,t)<=A2b)
A1b=1-(F(1,10)/2)/(1-F(1,10)/6); print("A1 low",A1b,A1b==F(56,59), "2-A1(u0)=",float(2-Aser(1,t)), 2-Aser(1,t)>=A1b)
p=F(63,400)*F(245,237)*F(59,56); print("disc price",p,float(p), p<F(172,1000), F(172,1000)<thr)
# slab
U=F(353,500); h=F(1,50); tU=U**2/4; print("U^2/4<1/8",tU<F(1,8))
print("A2 slab", 1+(F(1,8)/3)/(1-F(1,8)/8)==F(197,189))
w=U**2-h**2; print("w",w, w>F(249,500), w**2>F(6,25))
f=1+w/8+w**2/192; print("f(U)>2127/2000",f>F(2127,2000), (1-h**2/2)*F(2127,2000)>F(1063,1000))
ps=F(353,2000)*F(197,189)*F(1000,1063); print("slab price",ps, ps==F(69541,401814), float(ps), ps<thr, 17307*401814-69541*100000)
# monotonicity u0 f' < 1 on [h,U]
uf = U**2/4 + U**2*w/48; print("u0 f' at U", float(uf))
# numeric truth: Haar quadrature (2/pi) int e^{z cos th} sin^2 th dth (different data path from the series)
def A1(z,N=4000):
    hq=math.pi/N; tot=0
    for k in range(N+1):
        th=k*hq; wgt=(1 if k in (0,N) else (4 if k%2 else 2))
        tot+=wgt*cmath.exp(z*math.cos(th))*math.sin(th)**2
    return 2/math.pi*tot*hq/3
def A2(u,N=4000):  # A_2 = 2*int e^{u c}... use series via Bessel recurrence: A_2 from quadrature of chi_1-weighted: c_1 = int e^{zu} 2u dg = z A_2/2? check numerically against series
    return float(Aser(2,F(u).limit_denominator(10**9)**2/4))
c1=lambda z: (lambda N=4000: 2/math.pi*sum((1 if k in (0,N) else (4 if k%2 else 2))*cmath.exp(z*math.cos(k*math.pi/N))*2*math.cos(k*math.pi/N)*math.sin(k*math.pi/N)**2 for k in range(N+1))*math.pi/N/3)()
z0=0.7; print("c1 quad",c1(z0).real," vs z A2/2 series", z0*A2(z0)/2, " A1 quad",A1(z0).real," series",float(Aser(1,F(7,10)**2/4)))
target=float(x)*math.exp(-float(L))
worst=0
for k in range(401):
    z=0.63*cmath.exp(1j*math.pi*k/400)
    pr=abs(z)/4*A2(abs(z))/abs(A1(z)); worst=max(worst,pr)
print("disc boundary max price", worst, "target xe^-L", target, "x(1-L)",float(thr))
worst=0
for k in range(401):
    v=0.02*k/400; xr=math.sqrt(0.706**2-v**2); z=complex(xr,v)
    pr=abs(z)/4*A2(abs(z))/abs(A1(z)); worst=max(worst,pr)
print("slab arc max price", worst)
lo,hi=0.6,0.8
for _ in range(50):
    m=(lo+hi)/2
    if m/4*A2(m)/A1(m).real<target: lo=m
    else: hi=m
print("real beta* for the method", lo)
print("exact real price at 7/10", 0.7/4*A2(0.7)/A1(0.7).real, " 69/400=",69/400)
