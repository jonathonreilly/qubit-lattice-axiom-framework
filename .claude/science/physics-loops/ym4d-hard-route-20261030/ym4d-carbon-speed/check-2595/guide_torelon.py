"""Row 2595 guide (floating point, never a proof step): how much do winding strings disturb (R_3)?
Expected picture: S = one-particle gas (mass M) + three winding strings E = sigma L - pi/(3L) moving in two
transverse directions; M^2/sigma = 13.69 (NOTE 1.1).  Scaling gives dS/dbeta = R(-t d_t S - b d_b S).
eps = relative amount by which K must exceed R in (R_3) because b d_b S < 3S for the strings.
Shell: w(t) = u - 3 log 2 - c + 3 log(2t/D), box side 2D, D/2 <= t <= D."""
import numpy as np
from scipy.special import kve
from scipy.optimize import brentq
l2=np.log(2); sig=1/13.69
def terms(z,asp):                       # M=1: t=z, L=asp*z
    t=z; L=asp*z
    Sg=asp**3*z*z*kve(2,z)*np.exp(-z)/(2*np.pi**2)
    x=sig*L*t-np.pi*t/(3*L)
    Ss=3*(sig*L)*L*L/(2*np.pi*t)*np.exp(-x)
    return Sg,Ss,sig*L*t+np.pi*t/(3*L)
print(" u   t/D    M*t   string exponent   S_string/S    eps     loss(u) of the climb   slack alpha=7.63e-4")
for u in (8.7,9,10,12,14,18):
    c=np.log1p(18*np.exp(-u)); f=lambda d:(1-np.exp(-d))*u-c-3*d
    loss=1/(1-brentq(f,1e-15,0.4)/l2)-1 if f(0.4)>0 else np.nan
    for r in (0.5,0.7,1.0):
        w=u-3*l2-c+3*np.log(2*r); asp=2/r
        z=brentq(lambda z: -np.log(sum(terms(z,asp)[:2]))-w,3,200)
        Sg,Ss,y=terms(z,asp)
        dt=z*kve(1,z)/kve(2,z)          # (-t d_t S - 3S)/S of the gas
        eps=Ss*y/(dt*Sg)
        print("%4.1f %.2f %7.2f %10.1f %14.2e %10.2e %12.2e"%(u,r,z,sig*asp*z*z,Ss/(Sg+Ss),eps,loss))
