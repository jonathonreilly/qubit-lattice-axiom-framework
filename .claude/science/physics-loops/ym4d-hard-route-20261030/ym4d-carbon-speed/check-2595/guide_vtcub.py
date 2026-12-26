"""Row 2595 guide (double precision, never a proof step): the two vacuum statements (VT) and (CUB) in a free
lattice scalar on (2D)^3 whose mass runs: mu'=-mu/kappa (scaling) or mu=(bc-beta)^2, mu'=-2 sqrt(mu) (critical closing).
One mode, q=exp(-m omega), field b transporting the vacuum:  E[N_b^2]=sum (m omega')^2 q^2(1+q^2)/(1-q^2)^2.
Three Mehler kernels integrate to [(1-e2)^2-4e3^2]^(-1/2), e2,e3 symmetric functions of (q^m,q^v,q^v), v=t-m.
CUB = iint kappa_m kappa_v^2 is arranged below without cancellation."""
import numpy as np
from scipy.optimize import brentq
kap=11/(3*np.pi**2)
def grid(D):
    s=4*np.sin(np.pi*np.arange(D+1)/(2*D))**2; f=np.full(D+1,2.0); f[0]=f[-1]=1
    return (s[:,None,None]+s[None,:,None]+s[None,None,:]).ravel(),(f[:,None,None]*f[None,:,None]*f[None,None,:]).ravel()
g=lambda z:z*z/2+z**3/6+z**4/24
def run(D,u,kind):
    k2,n=grid(D); t=D; om=lambda mu:2*np.arcsinh(np.sqrt(mu*mu+k2)/2)
    A=lambda mu,tt:(n*-np.log1p(-np.exp(-tt*om(mu)))).sum()
    mu=brentq(lambda mu:-np.log(np.expm1(A(mu,t)))-u,u/(4*D),4*u/D,xtol=1e-14); w=om(mu)
    wp=mu*(-mu/kap if kind=="run" else -2*np.sqrt(mu))/np.sinh(w); m=int(np.ceil(t/u)); v=t-m; q=np.exp(-w)
    EN=(n*(m*wp)**2*q**(2*m)*(1+q**(2*m))/(1-q**(2*m))**2).sum()
    x=q**t; y=q**(2*v); e2=2*x+y; e3=q**(t+v)
    first=(n*(np.log1p((x*x+2*x*y-x*x*y)/(1-e2))-0.5*np.log1p(-4*e3**2/(1-e2)**2))).sum()
    A1=A(mu,t); A2=A(mu,2*v); L=2*A1+A2+first; cub=first+g(L)-2*g(A1)-g(A2)
    St=np.expm1(A1); S2=np.expm1(A2)
    dS=(n*(-t*wp)*x/(1-x)).sum()*(1+St); en=(n*t*w*x/(1-x)).sum()*(1+St)
    return m,EN,cub/St**2,S2/St**2,kap*dS/en,kap*t/m*np.sqrt(EN*(S2+cub))/en
for kind in ("run","crit"):
    for D in (18,36,72,126):
        m,EN,c,s2,k,cs=run(D,18.,kind)
        print("%-4s D=%-3d m=%d  E[N_b^2]=%.4g  CUB/S(t)^2=%.4g  S(2v)/S(t)^2=%.4g  kappa*K true=%.4g  from the bound=%.4g"%(kind,D,m,EN,c,s2,k,cs))
