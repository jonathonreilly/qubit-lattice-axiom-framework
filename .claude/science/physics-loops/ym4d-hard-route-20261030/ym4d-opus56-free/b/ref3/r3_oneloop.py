# Referee 3: one-loop potential of the holonomy angle theta around the short direction 2, own derivation.
# product over k of (K+4 sin^2((pi k+theta)/n2)) = 2cosh(n2 w)-2cos(2 theta), K = 4 sinh^2(w/2)
# => V(theta) = 2 int d^3p/(2pi)^3 log(2cosh(n2 w(p))-2cos(2theta)), V''(pi/2) = -8 int 1/(1+cosh(n2 w))
import numpy as np
from math import *
def Vpp(n2,N=240):
    p=(np.arange(N)+0.5)*2*pi/N
    s=4*np.sin(p/2)**2
    K=s[:,None,None]+s[None,:,None]+s[None,None,:]
    w=2*np.arcsinh(np.sqrt(K)/2)
    return -8*np.mean(1/(1+np.cosh(n2*w)))
# check the product formula and V'' by finite differences of the sum form for n2=3
def Vsum(n2,th,N=60):
    p=(np.arange(N)+0.5)*2*pi/N; s=4*np.sin(p/2)**2
    K=s[:,None,None]+s[None,:,None]+s[None,None,:]
    return 2*sum(np.mean(np.log(K+4*sin((pi*k+th)/n2)**2)) for k in range(n2))
h=1e-3
for n2 in (1,2,3):
    fd=(Vsum(n2,pi/2+h)-2*Vsum(n2,pi/2)+Vsum(n2,pi/2-h))/h**2
    print("n2",n2,"V'' formula",Vpp(n2,60),"finite diff",fd)
c={}
for n2 in (1,2,3,4,6,8):
    v=abs(Vpp(n2)); c[n2]=v
    print("n2 %d |V''| %.5f  n2^3|V''| %.4f (->4/3)  threshold n1 > %.4f sqrt(beta); per n2: %.4f"%(n2,v,v*n2**3,pi/sqrt(n2*v),pi/sqrt(n2*v)/n2))
print("large n2: sqrt(3 pi^2/4) =",sqrt(3*pi*pi/4)," squared",3*pi*pi/4)
def m(n1,n2,b):
    m2=4*sin(pi/(2*n1))**2-c[n2]*n2/b
    return (2*asinh(sqrt(m2)/2),sqrt(m2),m2) if m2>0 else (None,None,m2)
for b,n2,L in ((8,1,(3,4,5,6,7,8,10)),(4,1,(3,4,5,6,8,10)),(4,2,(4,6,7,8,10))):
    print("beta",b,"n2",n2,[(n1,)+tuple(None if q is None else round(q,4) for q in m(n1,n2,b)) for n1 in L])
for n in (2,3,4,6,8):
    print("square n",n," formula threshold beta >",c[n]*n/(4*sin(pi/(2*n))**2), " tree n*omega", n*2*asinh(sin(pi/(2*n))))
print("tree masses n2=1: ",[(n1,round(2*asinh(sin(pi/(2*n1))),4)) for n1 in (3,4,5,6,7,8,10)])
