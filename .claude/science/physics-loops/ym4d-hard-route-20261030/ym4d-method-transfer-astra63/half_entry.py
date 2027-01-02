from pilot_flow import start,g,step
import math
def inside(h):
    x=math.exp(-start(1,h))
    return math.exp(-start(1,h)) if h<0.6931 else 1.
def out(h):
    x=inside(h)
    for _ in range(2):
        x=math.exp(-step(-math.log(x),2,1,2))
    return x,x*x
for h in [.06,.063,.07,.072,.075,.076,.08,.085,.09,.1,.12,.13,.15,.16,.18,.2]:
    print(h,inside(h),out(h))
print('costs')
for A in [.06,.1,.12,.14,.16,.18,.2,.22,.24,.25,.27,.3,.32,.34,.36,.4,.45,.5]:
    print(A,inside(A),2*math.log1p(inside(A)**2))
def two(n,p):
    mu=start(n,p)
    old=n
    for b in range(2*n,4*n):
        for j in range(2):
            a=max(old,min(b-1,round(.514*b)))
            mu=step(mu,b,a)
            old=a
    return mu*4*n
for n in [3,12,24,120]:
    lo=0;hi=.25
    for _ in range(25):
        h=(lo+hi)/2
        if two(n,h)<6.82:hi=h
        else:lo=h
    print(n,lo)
