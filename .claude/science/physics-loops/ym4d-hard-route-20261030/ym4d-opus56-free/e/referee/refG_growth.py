# independent check of (1957)-(1959): minimal X solving h log(1+y) = b log(1+X) - a log(1+X^{b/a}), X<1
import math
def solve(y,a,b,h):
    L=h*math.log1p(y)
    f=lambda X:b*math.log1p(X)-a*math.log1p(X**(b/a))
    if L>=f(1.0): return None
    lo,hi=0.0,1.0
    for _ in range(200):
        m=(lo+hi)/2
        if f(m)>L: hi=m
        else: lo=m
    return hi
def route(y,pairs,verbose=False):
    a,b=pairs[0]
    for (t,h) in pairs[1:]:
        for k in range(3):
            if h!=b:
                y=solve(y,a,b,h)
                if y is None: return None
        y=y**(t/a)
        a,b=t,h
        if verbose: print((t,h),y)
    return y
long=[(2,4),(3,5),(4,6),(5,8),(6,10),(8,13),(10,16),(13,20),(17,26),(21,33),(27,41),(32,50),(32,64)]
short=[(3,4),(4,6),(4,8)]
one=[(2,3),(2,4),(3,5),(4,6),(5,8),(6,10),(8,13),(10,16),(13,20),(16,25),(16,32)]
print("0.0049 (2,3)->(4,8):",route(0.0049,[(2,3)]+short))
print("0.0144 (2,4)->(4,8):",route(0.0144,[(2,4)]+short))
print("0.0085 (2,3)->(32,64):",route(0.0085,[(2,3)]+long))
print("0.0272 (2,4)->(32,64):",route(0.0272,[(2,4)]+long[1:]))
print("0.00813 (2,3)->(16,32):",route(0.00813,one,True))
# largest seeds that still work
def best(pairs,target=0.005):
    lo,hi=0,0.1
    for _ in range(60):
        m=(lo+hi)/2; r=route(m,pairs)
        if r is not None and r<=target: lo=m
        else: hi=m
    return lo
print("max seed at (2,3) for (16,32) route:",best(one)," for (32,64) route:",best([(2,3)]+long))
