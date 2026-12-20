"""Small checks for AD109. Python standard library, no path integrals."""
from fractions import Fraction as F
from itertools import product
from math import sqrt, atan2, cos, sin

def mul(q,r):
    a,b,c,d=q
    e,f,g,h=r
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
def inv(q):
    a,b,c,d=q
    return (a,-b,-c,-d)
def power(q,t):
    x,*v=q
    l=sqrt(sum(a*a for a in v))
    ang=t*atan2(l,x)
    return (cos(ang),*(a*sin(ang)/l for a in v))
def norm(q,r):
    return sqrt(sum((x-y)**2 for x,y in zip(q,r)))

one=(1.,0.,0.,0.)
A=(cos(.54),sin(.54),0.,0.)
V=(cos(.26),0.,sin(.26),0.)
C=(cos(.18),0.,0.,sin(.18))
U=mul(C,V)
D=mul(mul(inv(A),C),A)
assert norm(mul(A,C),mul(C,A))>.01
for m in range(2,31):
    x=power(C,1/m)
    for z in range(m):
        g=power(C,z/m)
        k=power(D,z/m)
        assert norm(mul(A,k),mul(g,A)) < 1e-12
        if z==m-1:
            step=mul(mul(inv(g),U),inv(V))
        else:
            step=mul(inv(g),power(C,(z+1)/m))
        assert norm(step,x) < 1e-12
print("Noncommuting bridge alignment and last step for m=2..30 passed")

# Square roots of Bernoulli(9/25), Bernoulli(16/25) probabilities.
K=7
sites=list(product([0,1],repeat=K))
a=[F(4**sum(x)*3**(K-sum(x)),5**K) for x in sites]
b=list(reversed(a))
s=F(24,25)**K
assert sum(x*y for x,y in zip(a,b))==s
h=[x+y for x,y in zip(a,b)]
g=[x-y for x,y in zip(a,b)]
def transfer(f):
    p=sum(x*y for x,y in zip(a,f))
    q=sum(x*y for x,y in zip(b,f))
    return [x*p+y*q for x,y in zip(a,b)]
assert transfer(h)==[(1+s)*x for x in h]
assert transfer(g)==[(1-s)*x for x in g]
pi=[x*x/(2+2*s) for x in h]
assert sum(w for w,z in zip(pi,sites) if sum(z)<K/2)==F(1,2)
assert sum(a)**2>0
assert 1-sum(x*y for x,y in zip(h,a))**2/(2+2*s)==(1-s)/2
print("Exact Perron and centered modes, K=7. Empty record residual", (1-s)/2)

# Independent exact test of (3) with disjoint pin-dependent trial supports
# having the same trial mean. Here the support changes within level sets.
for t in range(1,8):
    pins=[[F(t,10),F(1,10),F(8-t,10),F(1,10)],
          [F(1,10),F(t,10),F(1,10),F(8-t,10)]]
    trials=[[F(1,2),0,F(1,2),0],[0,F(1,2),0,F(1,2)]]
    M=max(y/x for mu,nu in zip(pins,trials) for x,y in zip(mu,nu))
    for u,v in product(range(-3,4),repeat=2):
        f=[u,u,v,v]
        c=F(u+v,2)
        for mu,nu in zip(pins,trials):
            assert sum(y*z for y,z in zip(nu,f))==c
            h=sum(y*z for y,z in zip(mu,f))
            var=sum(y*(z-h)**2 for y,z in zip(mu,f))
            assert sum(y*(z-c)**2 for y,z in zip(mu,f))<=2*(1+M)*var
print("Gauge-dependent centers with common trial means passed exact checks")
