"""Row 2595 guide E (floating point, never a proof step): the sharper box doubling
F(x) = (1+x)^2 exp(4 x^{3/2}) - 1 in place of (1+x)^4 - 1, applied three times."""
import numpy as np
from scipy.optimize import brentq
F=lambda x: np.expm1(2*np.log1p(x)+4*x**1.5)
F3=lambda x: F(F(F(x)))
ss=brentq(lambda s: F3(s)**2-s,1e-4,2e-2); print("threshold s*: F3(s)^2=s at s=1/%.1f ; F3(s)/s there %.3f"%(1/ss,F3(ss)/ss))
print("file: 71 and 1/5041 ; two-stage line 1/1650")
kap=11/(3*np.pi**2); al=1/1310
CE=lambda u: 8.0 if u>300 else F3(np.exp(-u))/np.exp(-u)
gs=lambda u: 2-2*np.log(CE(u))/u
for u in (6,7,8.6,12,18,35,100,200,1000): print("u=%-5g C_E=%.4f  gamma_sharp=%.4f (NOTE %.4f)  allowed kappa K/(1+alpha): %.4f (NOTE %s)"%(u,CE(u),gs(u),2-np.log(5041)/u,np.log(gs(u))/np.log(2),"%.4f"%(np.log(2-np.log(5041)/u)/np.log(2)) if u>8.53 else "none"))
def x0(u,asp=2.0):
    x=u+3
    for _ in range(80): x=u+1.5*np.log(asp**2*x/(2*np.pi))
    return x
def rho(u,g):
    # thermal rate, worst over t in [t_start,D] in the one-particle gas: K/R = 1-3/(M t+1.5)
    return max(1-3/(x0(u,2.0)+1.5),1-3/(x0(u,2*g(u))+1.5))*np.log(2)/np.log(g(u))
gN=lambda u: 2-np.log(5041)/u
for u in (18,35,100,200,300): print("u=%-4g thermal K, kappa*rho: sharp %.5f   NOTE %.5f"%(u,rho(u,gs),rho(u,gN)))
print("least u, alpha=1/1310, thermal K: sharp %.0f, NOTE %.0f"%(brentq(lambda u: rho(u,gs)-1-al,20,5e3),brentq(lambda u: rho(u,gN)-1-al,20,1e5)))
print("least u, alpha=1/1310, K=1/kappa: sharp %.0f, NOTE %.0f"%(brentq(lambda u: np.log(2)/np.log(gs(u))-1-al,20,5e4),brentq(lambda u: np.log(2)/np.log(gN(u))-1-al,20,1e5)))
