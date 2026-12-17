"""MW54. Exact path checks and a finite reversible positive control."""
from fractions import Fraction as Q
from math import exp, cos, sin, log, pi, sqrt
from collections import defaultdict

c={0:Q(1)}
for n in range(1,26):
    nxt=defaultdict(Q)
    for j,v in c.items():
        for h,w in [(0,Q(3,2)),(-1,Q(-1,4)),(1,Q(-1,4))]:
            nxt[j+h]+=w*v
    c=nxt
    assert sum(c.values())==1 and sum(map(abs,c.values()))==2**n
    assert all(v>0 if j%2==0 else v<0 for j,v in c.items())
    assert sum(abs(v)*2**n for v in c.values())-1 == 4**n-1
    a = Q(2**n,n+1)
    assert abs((1+a)/2)+abs((1-a)/2)==a
    if n==2:
        assert c[1]!=0  # repeating one displacement twice cannot reach 1
        assert c[0] == Q(19,8)
print("signed sums, total variation, and one-label error through n=25")

def l(y):
    return log(1+sin(2*y)**2)
def obj(y):
    return l(y)**2-y*y
y=max((i/100000 for i in range(70001)),key=obj)
assert .19<sqrt(obj(pi/6))<sqrt(obj(y))<.20
assert Q(558,1000)**2 - Q(22,7)**2/36 > Q(19,100)**2
assert 2*(Q(3,11)+Q(3,11)**3/3)>Q(558,1000)
print("grid y, threshold", "%.5f"%y, "%.8f"%sqrt(obj(y)))

# Cyclic coordinate with positive transfer r I+(1-r)Π; a
# hidden independent bit has transfer s I+(1-s)Π.
# On each nonzero character q the two eigenvalues are r and rs.
# Project by summing traces with shifts, not by dropping the bit.
b=25
r,s=.71,.9999999
q=2*pi*2/b
def Z(k,t):
    return sum(cos(2*pi*k*j/b)*(1+s**t)*
               (1+(b-1)*r**t if j==0 else 1-r**t)
               for j in range(b))/b
for t in (1,2,7,15):
    assert abs(Z(0,t)-(1+s**t))<1e-12
    assert abs(Z(2,t)-r**t*(1+s**t))<1e-12
    assert abs((Z(2,t)/Z(0,t))**(1/t)-r)<1e-12
assert exp(l(q))*r>1
print("projected first-component ratio",r,"hidden rate", "%.2e"%-log(s))

# To see a false pass from an early normalized ratio, take two
# disjoint translation orbits: one fixed point and one regular b-cycle.
# R=(1-eps) blockdiag(1,rI+(1-r)Π)+eps Π_all is positive definite
# and strictly positive. Zero-sector eigenvalues 1, 1-eps.
eps=.01
rate=(1-eps)*r
assert rate*exp(l(q))/(2-eps)<1<rate*exp(l(q))
print("early factor %.6f, limiting factor %.6f"%
      (rate*exp(l(q))/(2-eps),rate*exp(l(q))))
def G(n,x):
    return (1+Q(2**n,n+1)+(1-Q(2**n,n+1))*x)*x**n/2
assert G(1000,Q(1))==1
assert G(1000,Q(1,2))<Q(1,1000)
assert G(1000,Q(3,5))>10**50
print("two-time baseline checks static, threshold atom and slower state")
