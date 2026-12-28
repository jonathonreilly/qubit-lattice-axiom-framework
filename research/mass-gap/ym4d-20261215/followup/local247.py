"""LL247 finite comparisons. No assertion of convergence from these checks."""
from math import exp, sqrt
from itertools import product

p = 1e-6
for h,u in [([1,1],[1,-p/(1-p)]), ([1/p,0],[0,0]),
            ([1/(2*p),1/(2*(1-p))],[500,-500*p/(1-p)])]:
    mass = [p,1-p]
    assert abs(sum(x*y for x,y in zip(mass,h))-1) < 1e-12
    assert abs(sum(x*y for x,y in zip(mass,u))) < 1e-12
    assert all(x*x<=y for x,y in zip(u,h))
    lhs = sum(x*y*y for x,y in zip(mass,u))
    shift = sum(x*(sqrt(y)-1)**2 for x,y in zip(mass,h))
    both = sum(x*(sqrt((1+y)/2+z)-sqrt((1+y)/2-z))**2
               for x,y,z in zip(mass,h,u))
    assert lhs <= 5*both+4*shift+1e-13
    if h==[1,1]:
        assert shift==0 and lhs>0

# A covariance column translation. An unscaled coordinate shift can lose.
mu,x,u = [60.,150.], [1.,-1.], 5.
def logp(t):
    a,b = (v-w for v,w in zip(t,mu))
    return -(a*a-2*.999*a*b+b*b)/(2*(1-.999**2))
good = [x[0]+u,x[1]+.999*u]
assert abs(logp(good)-logp(x)-(u*(mu[0]-x[0])-u*u/2)) < 1e-7
assert logp([x[0]+u,x[1]]) < logp(x)

def f(x):
    return 1+x[0]*x[1]+x[2]**2-x[3]**2
for r in (2,4,8):
    for x in product(range(1-r,r),repeat=4):
        assert 8*f(x)==sum(f(x[:i]+(x[i]+s,)+x[i+1:]) for i in range(4) for s in (-1,1))
    assert sum(f(x)**2 for x in product(range(-r,r+1),repeat=4)) >= (2*r+1)**4

assert p**4 < p and 1-(1-p)**4 <= 4*p
for m in (8,16,32):
    n=m**3
    columns=[[(-1)**((x&j).bit_count()) for x in range(n)] for j in range(m)]
    assert all(sum(a*b for a,b in zip(columns[i],columns[j]))==n*(i==j)
               for i in range(m) for j in range(i+1))
    assert sum(x*x for col in columns for x in col[:3])==3*m
    assert exp(-2/m)>exp(-2)
print("LL247 finite controls passed")
