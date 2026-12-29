"""SG267. Rational intervals only, Python 3."""
from fractions import Fraction as Q
from math import isqrt

class I:
    def __init__(self,a,b=None):
        self.l=Q(a)
        self.h=Q(b) if b is not None else self.l
        assert self.l<=self.h
    def __add__(self,x):
        x=box(x)
        return I(self.l+x.l,self.h+x.h)
    __radd__=__add__
    def __mul__(self,x):
        x=box(x)
        t=[a*b for a in (self.l,self.h) for b in (x.l,x.h)]
        return I(min(t),max(t))
    __rmul__=__mul__
    def __neg__(self): return I(-self.h,-self.l)
    def __sub__(self,x): return self+(-x)
    def __rsub__(self,x): return x+(-self)
    def __truediv__(self,x):
        x=box(x)
        assert x.l>0
        return self*I(1/x.h,1/x.l)
    def __rtruediv__(self,x): return box(x)/self

def box(x): return x if isinstance(x,I) else I(x)
def root(x):
    n=10**16
    a=isqrt(x.numerator*n*n//x.denominator)
    return I(Q(a,n),Q(a+1,n))

def log(x):
    assert isinstance(x,Q) and x>0
    if x<1: return -log(1/x)
    if x>2: return log(x/2)+log(Q(2))
    z=(x-1)/(x+1)
    a=sum((2*z**(2*i+1)/(2*i+1) for i in range(14)),Q(0))
    return I(a,a+2*z**29/(29*(1-z*z)))

def evaluate(x,n):
    Z=1+x
    V=1+x*x/n
    w=root(V)
    A=x*log(n/x)
    B=A*x/n
    h1,h2,h3=([Z]*3 if n==1 else [1+x/3,1-x/3,1-x])
    S=(6*h1+4*h2+h3)/w-11
    C=S-Q(23,100)
    assert C.h<=0 or C.l>=0
    if C.h<=0: C=I(0)
    g,eps=Q(7,25),Q(1,10**7)
    L=log(Z)-log(V)/2+(eps*S+g*C*C/2)/4
    h=(h3/w-1)/4
    K=3*log(Z)-A/Z+4*B/V
    D=((-7 if n==1 else 1)*A+3*h1*log(h1)+h2*log(h2))/w+(11+S)*B/V
    d=K+(eps+g*C)*D
    t=((-1 if n==1 else 1)*A+h3*B/V)/w
    return V/(Z*Z),L,h,d,t

p,L,h,d,t=evaluate(Q(128,1000),1)
q,J,k,e,r=evaluate(Q(165,1000),6)
tau=Q(-23,1000)
assert p>Q(7988,10000)
assert t.h<0 and r.l>0 and (k-h).h<0
assert (d+tau*t).l>Q(2,10000)
assert (e+tau*r).l>Q(2,10000)
assert (J-L+tau*(k-h)).h<Q(-8,10000)
print("SG267 signed drift obstruction passed")
