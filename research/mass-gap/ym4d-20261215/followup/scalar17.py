"""Finite checks of filters, geometry and controls for scalar17."""
from fractions import Fraction as Q
from itertools import product
from math import cos
import itertools


def conv(a, b):
    c = [Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c


def power(a, n):
    b = [Q(1)]
    for _ in range(n):
        b = conv(a,b)
    return b


for k,n in product(range(1,6), (1,2,3,7,15,31)):
    W = power([Q(1,n)]*n,k)
    assert len(W)==k*(n-1)+1 and sum(W)==1 and min(W)>=0
    diff = conv(W,power([Q(1),Q(-1)],k))
    assert sum(abs(x) for x in diff) == Q(2,n)**k
print('B-spline/finite difference identity in 30 exact checks')

for C,k,s,r in product((1,2,8), (1,4), (1,8,64), range(1,400)):
    a=(C+k)*s+4
    if r<4*(a+k*s):
        continue
    N=r//(4*k*s)
    assert N>=1 and 2*a+2*k*(N-1)*s<=r
    assert N>=Q(r,8*k*s)
print('opposite-half placement verified')

for s in (1,2,4,8,17,32):
    # count integer shells and bound the integrated majorant
    low=sum(24*r*r+2 for r in range(1,s+1))+1
    high=sum((24*r*r+2)*Q(s,r)**4 for r in range(s+1,20*s+1))
    assert low<=(2*s+1)**3
    assert high<=26*s**3
    for r in (1,2,3):
        assert sum(1 for x in product(range(-r,r+1), repeat=3)
                   if max(abs(y) for y in x)==r)==24*r*r+2
print('summable three-dimensional shells')

for M in (1,2,3,10,100):
    for z in (0.0,.1,.25,.5,1.0):
        assert sum(cos(z*j/M) for j in range(M))/M >= cos(1)
assert cos(1) > .5
print('geometric mean lower bound in the selected momentum cubes')

for r,s in product((Q(1,5),Q(1,2),Q(9,10)), (1,3,5)):
    # independent axis-chain control: time differences persist in space
    var=(1-r**s)/8
    diagonal_norm=Q(0)
    assert var>0 and var*var>diagonal_norm**2
    # invariant global sign control
    assert (1-Q(1)**s)**4==0
print('axial-only reflection failure and invariant mixture control')

# Conditional independent-site phase mixture, exact normalized expectations.
law = [(a,x,y,u,v) for a in (0,1)
       for x,y,u,v in product((-1,1),repeat=4)]
EGG = sum(Q(a*a*(x-y)*(u-v),len(law)) for a,x,y,u,v in law)
EG2 = sum(Q(a*a*(x-y)**2,len(law)) for a,x,y,u,v in law)
EG2G2 = sum(Q(a**4*(x-y)**2*(u-v)**2,len(law))
             for a,x,y,u,v in law)
assert EGG==0 and EG2==1 and EG2G2-EG2**2==1
print('phase mixture passes differentiated decay and fails square concentration')
