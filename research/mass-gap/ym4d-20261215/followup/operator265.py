"""OP265 exact checks of ancillary postselection and power margins."""
from fractions import Fraction as Q
from itertools import product

eps = Q(1, 250)
one = Q(1)
assert (1+Q(1,400))**2 < 1+Q(1,100)
assert Q(1,500*400) > Q(1,10**6)
assert Q(1,200)-Q(1,500) > Q(1,10**6)
assert Q(1,40) - Q(1,100) > Q(1,100)

# Check reference Gram matrices before and after a positive effect.
def positive(m):
    a,b,d = m
    return a>=0 and d>=0 and a*d>=b*b

def sub(a,b,c=one):
    return tuple(x-c*y for x,y in zip(a,b))

def gram(x,y,e):
    def pair(u,v):
        a,b,d=e
        return u[0]*v[0]*a + (u[1]*v[0]+u[0]*v[1])*b + u[1]*v[1]*d
    return pair(x,x),pair(x,y),pair(y,y)

def normalize(a):
    return tuple(Q(x)/(a[0]+a[2]) for x in a)

def test(e):
    for z in product(range(-2,3), repeat=4):
        if not any(z):
            continue
        m=gram(z[:2],z[2:],(one,0,one))
        n=gram(z[:2],z[2:],e)
        if not positive(sub(n,m,1-eps)) or not positive(sub(m,n,one/(1+eps))):
            return False
        a,b,d = sub(normalize(n),normalize(m))
        assert a == -d
        assert 4*(a*a+b*b) <= (2*eps/(1-eps))**2
    return True

assert test((1+3*eps/5,4*eps/5,1-3*eps/5))
assert not test((1,2*eps,1))  # diagonal tests alone miss coherence
print("OP265 exact checks passed")
