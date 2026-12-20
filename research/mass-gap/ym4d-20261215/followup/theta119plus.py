"""TH119 sec. 5. Finite moment and contraction checks, no random simulation."""
from math import atan, log, exp, sqrt, ceil, pi
from fractions import Fraction as F
from itertools import product

# Exact moments over a truncated geometric tail. Integral of
# (1-x^2)^m on [0,1] follows the indicated recursion by parts.
for B,eps in [(1,1/16),(20,1/16),(1024,1/32)]:
    h=log(32*B/eps)
    a=exp(-h)
    b=ceil(h/log(2))
    assert 2**(-b)<=a
    J=[F(1)]
    for m in range(1,2*b):
        J.append(J[-1]*F(2*m,2*m+1))
    for k in [1., .2, .001, a/100]:
        r=k*k
        p=r/(1+r)
        linear=sum(p**i*float(J[i-1]) for i in range(1,b+1))
        square=sum(p**max(i,j)*float(J[i+j-2])
                   for i in range(1,b+1) for j in range(1,b+1))
        one=k*(atan(1/k)-atan(a/k))
        two=h*r/2*log((1+r)/(a*a+r))
        expectation=2/pi*(one+linear)
        moment=4/pi**2*(two+square+2*one*linear)
        assert -1e-12<=k-expectation<=2*a
        assert expectation**2<=moment+1e-20
        assert moment<=4*h*h*r
        assert 1+sum(p**i for i in range(b))<=3
# At tiny k, the old uniform prior fails the new conditional variance scale.
k=1e-10
assert k*atan(1/k)>1000*h*h*k*k

# A repeated pin changes the empirical covariance. Test the variance at each row.
u=[(F(1),F(0)),(F(3,5),F(4,5)),(F(1),F(0)),(F(5,13),F(12,13))]
n=len(u)
M=[[sum(x[i]*x[j] for x in u)/n for j in (0,1)] for i in (0,1)]
rho=(1+sqrt(1-4*(M[0][0]*M[1][1]-M[0][1]**2)))/2
for x in u:
    s=sum((x[0]*y[0]+x[1]*y[1])**2 for y in u)/n
    assert s==sum(x[i]*M[i][j]*x[j] for i,j in product((0,1),repeat=2))
    assert float(s)<=rho
assert s!=sum((x[0]*y[0]+x[1]*y[1])**2 for y in set(u))/len(set(u))
# Verify the deterministic inference at worst signed perturbations.
for eps in (F(1,16),F(1,128)):
    for x,y in product((-1,1),repeat=2):
        t=eps/(1-2*eps)
        assert 1+x*t-(1-2*eps+y*t) < 6*eps*(1+x*t)
        assert 1+x*eps-(1-10*eps+y*eps)>=6*eps*(1+x*eps)
print("TH119 capped votes, row variance and two-period margins pass")
