"""Finite high-precision tests of TH39 pressure step on transfer controls, no Wilson data."""
from decimal import Decimal as D, getcontext
from math import prod
getcontext().prec = 75
log2 = D(2).ln()
def lp(x):
    return max(D(0), x) + (1+(-abs(x)).exp()).ln()
def global_lz(dims,R):
    return lp(log2*(R**2-D(prod(dims))/(2*R**2)))
def lz(dims,R,m):
    V=prod(dims)
    # In each of four directions, independent cycles with eigenvalues 1, exp(-m).
    return global_lz(dims,R)+sum(D(V//s)*lp(-m*s) for s in dims)
def p(dims,R,m):
    return lz(dims,R,m)/prod(dims)
def pstar(n,m):
    return 3*lp(-m*n)/n
def logheat(j,n,R,m):
    return global_lz([j,n,n,n],R)+n**3*lp(-m*j)
bad=0
controls=0
for R in (16,26,36,50):
    for m in (D(0), D(1)/50, D(1)):
        n=2*R+2
        total=logheat(n,n,R,m)/n**4
        for s in range(R,n,2):
            h=2*(s//4)
            t=s+2
            r=D((t-s)*h)/(t*(s-h))
            delta=p([s]*4,R,m)-p([t]*4,R,m)
            cost=logheat(h,s,R,m)/(h*s**3)
            assert -D('1e-60') <= delta <= 4*r*cost/(1-4*r)+D('1e-60')
            bad += int(delta > r*cost+D('1e-60')) # one-axis secant without multiplicity
            controls+=1
            total+=4*r*cost/(1-4*r)
        assert p([R]*4,R,m)-pstar(n,m) <= total+D('1e-60')
    assert global_lz([R]*4,R)>log2*R**2/2-D('1e-60')
    # log(1+2^{-R^2}) <= 2^{-R^2} by log(1+y)<=y, at V=4R^4.
    assert prod([2*R,2*R,R,R])==4*R**4
assert bad>0
print('diagonal increments',controls,'lost-axis failures',bad)
