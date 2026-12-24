# Gaussian values Phi_G(M) of Section 2, by the determinant (not by (2.2)) and by (2.2); and Remark 1 of 2.3
from math import *
def logdetL0(n,M3,M4):
    s=0.0
    for (e1,e2) in ((0,1),(1,0),(1,1)):
        for a in range(n):
            s1=sin(pi*(2*a+e1)/n/2)**2
            for b in range(n):
                s2=sin(pi*(2*b+e2)/n/2)**2
                for c in range(M3):
                    s3=sin(pi*c/M3)**2
                    for d in range(M4):
                        s4=sin(pi*d/M4)**2
                        s+=log(4*(s1+s2+s3+s4))
    return s
def PG(n,M3,M4):
    s=0.0
    for (e1,e2) in ((0,1),(1,0),(1,1)):
        for a in range(n):
            s1=sin(pi*(2*a+e1)/n/2)**2
            for b in range(n):
                s2=sin(pi*(2*b+e2)/n/2)**2
                for d in range(M4):
                    s4=sin(pi*d/M4)**2
                    w=2*asinh(sqrt(s1+s2+s4))
                    x=exp(-M3*w)
                    s+=2*(log1p(x)-log1p(-x))
    return s
def PhiG(n,M): return 2*PG(n,M,M)+PG(n,M,2*M)
for n,M in ((1,2),(1,3),(2,2),(2,3)):
    a=-4*logdetL0(n,M,M)+logdetL0(n,2*M,2*M)
    print("det check",n,M,a,PhiG(n,M))
for c in (2,3,4,5):
    print("c=",c,[(n,round(PhiG(n,c*n),7)) for n in (1,2,3,4,5,6,8,12,16,24)])
