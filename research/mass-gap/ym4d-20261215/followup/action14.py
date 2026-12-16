"""Separated Wick graph and spectral checks. Finite algebra only."""
from fractions import Fraction as Q
from itertools import product
from math import factorial

def graphs(slots):
    if not slots:
        yield ()
        return
    i=slots[0]
    for k,j in enumerate(slots[1:],1):
        if i!=j:
            for rest in graphs(slots[1:k]+slots[k+1:]):
                yield ((i,j),)+rest

def wick(n,cross):
    ans=0
    for pairs in graphs([i for i in range(n) for _ in range(2)]):
        for colors in product(range(3),repeat=n):
            if all(colors[i]==colors[j] for i,j in pairs):
                v=Q(1,2**n)
                for i,j in pairs:
                    if (i<2)!=(j<2):
                        v*=cross
                ans+=v
    return ans

assert wick(1,1)==0
assert wick(2,1)==Q(3,2)
assert wick(3,1)==3
assert wick(4,0)==wick(2,1)**2
assert wick(4,1)>wick(4,0)
for a,s in product((Q(1,3),Q(2),Q(11,7)),(0,1,3,15)):
    rate=2*a+s
    integral=1/rate
    for k in range(1,8):
        integral*=k/rate
    assert Q(3,2)*integral/factorial(7)==Q(3,2)/rate**8
for n in range(2,14):
    assert Q(4*n,6*n)==Q(2,3)
    assert 4*n*Q(1,6*n+1)<Q(2,3)
    assert 4*n*Q(1,6*n-1)>Q(2,3)
print("separated pairing, vacuum factorization, spectral normalization and scale checks passed")
