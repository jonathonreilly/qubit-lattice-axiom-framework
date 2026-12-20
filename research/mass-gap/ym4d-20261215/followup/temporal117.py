"""Exact finite controls for the TM117 flow, cost, and BD117 scalar dual."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import isqrt
for r in (4,16):
    N = r*isqrt(r)
    for i, side in product(range(3),range(2)):
        flow = Counter()
        for x in product(range(r), repeat=3):
            u = list(x)
            while u[i] != (r-1)*side:
                if not side: u[i] -=1
                flow[tuple(u)] += 2*side-1
                if side: u[i] +=1
        assert sum(v*v for v in flow.values()) <= r**5
        div = Counter()
        for x,v in flow.items():
            u = list(x)
            u[i]+=1
            div[x] -= v
            div[tuple(u)] += v
        for x in product(range(r),repeat=3):
            assert div[x] == (r if x[i]==(r-1)*side else 0)-1
    assert r*N*N == r**4 and r*r*N*N == r**5
    assert F(1,isqrt(r)) / (r*r*N) == F(1,r**4)
    assert F(r,r**3) == F(1,r**2)
    # Zero-mean triangular wave, including two outside steps, no root fixed.
    f=[min(t,N//2-t) for t in range(N//2)]
    f=[0]+f+[-v for v in f]+[0]
    assert sum(f)==0
    assert sum(x*x for x in f) >= F(N**3,100)
    assert sum((x-y)**2 for x,y in zip(f,f[1:])) <= N+1
for n in (2,3,5,11):
    a=F(n-1,n)
    for p in (0,1,2,3,5):
        for u in range(-n-1, n+2):
            s=F(p,3)
            left = s**(n-1)*u - n*(a*s**n+F(1,n)-s**(n-1))
            right = max(F(0),1+F(u,n))**n-1
            assert left <= right
            if s==max(F(0),1+F(u,n)): assert left==right
print("TM117 normal flow, precision choices, alternating-wave cost and BD117 dual pass")
