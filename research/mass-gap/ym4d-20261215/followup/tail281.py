"""HT281. Mask compensation, even moments and the physical margins."""
from itertools import product
from fractions import Fraction as F
from math import prod, comb
pi=F(355,113)
c=11/(3*pi*pi)
x=F('3.14')/10
gamma=10*(x*x/2-x**4/24)
a=F('.70')
assert min(F('20.76')*c-7,(12+3*gamma)*c-4,16*c-4,F('10.38')*c-3)>a
n=7
for b in range(1,2**n):
    # A support is a union of whole components of the retained path.
    closed=b|((b<<1)%(2**n))|(b>>1)
    good=0
    for m in range(2**n):
        if m&b!=b: continue
        split=any((m>>i)&3==3 and (b>>i)&3 in (1,2) for i in range(n-1))
        if not split: good+=1
    assert good*2**closed.bit_count()==2**n
t=F(1,16)
for p in (2,4,6):
    for N in range(1,5):
        full,even=F(0),F(0)
        for eps in product((-1,1), repeat=N):
            f=prod(1+t*e for e in eps)
            g=prod(1-t*e for e in eps)
            full+=f**p
            even+=((f+g)/2)**p
        assert full/2**N==sum(comb(p,j)*t**j for j in range(0,p+1,2))**N
        assert 1<=even/2**N<full/2**N
print("HT281 finite mask, parity moments and exponent checks passed")
