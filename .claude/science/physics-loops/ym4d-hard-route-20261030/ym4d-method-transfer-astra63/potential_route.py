import math
def g(x,r):return math.log1p(x)-math.log1p(x**r)/r
def inv(t,r):
    if t>=g(1,r):return float("inf")
    lo=0;hi=1
    for _ in range(36):
        m=(lo+hi)/2
        if g(m,r)>t:hi=m
        else:lo=m
    return hi
def move(x,a,b,t,h):
    if x>=1:return float("inf")
    for _ in range(3):
        x=inv(h/b*g(x,h/a),b/a)
        if x>=1:return x
    return x**(t/a)
def direct(x,a,b,t,h):
    # log Z ratio to change all lengths at old time, first comparison includes binary gain for time transform if t<=b
    for _ in range(3):
        x=inv(h/b*math.log1p(x),b/a)
        if x>=1: return x
    return x**(t/a)
def forward(end,aa,bb,x):
    A={(aa,bb):(x,None)}
    for a in range(aa,end+1):
        for b in range(max(bb,a+1),2*end+1):
            if (a,b) not in A:continue
            arg=A[a,b][0]
            if a+1<b and a<end:
                 cand=(arg**((a+1)/a),(a,b))
                 if cand[0]<A.get((a+1,b),(1,))[0]:A[a+1,b]=cand
            for h in range(b+1,min(4*a,2*end)+1):
                cand=(move(arg,a,b,a,h),(a,b))
                if cand[0]<A.get((a,h),(1,))[0]:A[a,h]=cand
    for final in [(aa,bb),(4,8),(6,12),(8,16),(10,20),(12,24),(16,32),(end,2*end)]:
        p=final
        if p not in A:continue
        path=[]
        while p:
            z,prev=A[p]
            if prev is None or prev[0]==p[0]:path.append(p)
            p=prev
        print(final,A[final][0],2*g(A[final][0],2),list(reversed(path)))
for v in [.00813,.010,.012]:
    print("x",v)
    forward(24,2,3,inv(math.log1p(v),1.5))
for p in [1/16,.063,.064,.065]:
   x=inv(p/2,2)
   print("raw",p,x,-2*math.log(x),x**(8/7))
for a in [.02,.0201,.0205,.021,.022]:
    x=-math.log(a); y=x*7/4
    print(a,2*g(a**(7/8),2),g(a,1.75),3*math.log1p(a)-x*a/(1+a)+4*x*a**(7/4)/(1+a**(7/4)))
