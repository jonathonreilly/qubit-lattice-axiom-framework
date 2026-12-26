# Referee I: Phi_G(M) from (2.2), and direct log det check on small lattices (own code)
from math import *

def omega(k1,k2,k4):
    return 2*asinh(sqrt(sin(k1/2)**2+sin(k2/2)**2+sin(k4/2)**2))

def PG(n,M3,M4):
    s=0.0
    for (e1,e2) in ((0,1),(1,0),(1,1)):
        for a in range(n):
            k1=pi/n*(2*a+e1)
            for b in range(n):
                k2=pi/n*(2*b+e2)
                for c in range(M4):
                    k4=2*pi*c/M4
                    x=exp(-M3*omega(k1,k2,k4))
                    if x>1e-18: s+=2*(log1p(x)-log1p(-x))
    return s

def PhiG(n,M): return 2*PG(n,M,M)+PG(n,M,2*M)

def logdet(n,M3,M4):
    s=0.0
    for (e1,e2) in ((0,1),(1,0),(1,1)):
        for a in range(n):
            for b in range(n):
                for c in range(M3):
                    for d in range(M4):
                        s+=log(4*(sin(pi/n*(2*a+e1)/2)**2+sin(pi/n*(2*b+e2)/2)**2+sin(pi*c/M3)**2+sin(pi*d/M4)**2))
    return s

for n,M in ((1,1),(1,2),(2,3),(2,2)):
    print("det check n,M",n,M, PhiG(n,M), -4*logdet(n,M,M)+logdet(n,2*M,2*M))

print("det L0 for 1111:", exp(logdet(1,1,1)))
for f in (3,4,5):
    print("M=%dn:"%f, [(n,round(PhiG(n,f*n),5)) for n in (1,2,3,4,6,8,12)])
print("first M with Phi_G<=1/50:")
for n in (1,2,3,4,5,6):
    M=1
    while PhiG(n,M)>0.02: M+=1
    print(n,M, PhiG(n,M))
