from math import comb, factorial, exp, log, pi
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps=30
print("I1(1),I2(1),I3(1)", mp.besseli(1,1), mp.besseli(2,1), mp.besseli(3,1))
u=mp.besseli(2,1)/mp.besseli(1,1); print("u(1)=",u)
# FK per-face Haar weight vs u
print("E(cos)+ =",2/(3*pi), " ratio 8*E/ (2*... ) 16/(3pi)=",16/(3*pi))
budget=F(2,6001)
def tot(k, D=3, binom=True):
    p=F(2,k)
    M1=D*D; M2=2*D*D
    if binom:
        N1=comb(20*M1,M1-1); N2=comb(20*M2,M2-1)
    else:
        N1=F((20*M1)**(M1-1),factorial(M1-1)); N2=F((20*M2)**(M2-1),factorial(M2-1))
    return 4*D*D*N1*p**M1 + 12*D*D*N2*p**M2
for k in [250,280,300,320,330,340,360,400]:
    t=tot(k,binom=False)
    print(k, float(t), float(budget), t<=budget, float(tot(k)) )
# generic D>=4 bound with 58^(M-1)
for k in [320,340]:
    p=F(2,k)
    for D in range(4,9):
        M1=D*D;M2=2*M1
        b=4*D*D*58**(M1-1)*p**M1+12*D*D*58**(M2-1)*p**M2
        print(k,D,float(b))
print("20e*16/15=",20*exp(1)*16/15)
# physical guess at beta=1, D=3 shapes
for name,terms in [("j0",[(9,9)]*3),("j1",[(18,9),(18,9),(9,18)]),("j2",[(36,9),(18,18),(18,18)]),("j3",[(36,18)]*3)]:
    s=sum(2*A*float(u)**M for A,M in terms); print(name, s)
print("2/6001=",2/6001)
