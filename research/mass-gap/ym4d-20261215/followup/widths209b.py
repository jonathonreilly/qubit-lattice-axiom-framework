"""Finite controls for WD209b. Standard library only."""
from fractions import Fraction as F
from math import log,exp
from itertools import product

def mass(x,y):
    return [[F(3,10),F(1,10)],[F(1,5),F(2,5)]][x][y]

M=F(0)
for x,y,z,t in product(range(2),repeat=4):
    s=mass(x,y)*mass(z,t)
    inv=mass(x,t)*mass(z,y)
    M+=s*(s/inv-1)
marg=F(0)
for x,y in product(range(2),repeat=2):
    a=sum(mass(x,j) for j in range(2))
    b=sum(mass(j,y) for j in range(2))
    marg+=mass(x,y)**2/(a*b)
assert 0<marg-1<M
# At large likelihood cost, paying for every failed coin loses the bound.
for beta in (1000,10000):
    price=F(2**beta)
    coin=F(1,(2+beta)**5)
    fail=F(1,2**(2*beta))
    assert price*coin>1 and 2*coin+10*price*fail<F(1,10000)
    for p in (coin, F(1,2),F(4,5),F(1)-1/price):
        pf=max(0,p-coin)
        assert min(price,1/(1-p))-1 <= 2*p+4*price*pf
# Nonsymmetric marked transfer U. UU* has trace 15 and determinant 1.
# U = [[1, 2], [1, 3]]. The unmarked rank-one T has all entries 4.
hi=(15+221**.5)/2
a,b=2,15
for j in range(1,40):
    t=exp(log(b)/(2*j))/8
    assert t>=hi**.5/8-1e-13
    a,b=b,15*b-a
assert abs(t-hi**.5/8)<1e-13
assert abs(t-(2+3**.5)/8)>1e-3  # repeating U without reflection
print('crossed likelihood, exceptional charges and reflected repetition passed')
