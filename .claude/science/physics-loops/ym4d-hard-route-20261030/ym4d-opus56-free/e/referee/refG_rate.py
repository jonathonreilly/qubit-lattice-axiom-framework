# independent check of the route of CCXCVII.1 and the claims (2016)-(2017)
import math
from refG_growth import solve
pairs=[(2,3),(2,4),(3,5),(4,6),(5,8),(6,10),(8,12),(10,16),(13,20),(17,25),(21,31),(25,37),(30,43),(35,50),(41,57),(48,65),(56,74),(64,84),(76,98),(90,114)]
y=0.00813; (a,b)=pairs[0]; ok=True
for (t,h) in pairs[1:]:
    Y=y
    for k in range(3): 
        X=solve(Y,a,b,h); assert X>=Y; Y=X
    c1=4*h>=5*t; c2=10*Y*math.exp(a/6)<1; c3=10*Y*1.1814**a<1
    # direct check of the consequence S(m;clipped h) <= Y^{m/a} <= e^{-m/6}/10 for a<=m<=t
    c4=all(Y**(m/a)<=math.exp(-m/6)/10 for m in range(a,t+1))
    ok&=c1 and c2 and c3 and c4 and a<b<=h and a<=t
    y=Y**(t/a); print((a,b),"->",(t,h),"third cap Y=%.6e"%Y,"10 Y 1.1814^a = %.4f"%(10*Y*1.1814**a),"after time step %.6e"%y,c1,c2,c3,c4)
    a,b=t,h
print("all ok:",ok," final cap %.6e (author 2.39416e-9), e^(-a/6)/100 = %.4e"%(y,math.exp(-a/6)/100), "e^(1/6)=",math.exp(1/6))
# largest seed at (2,3) for which this route still satisfies everything
def works(y):
    a,b=pairs[0]
    for (t,h) in pairs[1:]:
        Y=y
        for k in range(3):
            Y=solve(Y,a,b,h)
            if Y is None: return False
        if 10*Y*math.exp(a/6)>=1: return False
        y=Y**(t/a); a,b=t,h
    return y<=3e-9 and y<=math.exp(-a/6)/100
lo,hi=0.005,0.02
for _ in range(60):
    m=(lo+hi)/2
    if works(m): lo=m
    else: hi=m
print("largest seed S(2;3^3) for which this route works: %.6f"%lo)
