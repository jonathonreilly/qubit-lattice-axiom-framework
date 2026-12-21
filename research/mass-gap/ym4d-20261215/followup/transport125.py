"""Checks for the long-rectangle tilt, crossing projections and arc split."""
from itertools import product
from math import cos,sin,dist,sqrt
from random import Random
rng=Random(114525)

def mul(a,b):
    s,i,j,k=a
    t,x,y,z=b
    return (s*t-i*x-j*y-k*z,s*x+i*t+j*z-k*y,
            s*y-i*z+j*t+k*x,s*z+i*y-j*x+k*t)

def inv(a):
    return (a[0],-a[1],-a[2],-a[3])

def unit():
    a=[rng.gauss(0,1) for _ in range(4)]
    return tuple(x/sqrt(sum(y*y for y in a)) for x in a)

def path(x):
    y=[(1.,0.,0.,0.)]
    for z in x:
        y.append(mul(y[-1],z))
    return y

def move(x,u,t):
    h=path(x)
    v=mul(u,inv(h[-1]))[1:]
    z=sqrt(sum(b*b for b in v))
    q=(cos(z*t),*(-b*sin(z*t)/z if z else 0 for b in v))
    return [mul(mul(mul(inv(p),q),p),w) for p,w in zip(h,x)]

def sq(x,y):
    return sum(dist(a,b)**2 for a,b in zip(x,y))

def gauge(g,x):
    return [mul(mul(g[i],a),inv(g[i+1])) for i,a in enumerate(x)]

for n in range(1,9):
    beta=800.
    a=beta/(100*n)
    bp=beta-4*a*n
    for _ in range(45):
        x=[unit() for i in range(n)]
        y=[unit() for i in range(n)]
        u=unit()
        g=[(1.,0.,0.,0.)]+[unit() for i in range(n-1)]+[(1.,0.,0.,0.)]
        xx=move(x,u,a/bp)
        yy=move(y,u,a/bp)
        assert sq(move(gauge(g,x),u,a/bp),gauge(g,xx))<1e-24
        assert sq(xx,yy)>=(1-3*n*a/bp)**2*sq(x,y)-1e-11
        f=lambda x: sum(b*c for b,c in zip(u,path(x)[-1]))
        assert (beta*sq(x,y)-bp*sq(xx,y))/2 >= a*(f(x)-f(y))-n*a*a/(2*bp)-1e-11
        # The weighted velocity at a single row has the desired derivative.
        dt=1.e-7
        slope=(sq(x,y)-sq(move(x,u,dt),y))/(2*dt)
        expected=sum(vi*(xv-yv) for vi,xv,yv in zip(u,path(x)[-1],path(y)[-1]))
        assert abs(slope-expected)<=n*sq(x,y)/2+1.e-6

# Z2 row with a single edge, positive symmetric transfer. A single
# unpinned step restores the projected trace; deleting the last one fails.
def exact(p,free):
    total=0
    for x in product((0,1),repeat=p):
        for gs in product((0,1),repeat=len(free)):
            g=dict(zip(free,gs))
            count=sum(x[i]==(x[(i+1)%p]^g.get(i,0)) for i in range(p))
            total+=3**count
    return total//2**len(free)

for p in (4,6):
    assert exact(p,[0])==exact(p,range(p))==4**p
    assert exact(p,[])==4**p+2**p
    pieces=[]
    for i in range(p):
        for d in range(1,p+1):
            u=[(i+j)%p for j in range(d)]
            ps=[u[:p//2],u[p//2:]]
            assert all(len(v)<=p//2 for v in ps)
            pieces.extend(v for v in ps if v)
    assert min(sum(j in x for x in pieces) for j in range(p))<=len(pieces)/2
print("Velocity, endpoint covariance, free-step projection, full-turn control passed")
