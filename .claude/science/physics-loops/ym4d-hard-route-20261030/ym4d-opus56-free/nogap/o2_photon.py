# Box numbers of a photon whose charge conjugation f -> -f is a gauge symmetry (low-energy group O(2), Pin(2) inside SU(2)).
# Hilbert space on a space box: sum over w in (Z_2)^3 (does f change sign around cycle i ?).
#  w = 0 : U(1) Maxwell with all flux sectors, projected on C-even states;
#  w != 0: 4 flat connections, shifted momenta, projected on an even number of photons.
# Check: Z(T;L1,L2,L3) must be symmetric under T <-> L1.
import numpy as np, itertools
from math import pi, log, sqrt, exp
from scipy.integrate import quad
n1=np.arange(-40,41)
def cas(L,w):       # zero-point energy of one real scalar in the box L with signs w
    L=np.array(L,float); s=(L[0]*L[1]*L[2])**(1/3); a=(L/s)**2
    def th(t,ai,sg):
        c=t*ai
        if c>=1: return np.sum(((-1.0)**(n1*sg))*np.exp(-pi*c*n1*n1))
        return np.sum(np.exp(-pi*(n1+sg/2)**2/c))/sqrt(c)
    F=lambda t: np.prod([th(t,a[i],w[i]) for i in range(3)])
    per=not any(w)
    I1=quad(lambda t:t*(F(t)-1),1,40,epsabs=1e-12)[0]
    I2=quad(lambda t:t*(F(t)-(t**-1.5 if per else 0)),1e-6,1,epsabs=1e-12,limit=400)[0]+(2.0 if per else 0)-0.5
    return -(pi**2*(I1+I2))/(2*pi**2)/s
N=12
g=np.array(list(itertools.product(range(-N,N+1),repeat=3)),float)
def osc(T,L,w,sign):        # log of prod (1 -+ e^{-wT})^{-2}
    k=2*pi*np.sqrt((((g+np.array(w)/2)/np.array(L,float))**2).sum(1))
    k=k[(k>1e-12)&(k*T<60)]
    return -2*np.log1p(-exp(0)*np.exp(-k*T)).sum() if sign>0 else -2*np.log1p(np.exp(-k*T)).sum()
m=np.arange(-60,61); A,B=np.meshgrid(m,m)
def Theta(t,x,y): return np.exp(-pi*t*((A+x*B)**2+(y*B)**2)/y).sum()
def ZU1(T,L,x,y):
    t=[T*L[0]/(L[1]*L[2]),T*L[1]/(L[0]*L[2]),T*L[2]/(L[0]*L[1])]
    return exp(-2*T*cas(L,(0,0,0))+osc(T,L,(0,0,0),1))*np.prod([Theta(q,x,y) for q in t])
def ZO2(T,L,x,y):
    E=cas(L,(0,0,0))
    z=.5*ZU1(T,L,x,y)+.5*exp(-2*T*E+osc(T,L,(0,0,0),-1))
    for w in itertools.product((0,1),repeat=3):
        if not any(w): continue
        E=cas(L,w); z+=4*.5*exp(-2*T*E)*(exp(osc(T,L,w,1))+exp(osc(T,L,w,-1)))
    return z
if __name__=="__main__":
    print("cas per cube", [round(cas((1,1,1),w),5) for w in ((0,0,0),(1,0,0),(1,1,0),(1,1,1))])
    for (x,y) in ((0,1.3),(.5,.9)):
        a=ZO2(1.0,(1.6,1.2,1.4),x,y); b=ZO2(1.6,(1.0,1.2,1.4),x,y); c=ZU1(1.0,(1.6,1.2,1.4),x,y); d=ZU1(1.6,(1.0,1.2,1.4),x,y)
        print("symmetry T<->L1: O(2)",a,b," U(1)",c,d)
    def pn(Z,x,y): return 2*log(Z(1.0,(2,2,2),x,y))-log(Z(2.0,(2,2,2),x,y))
    def ph(Z,x,y): return 15*log(Z(1.0,(1,1,1),x,y))
    for y in (2*pi/.5,2*pi/1,2*pi/2.1,2*pi/3,1.0):
        print("y=%.3f e2=%.2f  U(1): p=%.4f Phi=%.3f   O(2): p=%.4f Phi=%.3f"%(y,2*pi/y,pn(ZU1,0,y),ph(ZU1,0,y),pn(ZO2,0,y),ph(ZO2,0,y)))
    x,y=.5,sqrt(3)/2
    print("hexagonal: U(1) %.4f %.3f  O(2) %.4f %.3f"%(pn(ZU1,x,y),ph(ZU1,x,y),pn(ZO2,x,y),ph(ZO2,x,y)))
    from scipy.optimize import minimize
    for Z,nm in ((ZU1,'U(1)'),(ZO2,'O(2)')):
        r=min((minimize(lambda v:pn(Z,v[0],abs(v[1])+1e-3),q,method='Nelder-Mead',options=dict(xatol=1e-5,fatol=1e-8)) for q in ((0,1.2),(.5,.9),(0,2.2))),key=lambda r:r.fun)
        print(nm,"min p",round(r.fun,4),"at",r.x)
