import math
def grow(x,p,a,m=3):
    if x>=1: return math.inf
    for i in range(m):
        b=a*math.log1p(x)
        L=0;H=1
        h=lambda y:math.log1p(y)-math.log1p(y**p)/p
        if b>=h(1):return math.inf
        for j in range(45):
            y=(L+H)/2
            if h(y)>b:H=y
            else:L=y
        x=H
    return x
def mval(p,a,m=3):
    lo=0;hi=.3
    for i in range(40):
        x=(lo+hi)/2
        if grow(x,p,a,m)**a<x:lo=x
        else:hi=x
    return lo
for p in [1.25,1.4,1.5,1.65,1.75,2,2.25,2.5,3]:
    print(p, [round(mval(p,a),6) for a in [1.10,1.20,1.25,1.4,1.5,1.67,2]])
# bound at t, (b)^3 by replacing sides and raising via powers, limit via steps to t=60
def thresholds(T):
    A={}
    for i in range(T,1,-1):
        for j in range(3*i,i,-1):
            p=j/i
            if i==T:good=(.005,'end')
            else:good=(0.,'none')
            if i+1<j and i<T:
                hh=A[i+1,j][0]**(i/(i+1))
                if hh>good[0]: good=(hh,'power')
            if j<3*i:
                hh=A[i,j+1][0]
                if hh>0:
                    z=hh
                    for r in range(3):z=math.expm1((math.log1p(z)-math.log1p(z**p)/p)*j/(j+1))
                    if z>good[0]: good=(z,'grow')
            # larger increments
            for k in range(j+2,3*i+1):
                hh=A[i,k][0]
                if hh>0:
                    z=hh
                    for r in range(3):z=math.expm1((math.log1p(z)-math.log1p(z**p)/p)*j/k)
                    if z>good[0]:good=(z,'grow'+str(k))
            A[i,j]=good
    return A
A=thresholds(60)
for i in range(2,12):print(i,[(j,round(A[i,j][0],7),A[i,j][1]) for j in range(i+1,2*i+2)])
