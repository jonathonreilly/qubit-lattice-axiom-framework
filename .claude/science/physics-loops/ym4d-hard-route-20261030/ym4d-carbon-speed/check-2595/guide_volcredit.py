"""Row 2595 guide (floating point): the climb with a volume credit nu in [0,3].
delta(u,nu)=least root of u(1-e^-d)=(3-nu)log2+log(1+18e^-u)+nu d ; kappa*rho=kappa*K*log2/(log2-delta)."""
import numpy as np
from scipy.optimize import brentq
from scipy.special import kv
L2=np.log(2)
def delta(u,nu):
    f=lambda d:u*(1-np.exp(-d))-(3-nu)*L2-np.log1p(18*np.exp(-u))-nu*d
    g=np.linspace(0,L2,20001)[1:]; v=f(g); j=np.argmax(v>0)
    return np.nan if v[j]<=0 else brentq(f,0 if j==0 else g[j-1],g[j],xtol=1e-16)
print(" u     nu=0      nu=1      nu=2      nu=2.9    nu=3      (kappa*rho-1 at K=1/kappa)")
for u in (5.3,6,8,9,12,18,35,100): print("%-5g"%u,"  ".join("%.3e"%(L2/(L2-delta(u,nu))-1) for nu in (0,1,2,2.9,3)))
al=1/1310
for nu in (0,1,2,2.9,2.99,3):
    F=lambda u:(L2/(L2-delta(u,nu))-1-al) if np.isfinite(delta(u,nu)) else 1.0
    us=np.geomspace(5.3,1e4,4000); s=[F(x) for x in us]; j=next(i for i,x in enumerate(s) if x<0)
    print("nu=%.2f least u at alpha=1/1310, K=1/kappa: %.1f"%(nu,us[j]))
# one-particle gas on (t,L), image sum: check  -L dS/dL-credit: (L d/dL S)/S -> 3
def logS(M,t,L,n=2):
    s=0
    for a in range(-n,n+1):
        for b in range(-n,n+1):
            for c in range(-n,n+1):
                R=np.sqrt(t*t+L*L*(a*a+b*b+c*c)); s+=t*kv(2,M*R)*M*M/(R*R)
    return np.log(L**3*s/(2*np.pi**2))
for u in (6,9,12,18):
    M=brentq(lambda M:logS(M,1,2)+u,0.5,60); e=1e-4
    print("u=%g: gas, L=2t: (L d/dL)S/S=%.6f, at t=L/4: %.6f"%(u,(logS(M,1,2*(1+e))-logS(M,1,2*(1-e)))/(2*e),(logS(M,.5,2*(1+e))-logS(M,.5,2*(1-e)))/(2*e)))
