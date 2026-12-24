# own evaluation of the enlargement recursion (1957)-(1958), the clipped version and the infinite step (double precision, log1p)
from math import log1p, exp, log
def enlarge(y,a,b,h):
    lhs=h*log1p(y)
    f=lambda X: b*log1p(X)-a*log1p(X**(b/a))
    if lhs>=f(1.0): return None
    lo,hi=0.0,1.0
    for _ in range(200):
        m=(lo+hi)/2
        if f(m)<lhs: lo=m
        else: hi=m
    return hi
def run(y,route,rate=False):
    S=y; ok=True
    for (a,b),(t,h) in zip(route,route[1:]):
        assert 0<a<b<=h and t>=a
        X=S
        if h>b:  # no side changes when h==b
          for _ in range(3):
            X=enlarge(X,a,b,h)
            if X is None: return None
        if rate: ok=ok and (10*X*exp(a/6)<1) and 5*t<=4*h
        S=X**(t/a)
    return S,ok
r1=[(2,3),(2,4),(3,5),(4,6),(5,8),(6,10),(8,13),(10,16),(13,20),(16,25),(16,32)]
r2=[(2,3),(2,4),(3,5),(4,6),(5,8),(6,10),(8,13),(10,16),(13,20),(17,26),(21,33),(27,41),(32,50),(32,64)]
r3=[(2,3),(2,4),(3,5),(4,6),(5,8),(6,10),(8,12),(10,16),(13,20),(17,25),(21,31),(25,37),(30,43),(35,50),(41,57),(48,65),(56,74),(64,84),(76,98),(90,114)]
print("S(16;32^3) <=",run(0.00813,r1)[0]); print("S(32;64^3) <=",run(0.0085,r2)[0],"from .00813:",run(0.00813,r2)[0])
s,ok=run(0.00813,r3,True); print("S(90;114^3) <=",s,"all rate tests",ok,"exp(-15)/100=",exp(-15)/100)
def sup(route,test,rate=False):
    lo,hi=0.005,0.03
    for _ in range(50):
        m=(lo+hi)/2; x=run(m,route,rate)
        if x is not None and test(x): lo=m
        else: hi=m
    return lo
print("largest admissible seed, route to (16,32):",sup(r1,lambda x:x[0]<=.005))
print("largest admissible seed, route to (32,64):",sup(r2,lambda x:x[0]<=.005))
print("largest admissible seed, rate route:",sup(r3,lambda x:x[1] and x[0]<=min(3e-9,exp(-15)/100),True))
y=min(3e-9,exp(-15)/100); a,b=90,114
for it in range(3):
    X=y; fs=[]
    for _ in range(3):
        Xn=enlarge(X,a,b,2*b); fs.append(Xn/X); X=Xn
    print("doubling",a,"factors",fs,"after",X,"<=",exp(-a/6)/10); y=X*X; a*=2; b*=2
    if y<1e-300: break
print("--- table after (1958)")
sh=[(3,4),(4,6),(4,8)]
print("0.0049 (2,3)->(4,8):",run(0.0049,[(2,3)]+sh)); print("0.0144 (2,4)->(4,8):",run(0.0144,[(2,4)]+sh))
print("0.0272 (2,4)->(32,64):",run(0.0272,r2[1:]))
