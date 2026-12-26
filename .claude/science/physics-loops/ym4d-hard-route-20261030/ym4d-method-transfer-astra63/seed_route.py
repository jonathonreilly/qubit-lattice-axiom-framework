import math
def grow1(z,p,r):
    b=r*math.log1p(z)
    L=0;H=1
    h=lambda y:math.log1p(y)-math.log1p(y**p)/p
    if b>=h(1):return math.inf
    for j in range(45):
        y=(L+H)/2
        if h(y)>b:H=y
        else:L=y
    return H
def step(a,b,newa,newb,x,show=0):
    if b!=newb:
        for _ in range(3):
            x=grow1(x,b/a,newb/b)
            if show:print(b, newb,a,round(x,9),end=" | ")
    x=x**(newa/a)
    if show:print("next",newa,newb,x)
    return x
def routes(T,end):
    A={}
    for i in range(T,1,-1):
        for j in range(4*i,i,-1):
            good=(.005,None) if j==2*i and i==T else (0.,None)
            if i+1<j and i<T:
                hh=A[i+1,j][0]**(i/(i+1))
                if hh>good[0]: good=(hh,(i+1,j))
            for k in range(j+1,4*i+1):
                hh=A[i,k][0]
                if hh>0:
                    z=hh
                    for r in range(3):z=math.expm1((math.log1p(z)-math.log1p(z**(j/i))/(j/i))*j/k)
                    if z>good[0]:good=(z,(i,k))
            A[i,j]=good
    def display(a,b):
        path=[(a,b)]
        while A[a,b][1]:
            a,b=A[a,b][1]
            path.append((a,b))
        out=[x for j,x in enumerate(path) if j==0 or j==len(path)-1 or path[j+1][0]==x[0]]
        return A[out[0]][0],out
    for root in end:print(T, root,display(*root))
for i in [4,6,8,10,12,14,16,20,24,32]: routes(i,[(2,3),(2,4)])
