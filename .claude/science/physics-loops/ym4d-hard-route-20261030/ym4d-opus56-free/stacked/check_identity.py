# GUIDE: identity (ii) of Theorem A and the small-s law of 7.6 for H = p^2/2 + x^4 (same scaling degree 4)
import numpy as np
from scipy.special import gamma
def ho(n,w):
    a=np.diag(np.sqrt(np.arange(1,n)),1); x=(a+a.T)/np.sqrt(2*w); p2=-w/2*(a-a.T)@(a-a.T); return x,p2
n=700; x,p2=ho(n+8,6.0); x2=x@x; V=(x2@x2)[:n,:n]; H=(p2/2)[:n,:n]+V
E,U=np.linalg.eigh(H); W=U.T@V@U; ok=E<0.35*E[-1]; E=E[ok]; W=W[np.ix_(ok,ok)]
print("virial: max |W_nn - E_n/3| for the lowest 60 levels:",np.max(np.abs(np.diag(W)-E/3)[:60]), " levels kept",len(E))
def hs(s): z=np.exp(-s*(E-E[0])); Z=z.sum(); h=(E*z).sum()/Z; h2=(E*E*z).sum()/Z; return z,Z,h,h2
def C(u,s):
    z,Z,h,h2=hs(s); N=np.einsum('m,mn,n->',np.exp(-u*(E-E[0])),W**2,np.exp(-(s-u)*(E-E[0])))/Z
    return N-(h/3)**2-(h2-h*h)/3
gx,gw=np.polynomial.legendre.leggauss(80)
kap=16*gamma(7/4)/gamma(1/4)
print("   s      mean of C     (2/9s) d(s<H>)/ds     C(s/2;s)     law -kap/48 s^-1/2")
for s in (.02,.05,.1,.3,1.,2.,4.):
    m=sum(.5*w*C(s*(1+t)/2,s) for t,w in zip(gx,gw))
    _,_,h,h2=hs(s); rhs=2/(9*s)*(h-s*(h2-h*h))
    print("%5.2f  %+.9f  %+.9f  %+.7f  %+.7f"%(s,m,rhs,C(s/2,s),-kap/48/np.sqrt(s)))
