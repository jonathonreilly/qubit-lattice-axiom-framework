# GUIDE: free massive scalar in 2D (box  infinity x infinity x 1 x 1 at temperature zero).  beta E = (d0 phi)^2/2 - M^2 phi^2/4 , beta B = (d1 phi)^2/2 + M^2 phi^2/4.
import numpy as np
from scipy.special import k0,k1,kn
from scipy.integrate import quad
def G(t,r):                      # G=K0(rho)/2pi, M=1; returns G, G_t, G_r, G_tr
    p=np.hypot(t,r); g=k0(p); g1=-k1(p); g2=k0(p)+k1(p)/p
    return np.array([g, g1*t/p, g1*r/p, (g2-g1/p)*t*r/p**2])/(2*np.pi)
def cov(t,r):
    g,gt,gr,gtr=G(t,r); return .5*gtr**2+.25*gt**2-.25*gr**2-.125*g**2
def LL(t,r):                     # <L;L>, L = (d phi)^2/2 ; <T00;T00>
    p=np.hypot(t,r); g=k0(p)/(2*np.pi); g1=-k1(p)/(2*np.pi); g2=(k0(p)+k1(p)/p)/(2*np.pi)
    gtt=g2*(t/p)**2+g1/p*(r/p)**2; grr=g2*(r/p)**2+g1/p*(t/p)**2; gtr=(g2-g1/p)*t*r/p**2; gt=g1*t/p; gr=g1*r/p
    L=.5*(gtt**2+grr**2+2*gtr**2)
    T=.5*(gtt**2+grr**2-2*gtr**2)+.5*g**2-gt**2+gr**2
    return L,T
for r in (.1,.3,.5,1,2,4,8):
    s=quad(lambda t:cov(t,r),-60,60,points=[0],limit=400)[0]
    l=quad(lambda t:LL(t,r)[0],-60,60,points=[0],limit=400)[0]; T=quad(lambda t:LL(t,r)[1],-60,60,points=[0],limit=400)[0]
    print("M r=%4.1f   time-summed Cov(E,B)*beta^2 = %+.4e   (L-T)/4 check %+.4e  ratio R=%.4f    on the time axis at t=r: %+.3e"%(r,s,(l-T)/4,l/T,cov(r,1e-9)))
