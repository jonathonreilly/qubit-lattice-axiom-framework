import math
from math import exp,log,pi
print("== 1.2")
d=0.1
print("e^.1-1",math.expm1(.1),"  S bound .106^2",.106**2," ratio expm1(d)/d at .1",math.expm1(.1)/.1)
# sharp max of S/d subject to e^d>=(1+S)^2/(1+S^2)
def Smax(d):
    lo,hi=0.0,1.0
    for _ in range(200):
        m=(lo+hi)/2
        if (1+m)**2/(1+m*m)<=exp(d): lo=m
        else: hi=m
    return lo
print("sharp S/d for d in (0,.1]:",max(Smax(x/1000)/(x/1000) for x in range(1,101)))
print("2*.54^2",2*.54**2)
print("== Thm 1 chain, eps=1/100")
e=.01
s2=2+.6*e; print("step2",s2)
s3=2*2.006+.6*2.006**2*e; print("step3",s3, "0.6*2.006^2",.6*2.006**2)
s4=2*4.04+.6*4.04**2*e; print("step4",s4, "abs",8.2*e)
print("step5",.6*8.2**2)
print("== 2.2")
z0=2.0**-10
print("2+.6z0",2+.6*z0," .6*2.001^2",.6*2.001**2," 8*zeta1",8*2.5*2**-20)
print("2.3: 128*3e-5",128*3e-5," eps",2e-5+128*3e-5," 50eps",50*(2e-5+128*3e-5)," log5/2",log(5)/2," log5",log(5))
print("== 3.1: log2(2.5*2^-10)",math.log2(2.5*2**-10))
for r in (4,6,8,100,1e6): print("r",r,"r(1-2^{-6/r})",r*(1-2**(-6/r)))
for k in (1,2,3): print("k",k,"(8*2^k-2)/2^k",(8*2**k-2)/2**k)
print("== 6.4: 32*.5*2/36^2",32*.5*2/36**2, "1/40",1/40)
print("== 6.5")
print(" kappa min with |eta|=.02:",1-(.5+.02)/.95,"  .55/(-log .45)",.55/(-log(.45)),"  .95*.688",.95*.688)
q=exp(-.65*1.4*16); print(" q",q," -log(1-q)",-math.log1p(-q))
print("== 7: 2*5e-7*16",2*5e-7*16," 2*5e-7*8",2*5e-7*8," 128*64",128*64," *1e-7",8192e-7," eps",3e-5+8192e-7," 50 eps",50*(3e-5+8192e-7))
print(" log20/8",log(20)/8," log20/2",log(20)/2)
print("== sup eps check for thm1 induction: 50*eps<=1/2:",50*.01)
