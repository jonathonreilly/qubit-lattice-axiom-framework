# constants of Theorem 7: I_D = int d^Dk/(2pi)^D eps(k)^(-1/2), eps(k)=2 sum(1-cos k_i); chi(0); bounds on j_c
from math import pi, sqrt, exp, cos
def ive0(x):            # exp(-x) I_0(x)
    if x < 30:
        t=1.0; s=1.0; k=1
        while True:
            t*= (x/2)**2/k**2; s+=t
            if t < 1e-17*s: break
            k+=1
        return exp(-x)*s
    s=1.0; t=1.0
    for k in range(1,12):
        t*= (2*k-1)**2/(8.0*x*k); s+=t
    return s/sqrt(2*pi*x)
def I(D,p=0.5,n=20000):
    # eps^(-1/2) = pi^(-1/2) int_0^inf tau^(-1/2) exp(-tau eps) dtau ; tau = v^2
    f=lambda v: 2/sqrt(pi)*ive0(2*v*v)**D
    # v in (0,inf): split at V, tail analytic (4 pi v^2)^(-D/2)
    V=60.0; h=V/n
    s=f(0)+f(V)
    for i in range(1,n): s+= (4 if i%2 else 2)*f(i*h)
    s*=h/3
    tail=2/sqrt(pi)*(4*pi)**(-D/2)*V**(1-D)/(D-1)
    return s+tail
chi0=256/pi**2*sum(n*n/(n*n-1)**5 for n in range(2,2000,2))
phi2=pi*pi/12-0.5
print("chi(0)*s =",chi0,"  <phi^2>_0 =",phi2)
for D in (2,3,4):
    ID=I(D)
    print("D=%d I_D=%.5f  lower bound j_c/s >= %.4f   upper bound j_c/s <= %.4f"%(D,ID,1/(2*D*chi0),(ID/(2*phi2))**2))
# cross-check of I_3 by a Riemann sum with half-integer momenta
for M in (20,40,80):
    e=[2-2*cos(2*pi*(m+0.5)/M) for m in range(M)]
    s=0.0
    for a in e:
        for b in e:
            for c in e: s+=1/sqrt(a+b+c)
    print("Riemann M=%d  I_3 ~ %.5f"%(M,s/M**3))
