# independent check of the explicit constants used in Sections 1 (as applied), 3 and 4
from math import *

def Psi(D,x):
    Q=x; s=0.0
    for k in range(1,D+1):
        s+=2**(D-k+1)*expm1(Q)**2
        Q=2*Q+2*expm1(Q)**2
    return s
print("== Psi_D constants")
for D,K,e in ((2,13,1/50),(3,57,1/1000),(4,244,1/1000)):
    worst=max(Psi(D,e*i/2000)/(e*i/2000)**2 for i in range(1,2001))
    print(D,"limit",2**D*(2**D-1),"max Psi/x^2 on (0,eps]",worst,"<=",K,worst<=K)

print("== Section 3 arithmetic")
print("32/64000 =",32/64000,"  128/506^2 =",128/506**2,"<=1/2000",128/506**2<=1/2000, " theta=",244/1000, "log(1/theta)=",log(1/0.244))
print("13*2^-20 =",13*2**-20,"< 1/64000 =",1/64000,13*2**-20<1/64000)

print("== (4.1),(S1),(S2),(S4) at the worst case D*=1/100 and below")
def check(D):
    s1=expm1(D/2); s2=expm1(D); Q1=2*D+2*expm1(D)**2; s3=expm1(Q1)
    a=s1/D; b=s2/D; c=s3/D
    # S1 : difference of 2logTr S_h^w - log Tr S_h^2w from h=1
    d1=2*log((1+s1)/(1-s1)); d2=log((1+s2)/(1-s2))
    P=D/2+d1+d2
    # S2
    lowlog=-log1p(expm1(4.7*D))+log(1-s1); uplog=log1p(s1)
    dev=max(abs(lowlog),abs(uplog)); osc=uplog-lowlog
    sec=max(2*log1p(s1), D/2+log1p(s2))
    # S4
    pref=2*dev+sec
    errG=(5*D+5*D+(5*D)**2)       # error in G on the left
    g=expm1(pref)*(1+s3)+s3+errG*1.0
    return a,b,c,P/D,expm1(4.7*D)/D,dev/D,osc/D,sec/D,errG/D,g/D
for D in (1e-2,5e-3,1e-3,1e-5):
    print("D*=%g"%D, " s_w(w)/D=%.4f (<=.51) s_w(2w)/D=%.4f (<=1.01) s_{w/2}(2w)/D=%.4f (<=2.2) P/D=%.3f(<=4.7) S1=%.3f(<=5) dev=%.3f(<=5.5) osc=%.3f(<=11) S2b=%.3f(<=2) errG=%.3f(<=11) S4=%.3f(<=30)"%check(D))
