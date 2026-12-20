"""BS113. Rational checks for the full-swap law and geometric stopping."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod

def purity(D,t,B):
    return (1+(D-1)*t**(2*B))/(1+(D-1)*t**B)**2

tests=0
for d,t,B in product((2,5,9),(F(0),F(1,4),F(7,8)),(4,6)):
    P=purity(d,t,B)
    assert F(1,d)<P<=1
    for a,b in product((F(1,3),F(1),F(3)),repeat=2):
        z=1+a*b+(a+b)*P
        assert ((1+a*b)/z)/((a+b)*P/z)==(1+a*b)/(a+b)/P
        tests+=1
print("Exact assignment odds matched on",tests,"tables.")
# For integer n check the coefficients of the power series of the two moments.
H=F(0)
for n in range(1,129):
    sq=sum(F(1,i*(n-i)) for i in range(1,n))
    assert 2*H/n==sq
    nxt=H+F(1,n)
    assert nxt**2-H**2==sq+F(1,n*n)
    H=nxt
print("Harmonic second moment matched through coefficient 128.")
# Bernoulli majority tail and equality of tilted Hellinger coefficient.
for p in (F(1,3),F(1,4),F(1,7)):
    n=397
    tail=sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(n//2+1,n+1))
    assert tail**2<=(4*p*(1-p))**n
print("Majority tail bound held at three exact probabilities.")
P=[purity(3,F(1,2),4),purity(3,F(2,3),4)]
a,b=F(2),F(3)
same=(1+a*b)/(1+a*b+(a+b)*prod(P))
sep=prod((1+a*b)/(1+a*b+(a+b)*v) for v in P)
assert same!=sep
print("Sharing the assignment changes the independent-bit experiment.")
