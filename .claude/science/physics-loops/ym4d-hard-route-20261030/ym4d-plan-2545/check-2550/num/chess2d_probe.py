# Locate the single flagged case of chess2d.py and recompute it with exact-precision arithmetic (decimal, 60 digits).
import numpy as np
from decimal import Decimal, getcontext
getcontext().prec=60
def table(nq,JM):
    x,wq=np.polynomial.legendre.leggauss(nq); phi=(x+1)*np.pi/2; wq=wq*np.pi/2*(2/np.pi)*np.sin(phi)**2
    J=np.arange(0,JM); chi=np.sin(np.outer(phi,J+1))/np.sin(phi)[:,None]/(J+1); out=[]
    for beta in (1.0,4.0,16.0,64.0):
        w=np.exp(beta*(np.cos(phi)-1)); c=(wq*w)@chi
        for N in (2,4,6):
            V=N*N; Z=np.sum((c/c[0])**V)
            for h in (0.3,0.7,1.2):
                ev=(2-2*np.cos(phi))>h*h; ce=(wq*w*ev)@chi
                one=np.sum((c/c[0])**(V-1)*ce/c[0])/Z; allp=(np.sum((ce/c[0])**V)/Z)**(1/V)
                c0=(2/np.pi)*(0.5-np.sin(2)/4); expl=c0**-2*beta**3*np.exp(8)*np.exp(-beta*h*h/2)
                out.append((beta,N,h,one,allp,expl))
    return out
for nq,JM in ((4000,160),(8000,300)):
    print("quadrature %d, characters %d"%(nq,JM))
    for b,N,h,o,a,e in table(nq,JM):
        if not (o<=a*(1+1e-10) and o<=e): print("  flagged: beta=%g N=%d h=%g  one=%.17g root=%.17g one/root-1=%.3e  explicit=%.3e"%(b,N,h,o,a,o/a-1,e))
# the same quantities from the Hoelder form with positive high-precision character coefficients
def bessel_c(beta,j):   # 2 I_{j+1}(beta)/beta by its power series
    b=Decimal(beta)/2; t=Decimal(1)
    for i in range(1,j+2): t=t*b/i
    s=Decimal(0); k=0
    while True:
        s+=t; k+=1; t=t*b*b/(Decimal(k)*Decimal(k+j+1))
        if t<s*Decimal(10)**-58: break
    return s*2/Decimal(beta)
def simpson_event(beta,j,h,n=4000):      # integral over |1-P|>h, i.e. phi>phi0, of e^{beta cos} chi_j/(j+1) (2/pi) sin^2
    import math
    phi0=2*math.asin(h/2); xs=np.linspace(phi0,np.pi,n+1); f=np.exp(beta*np.cos(xs))*np.sin((j+1)*xs)/(j+1)*(2/np.pi)*np.sin(xs)
    H=(np.pi-phi0)/n; return H/3*(f[0]+f[-1]+4*f[1:-1:2].sum()+2*f[2:-1:2].sum())
print("independent recomputation (Bessel series + Simpson) at beta=1")
for N in (2,4,6):
    for h in (0.3,0.7,1.2):
        V=N*N; c=[bessel_c(1.0,j) for j in range(12)]; ce=[Decimal(float(simpson_event(1.0,j,h))) for j in range(12)]
        Z=sum(x**V for x in c); one=sum(x**(V-1)*y for x,y in zip(c,ce))/Z; allp=(sum(y**V for y in ce)/Z)**(Decimal(1)/V)
        print("  N=%d h=%.1f one/root-1 = %.6e"%(N,h,one/allp-1))
