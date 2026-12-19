import math
from pilot_flow import g,step,start
def h(y):
    z=math.exp(-start(1,y))
    return 2*math.log1p(z*z)-math.log1p(z**4)
def res(y,delta,d):
    for _ in range(d):y=h(y)+2*delta
    return y,h(y)
for d in [1,2,3]:
    for A in [.25,.3,.35,.4,.45,.5,.525,.55,.56,.57,.58,.59,.6,.625]:
        lo=0;hi=.25
        for _ in range(42):
            k=(lo+hi)*.5
            x,y=res(A,k,d)
            if x>[0,.099,.176,.3][d] or x>=math.log(2):hi=k
            else:lo=k
        print(d,A,round(lo,5),round((1-math.exp(-lo))/2,5))
def mone(N,p):
    mu=start(N,p)
    for i in range(N,2*N):
        a=i
        for _ in range(2):
            mu=step(mu,2*i,a,2)
    return mu*4*N
for n in [3,5,6,7,8,9,10,11,12,24,48,96]:
    lo=0;hi=.25
    for _ in range(24):
        h0=(lo+hi)/2
        if mone(n,h0)<6.82:hi=h0
        else:lo=h0
    print(n,lo,math.exp(-mone(n,.095)/2))
