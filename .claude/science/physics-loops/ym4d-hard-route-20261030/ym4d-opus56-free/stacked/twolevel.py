# One-loop levels in the twisted box m=(1,1,1), SU(2), continuum, units L=1.
# One gluon: d(omega^2) = 2 g^2 sum_{b != a} S_b/(4 pi^2),  S_b = sum'_n (-1)^{n1+n2}/n^2   (forward amplitude 2 g^2 per colour b != a and polarization)
# Two gluons, K=0 scalar: -4h, h = (32/3) g^2/(4 omega^2), omega = sqrt2 pi.
import numpy as np, math
from mpmath import mp, mpf, quad, exp, pi, jtheta, sqrt
mp.dps=20
# S(q) = sum'_n (-1)^{2 q.n} / n^2 = int_0^oo ds [ prod theta_i(s) - 1 ],  theta(s)=sum_n (+-1)^n e^{-s n^2}
def th(s,sg):
    # theta3 (sg=+1) or theta4 (sg=-1) with nome e^{-s}
    if s<mpf(1):  # Poisson
        if sg>0: return sqrt(pi/s)*(1+2*sum(exp(-pi**2*k*k/s) for k in range(1,8)))
        return sqrt(pi/s)*2*sum(exp(-pi**2*(k+mpf(1)/2)**2/s) for k in range(0,8))
    return 1+2*sum((sg**k)*exp(-s*k*k) for k in range(1,12))
def S(sg):
    f=lambda s: th(s,sg[0])*th(s,sg[1])*th(s,sg[2])-1
    return quad(f,[0,0.1,0.5,1,2,5,10,40])
S2=S((-1,-1,1)); S3=S((-1,-1,-1))
print('S_2 =',S2,'  S_3 (NaCl type, known -2.5193561520) =',S3)
om=mp.sqrt(2)*pi
dw=(S2/pi**2)/(2*om)            # d omega = d(omega^2)/(2 omega), d(omega^2)= g^2 S2/pi^2
h=mpf(32)/3/(4*om**2)
print('one gluon shift dE L/g^2 =',dw,'  gamma_1 = 16 pi^2 x =',16*pi**2*dw)
print('h =',h)
print('scalar K=0: gamma =',16*pi**2*(2*dw-4*h),'  published -92.08')
for name,c in (('K=0 lowest',-4),('K=0 middle (0)',0),('K=0 (+2)',2),('K=(1,0,0) lowest -3/4',-0.75),('K=(1,1,0) 0',0)):
    print(name, 16*pi**2*(2*dw+c*h))
