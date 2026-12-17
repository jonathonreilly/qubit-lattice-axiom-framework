"""MX46 check of pressure, two-record information and flat sectors.
Finite algebra by lead46. These are not Wilson samples."""
from fractions import Fraction as F
from itertools import product
from math import log

count=0
for b in range(4,33):
    s=2*b
    for n in range(s,15*s+1,2):
        q=n//b
        f=F(n,q*b)
        assert 2*(f*(2-F(s,n)))**3 == 2*F(2*(n-b),q*b)**3 <= 16
        assert F(n-q*b,s)+F(q,2)==F(n,s)
        count += 1
print("Nondivisible pressure comparisons",count)

# Exact symmetric three-state chain, invariant law uniform. Two unequal
# slab observations. R sums a constant projection and a rank-one remainder.
I=range(3)
g=(-1,0,1)
def r(l,x,y):
    return 1+F(3,2)*F(2,3)**l*g[x]*g[y]
def Z(l):
    return 1+F(2,3)**l
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))/3
def mark(l,a,x,y):
    return r(l,x,y) * F(4+(-1)**a*(x-y),8)
# Rational positive majorant for diag^{1/2}, charge the actual majorant.
j,u,v=4,2,11
d=[F(8,7),F(1),F(8,7)]
assert all(d[x]**2>=r(j,x,x) for x in I)
T=(0,1)
w=[[sum(mark(1,a,x,y)*d[x] for x in I)/3 for y in I] for a in T]
t=[[sum(mark(2,a,x,y)*d[y] for y in I)/3 for x in I] for a in T]
def refs(w):
    z=[a+b for a,b in zip(*w)]
    return [dot(a,z)/dot(z,z) for a in w],dot(z,z)
mu,A=refs(w)
nu,B=refs(t)
s=v+u+3
def law(a,c):
    return sum(mark(1,a,x,y)*r(u,y,z)*mark(2,c,z,h)*r(v,h,x)
                for x,y,z,h in product(I,repeat=4))/(81*Z(s))
Q={(a,c):law(a,c) for a,c in product(T,repeat=2)}
assert sum(Q.values())==1
U={(a,c):mu[a]*nu[c] for a,c in Q}
assert sum(U.values())==1
chi=sum(x*x/U[key] for key,x in Q.items())
assert chi<= A*B*Z(2*u)/Z(s)**2
assert all(Q[a,c]<=sum(w[a][x]*r(u,x,y)*t[c][y] for x,y in product(I,repeat=2))/(9*Z(s))
           for a,c in Q)
print("Two-block product reference, squared density",round(float(chi),9))
P={(a,c):F(4+2*(-1)**(a+c)+(-1)**a,16) for a,c in Q}
kl=lambda x,y:sum(float(t)*log(float(t/y[k])) for k,t in x.items())
assert kl(P,U)<=2*kl(P,Q)+log(float(chi))
print("Two-block entropy comparison passed")
for s in (16,64,256):
    eig=1-F(1,s*s)
    assert eig**s>=1-F(1,s)
    # A flat-odd sign is not neutral. For a neutral copy these powers
    # cannot be made small by passing to p=o(s).
    assert eig**(s//2) >= eig**s
print("Charged persistence versus the neutral norm test passed")
