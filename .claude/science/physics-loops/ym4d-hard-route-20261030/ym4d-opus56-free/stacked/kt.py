# K(t) = K_core + K_outer(t): coefficient of 1/log(beta) in beta^2 Cov(E(t),B(0)) on a long torus (GUIDE)
import numpy as np
from numpy.polynomial.legendre import leggauss

# ---------- core: 12-dim quartic zero-mode integral reduced to singular values x1>x2>x3
# weight in valley normalised so that  int dx2 dx3 N mu e^{-s} -> (pi/2)/x1
def core(R, n=220):
    # variables: x1 in (0,R) on log grid; y2 = x1^2 x2^2/2, etc handled by substitution x2 = u*min
    xg, wg = leggauss(n)
    # x1 = exp(l)
    lmin, lmax = np.log(1e-3), np.log(R)
    l = 0.5*(lmax-lmin)*xg + 0.5*(lmax+lmin); wl = 0.5*(lmax-lmin)*wg
    tot=0.0; norm_at=[]
    for li, wi in zip(l, wl):
        x1=np.exp(li)
        top=min(x1, 9.0/x1)      # x1^2 x2^2/2 up to ~40
        x2=0.5*top*(xg+1); w2=0.5*top*wg
        X2=x2[:,None]; X3=X2*0.5*(xg[None,:]+1); W=w2[:,None]*X2*0.5*wg[None,:]
        a1,a2,a3=x1*x1,X2**2,X3**2
        s=0.5*(a1*a2+a1*a3+a2*a3)
        mu=x1*X2*X3*(a1-a2)*(a1-a3)*(a2-a3)
        T=a1+a2+a3
        g1,g2,g3=0.5*a1*(T-a1),0.5*a2*(T-a2),0.5*a3*(T-a3)
        G=g1**2+g2**2+g3**2
        f=0.25*((s-3)**2-(G-s**2)/3)
        tot+=wi*x1*np.sum(W*mu*np.exp(-s)*f)
        norm_at.append((x1, x1*np.sum(W*mu*np.exp(-s))))
    return tot, norm_at

# normalisation from large x1
_, na = core(60.0)
N = (np.pi/2)/na[-1][1]
print("valley norm check (should be constant):", [round(v*N/(np.pi/2),5) for x,v in na if x>8][::12])
for R in (5,10,20,40,80):
    k,_=core(R); print("K_core up to x1<",R, k*N)
