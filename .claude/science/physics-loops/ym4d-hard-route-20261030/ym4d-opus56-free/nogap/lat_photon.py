# Compact U(1), Wilson/Villain at large beta, trivial flux sector, Haar normalisation:
# log Z = -(3V-3)/2 log(2 pi beta) + (1/2) log V - sum_{k != 0} log khat^2   (derived in attack.md); magnetic flux sectors added in Gaussian approximation
import numpy as np, itertools, sys
from math import pi, log, exp
def S(N):
    k=[2-2*np.cos(2*pi*np.arange(n)/n) for n in N]
    K=k[0][:,None,None,None]+k[1][None,:,None,None]+k[2][None,None,:,None]+k[3][None,None,None,:]
    K=K.ravel(); return np.log(K[K>1e-12]).sum()
def flux(N,b):   # independent flux integers in the 6 planes
    V=np.prod(N); f=1.0
    for i in range(4):
        for j in range(i+1,4):
            c=b*2*pi**2*V/(N[i]*N[j])**2; f*=sum(exp(-c*m*m) for m in range(-6,7))
    return log(f)
def logZ(N,b):
    V=float(np.prod(N)); return -(3*V-3)/2*log(2*pi*b)+.5*log(V)-S(N)+flux(N,b)
if __name__=="__main__":
    for r in (2,3,4,6,8,12):
        A=(r,2*r,2*r,2*r); B=(2*r,)*4
        print("r=%d"%r," p(beta): "," ".join("%.2f: %.4f"%(b,2*logZ(A,b)-logZ(B,b)) for b in (1.0,1.3,1.5,2,10)))
    b=10; print("continuum formula at beta=10: 1.5 log b + 6.8 =",1.5*log(b)+6.8)
