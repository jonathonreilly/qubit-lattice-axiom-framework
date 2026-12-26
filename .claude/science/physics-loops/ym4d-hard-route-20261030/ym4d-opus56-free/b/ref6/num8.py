# referee 6: numbers quoted in section 8
from math import *
def soo(n,x,y,N=2):
    g=0.0
    cols=[(a,b) for a in range(N) for b in range(N) if (a,b)!=(0,0)]
    for (a,b) in cols:
        for k1 in range(n):
            s1=4*sin(pi*(k1+a/N)/n)**2
            for k2 in range(n):
                s2=4*sin(pi*(k2+b/N)/n)**2
                for k4 in range(y):
                    s4=4*sin(pi*k4/y)**2
                    w=2*asinh(sqrt(s1+s2+s4)/2)
                    if x*w<40: g+=-2*log1p(-exp(-x*w))
    return expm1(g)
for n in (2,3,4,6,8,12,16,24):
    s=soo(n,3*n,6*n); print("n",n,"s_oo(3n;6n)",round(s,6),"factor",round(1/40/s,2),"omega_n*n",2*n*asinh(sin(pi/(2*n))))
# V''(pi/2) by the spectral sum: V(theta)=2 sum_k int d^3p log(A+4 sin^2((pi k+theta)/n2))
import itertools
def Vpp(n2,m=96):
    # derivative: d2/dtheta2 of log(A+4 sin^2(u)), u=(pi k+theta)/n2 : 4 sin^2 u =2-2cos 2u ; d/dtheta -> (4/n2) sin 2u ; d2 -> (8/n2^2) cos 2u
    tot=0.0
    us=[(pi*k+pi/2)/n2 for k in range(n2)]
    pts=[2*pi*(i+.5)/m for i in range(m)]
    s=[4*sin(p/2)**2 for p in pts]
    from collections import Counter
    # reduce by symmetry p->-p
    h=m//2; s=s[:h]
    for u in us:
        c=4*sin(u)**2; d1=(4/n2)*sin(2*u); d2=(8/n2**2)*cos(2*u)
        for i in range(h):
            for j in range(i,h):
                for l in range(j,h):
                    mult=6 if i!=j and j!=l else (3 if i!=j or j!=l else 1)
                    if i==j==l: mult=1
                    A=s[i]+s[j]+s[l]+c
                    tot+=mult*(d2/A-(d1/A)**2)
    return 2*tot/h**3
for n2 in (1,2,4):
    v=Vpp(n2, 80 if n2<4 else 64); print("n2",n2,"V''",v,"n2^3V''",v*n2**3,"n_1 threshold/sqrt(beta)",pi/sqrt(n2*abs(v)))
print("2.72:",sqrt(3*pi**2/4))
print("beta below which square n unstable: n^2 n |V''|/pi^2")
