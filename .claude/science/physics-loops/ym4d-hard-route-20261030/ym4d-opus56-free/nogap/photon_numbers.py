# Box numbers of free Maxwell theory with all flux sectors. tau = x + i y, y = 2 pi/e^2, e = coupling of the smallest charge.
import numpy as np
from math import pi, log, sqrt, exp
from collections import Counter
N=14
cnt=Counter()
R=range(-N,N+1)
for a in R:
    for b in R:
        for c in R:
            s=a*a+b*b+c*c
            if s and s<=N*N: cnt[s]+=1
def osc_logZ(t):      # two polarisations, time/space side ratio t, without zero-point energy
    return -2*sum(m*np.log1p(-exp(-2*pi*sqrt(s)*t)) for s,m in cnt.items() if 2*pi*sqrt(s)*t<60)
# Casimir energy times L of one periodic scalar on T^3 : -(1/2pi^2) sum' 1/n^4 , evaluated by a theta-function split
def epstein4(signs=(0,0,0)):
    # sum' (-1)^{n.signs}/|n|^4 via direct sum + tail integral only for periodic; use Ewald for all
    # S = pi^2 * int_0^inf dt t [prod theta -1] with e^{-pi t n^2}: Gamma(2)=1
    from scipy.integrate import quad
    def th(t,sg):
        n=np.arange(-40,41)
        if t>=1: return np.sum(((-1.0)**(n*sg))*np.exp(-pi*t*n*n))
        return np.sum(np.exp(-pi*(n+sg/2)**2/t))/sqrt(t)
    f=lambda t: t*(np.prod([th(t,s) for s in signs])-1)
    I1=quad(f,1,40,epsabs=1e-13)[0]
    # small t: product = t^{-3/2} prod(sum exp(-pi (n+s/2)^2/t)); subtract the pole t^{-3/2} when periodic
    per=all(s==0 for s in signs)
    g=lambda t: t*(np.prod([th(t,s) for s in signs])-(t**-1.5 if per else 0))
    I2=quad(g,1e-6,1,epsabs=1e-13,limit=400)[0]+(2.0 if per else 0)-0.5   # int_0^1 t^{-1/2} = 2 ; int_0^1 t = 1/2
    return pi**2*(I1+I2)
cas=-epstein4()/(2*pi**2)
print("Casimir E0*L one periodic scalar on T^3 =",cas)
n=np.arange(-60,61); A,B=np.meshgrid(n,n)
def Theta(t,x,y):
    q=((A+x*B)**2+(y*B)**2)/y
    return np.exp(-pi*t*q).sum()
def pinf(x,y,s=2):   # p(r;(s r)^3)=2 log Z(r)-log Z(2r) on the space cube of side s r (t=1/s and 2/s)
    return 2*osc_logZ(1/s)-osc_logZ(2/s)+3*(2*log(Theta(1/s,x,y))-log(Theta(2/s,x,y)))
def z(x,y): return -2*cas+osc_logZ(1.0)+3*log(Theta(1.0,x,y))   # log Z on the hypercube
def Phi(x,y): return 15*z(x,y)
if __name__=="__main__":
    print("oscillator part of p:",2*osc_logZ(.5)-osc_logZ(1.0))
    for e2 in [0.1,0.25,0.5,1,1.5,1.9,2.1,2.4,2.5,3,4,5,2*pi]:
        y=2*pi/e2
        rho=sum(exp(-pi*y*(m+.5)**2) for m in range(-30,30))/sum(exp(-pi*y*m*m) for m in range(-30,31))
        print("e2=%.3f y=%.3f p=%.4f Phi=%.3f vortex ratio rho=%.4f"%(e2,y,pinf(0,y),Phi(0,y),rho))
    from scipy.optimize import minimize
    best=min((minimize(lambda v:pinf(v[0],abs(v[1])+1e-3),[x0,y0],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-12)) for x0 in (0,.2,.5) for y0 in (.9,1.2,1.6,2.2)),key=lambda r:r.fun)
    print("min over tau of p:",best.fun,"at",best.x)
    best=min((minimize(lambda v:Phi(v[0],abs(v[1])+1e-3),[x0,y0],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-12)) for x0 in (0,.2,.5) for y0 in (.9,1.2,1.6,2.2)),key=lambda r:r.fun)
    print("min over tau of Phi:",best.fun,"at",best.x)
    print("p, Phi at tau=i:",pinf(0,1),Phi(0,1)," at hexagonal point:",pinf(.5,sqrt(3)/2),Phi(.5,sqrt(3)/2))
    print("invariance check tau=2i vs i/2:",pinf(0,2),pinf(0,.5)," tau vs tau+1:",pinf(.3,1.1),pinf(1.3,1.1))
    print("small-e2 formula of the record at beta=1/e2=10: p",1.5*log(10)+6.8,pinf(0,2*pi*10)," Phi",22.5*log(10)+66.9,Phi(0,2*pi*10))
