"""Exact finite controls for OC280. Neither Wilson trajectories nor a gap test."""
from fractions import Fraction as Q
from itertools import product

def mul(a,b):
    r,x,y,z=a
    R,X,Y,Z=b
    return (r*R-x*X-y*Y-z*Z, r*X+x*R+y*Z-z*Y,
            r*Y-x*Z+y*R+z*X, r*Z+x*Y-y*X+z*R)

def inv(a):
    return (a[0], *(-x for x in a[1:]))

one=(Q(1),Q(0),Q(0),Q(0))
def chain(*args):
    v=one
    for a in args:
        v=mul(v,a)
    return v

def unit(x,y,z):
    t=x*x+y*y+z*z
    return tuple(Q(a,t+1) for a in (1-t,2*x,2*y,2*z))

def check():
    g=[unit(i,2,i-1) for i in range(4)]
    h=[unit(1,i,3-i) for i in range(4)]
    A=[chain(g[i],h[i],inv(g[(i+1)%4])) for i in range(4)]
    assert chain(*A)[0]==chain(*h)[0]
    X=chain(inv(g[0]),g[2])
    Y=chain(h[2],inv(g[3]),g[1],h[1])
    rev=chain(g[3],h[3],X,Y,inv(X),h[0],inv(g[1]))
    assert chain(*(inv(u) for u in A))==inv(rev)
    assert chain(*A)[0]!=rev[0]
    assert all(chain(x,inv(x))==one for x in A)
    # One turn modulo 101. Nontrivial signed closures would refute this instance.
    steps=(1,3,9,27)
    def lifts(close):
        return [s for s in product((-1,1),repeat=5)
                if (sum(x*y for x,y in zip(s,steps+(close,))) - (sum(steps)+close))%101==0]
    assert len(lifts(-sum(steps)))==2 and len(lifts(7-sum(steps)))==1
    steps=(1,3,-3,27)
    assert len(lifts(-sum(steps)))>2
    # TV and repeated-event constants. Use pi<4 and sqrt(3/2)<2.
    assert Q(8,1000)+Q(2,1000)<Q(1,64)
    assert 2**16<64**7
    # A positive two-state transfer has arbitrary Perron concentration.
    # The sign involution exchanges coordinates. P is projection onto constants.
    # T = w w^t + b u u^t with w=(a,c), u=(-c,a).
    a,c=Q(9999,10001),Q(200,10001)
    b=Q(1,10000)
    assert a*a+c*c==1
    T=((a*a+b*c*c,(1-b)*a*c),((1-b)*a*c,c*c+b*a*a))
    assert sum(sum(x) for x in T)/2==(1+b)/2+(1-b)*a*c
    assert sum(sum(x) for x in T)/2<Q(3,5)
    assert abs(sum(sum(x) for x in T)-1)<Q(1,20)
    # Tensor with slow or massive signs. Omitting them changes the heat.
    m=32
    slow=1-Q(1,m*m)
    fast=1-Q(1,m)
    j=8*m
    assert 1+slow**j>Q(3,2) and 1+fast**j<Q(10,9)
    assert (1+b**j)*(1+slow**j)>Q(10,9)>1+b**j
    print("OC280 finite orientation, angular, cyclic and hidden-state controls passed")

if __name__=="__main__":
    check()
