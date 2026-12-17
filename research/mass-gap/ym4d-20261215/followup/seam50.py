"""Python 3. Finite noncommuting examples, not a statistical simulation."""
from itertools import product
from math import sin, cos, log, expm1, fsum, sqrt

def times(q,r):
    a,b,c,d=q
    w,x,y,z=r
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y-b*z+c*w+d*x, a*z+b*y-c*x+d*w)

def conjugate(q):
    return (q[0],-q[1],-q[2],-q[3])

def angle(k,t):
    return (cos(t),)+tuple(sin(t) if i==k else 0 for i in range(3))

def face(v,u,t):
    p=angle(0,0)
    for i in [0,1,2,3]:
        q=times(angle(0,u[i]*t),v[i])
        p=times(p,q if i<2 else conjugate(q))
    return 1-p[0]

side=5
active={(x,i) for x in product(range(1,side-1), repeat=4) for i in (0,1)}
path_edges=set()
for dest in product(range(side),repeat=4):
    x=[0]*4
    for i in range(4):
        for _ in range(dest[i]):
            path_edges.add((tuple(x),i))
            x[i]+=1
assert active.isdisjoint(path_edges)
assert not {(x,i) for x in product(range(1,side-1), repeat=4)
            for i in (2,3)}.isdisjoint(path_edges)
print("active edges",len(active),"tree",len(path_edges),"intersection",0)
u=[1.,-.2,.5,.75]
du=u[0]+u[1]-u[2]-u[3]
for eps in [.08,.04,.02,.01]:
    v=[angle(i%3,(i+1)*eps/4) for i in range(4)]
    step=0.0002
    fp,f0,fm=[face(v,u,t) for t in [step,0.,-step]]
    first=(fp-fm)/(2*step)
    second=(fp-2*f0+fm)/step**2
    linear=du*(v[0][1]+v[1][1]-v[2][1]-v[3][1])
    assert abs(first-linear)<6*eps**2 and abs(second-du**2)<6*eps
    print("scale %.2f errors/allowed powers %.4f %.4f"%(eps,
          abs(first-linear)/eps**2,abs(second-du**2)/eps))
for n in [8,16,64,256]:
    assert n**3*(1-cos(3.141592653589793/n))>=2*n
for L in [16,32,64,128]:
    slow=.5*(L**2-log(2*log(L)))  # error bounded by exp(-L^2)*log L
    fast=-.5*log(-expm1(-2*log(L)))
    assert slow>L**2/3 and fast<1/L**2
    print("L=%d reverse slow %.3f fast %.6f"%(L,slow,fast))
print("Float tolerances illustrative only. No Wilson sampling.")
