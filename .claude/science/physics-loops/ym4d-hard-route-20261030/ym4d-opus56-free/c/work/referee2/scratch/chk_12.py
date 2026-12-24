import math, random
random.seed(2)
L=math.log1p
worst_b=0; worst_c=0; mn=1e9; arg=None
for _ in range(600000):
    m=random.randint(1,6)
    xs=[random.random()**random.choice([1,3,8,20])*random.choice([1,.3,.1,.03]) for _ in range(m)]
    S=sum(xs);S1=sum(x*x for x in xs);S2=sum(x**4 for x in xs)
    d=2*L(S)-L(S1); d1=2*L(S1)-L(S2)
    mn=min(mn,d)
    if 0<d<=.1:
        if S/d>worst_b: worst_b=S/d; arg=(S,d)
        worst_c=max(worst_c,d1/d**2)
print("log1p version: sup S/d =",worst_b,arg," sup d'/d^2 =",worst_c," min d =",mn)
# single eigenvalue extremal curve
b=c=0
for i in range(1,200000):
    S=i*1e-6
    d=2*L(S)-L(S*S)
    if d<=.1:
        b=max(b,S/d); c=max(c,(2*L(S*S)-L(S**4))/d**2)
print("one eigenvalue: sup S/d=",b," sup d'/d^2=",c)
