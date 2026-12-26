# GUIDE: K_{N,1} of Theorem E by deterministic quadrature. For S=1 the integrand depends on a only through omega(a), and the phi-integral is closed:
#   K_{N,1} = (N^3/(2 pi^2)) int_{[-pi,pi]^3} F(tau,X) d^3a,  X = N omega, tau = 2N tanh(omega/2), C = cosh X, s = sinh X,
#   F = pi [ (tau^2/8)(2C^2-2C+1)/s^5 - (9/8) C/s^3 + (3/4) tau (2C^2+1)/s^4 - (tau^2/4) C(2C^2+3)/s^5 ]   (the 1/16 is cancelled as in 6.2.6 (e))
import numpy as np
def F(tau,X):
    with np.errstate(over='ignore',invalid='ignore'):
        # small X: use mpmath-free series through extended precision
        X=X.astype(np.longdouble); tau=tau.astype(np.longdouble); C=np.cosh(np.minimum(X,2000)); s=np.sinh(np.minimum(X,2000))
        r=tau*tau/8*(2*C*C-2*C+1)/s**5-9*C/(8*s**3)+.75*tau*(2*C*C+1)/s**4-tau*tau/4*C*(2*C*C+3)/s**5
    return np.pi*np.where(X>60,0,r)
def K(N,n):
    x,w=np.polynomial.legendre.leggauss(n); x=(x+1)/2; w=w/2
    # Duffy: a = pi u (1,v,z), graded in u (u = y^2)
    y=x; u=y*y; du=2*y*w; tot=0
    V,Z=np.meshgrid(x,x,indexing='ij'); WW=np.outer(w,w)
    for ui,dui in zip(u,du):
        k2=4*np.sin(np.pi*ui/2)**2+4*np.sin(np.pi*ui*V/2)**2+4*np.sin(np.pi*ui*Z/2)**2; om=2*np.arcsinh(np.sqrt(k2)/2)
        tot+=dui*ui*ui*float((F(2*N*np.tanh(om/2),N*om)*WW).sum())
    return 8*3*np.pi**3*tot*N**3/(2*np.pi**2)
for N in (2,3,4,5,7,9,15,41,101):
    print(N,"  ".join("%.6f"%K(N,n) for n in (40,80,120)),flush=True)
print("limit -0.421393")
