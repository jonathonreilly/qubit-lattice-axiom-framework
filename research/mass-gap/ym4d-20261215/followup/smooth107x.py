"""Reversible finite tests for SM107x, no sampling."""
from fractions import Fraction as F
from itertools import product

def mul(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def power(a,l):
    z=a
    for _ in range(l-1): z=mul(z,a)
    return z
def trace(a):
    return sum(r[i] for i,r in enumerate(a))
for n in (3,4,7):
    P=[[F(i==j,4)+F(3,4*n) for j in range(n)] for i in range(n)]
    K=[[P[i][j] if i*j else F(0) for j in range(n)] for i in range(n)]
    row=sum(x*x for x in P[0])
    for l in range(1,12):
        assert row**l<=max(r[0] for r in power(P,l))
    for b in (2,4,6):
        weight=F(0)
        for path in product(range(1,n),repeat=b):
            x=F(1)
            for i in range(b): x*=P[path[i-1]][path[i]]
            weight+=x
        assert weight==trace(power(K,b))<trace(power(P,b))
    print(n,'states, 11 operator estimates and 3 cyclic comparisons')
for k in (32,128,512,2048):
    # beta=m^7, m=2^k and r=2^{k+ceil(log2 k)} in this base-two check
    assert k.bit_count()==1
    ratio=F(2**k,k**6*(1+k+k.bit_length())**2)
    print('log2 m',k,'beta/(r^6 log2(2r)^2) floor log2 proxy',
          ratio.numerator.bit_length()-ratio.denominator.bit_length())
