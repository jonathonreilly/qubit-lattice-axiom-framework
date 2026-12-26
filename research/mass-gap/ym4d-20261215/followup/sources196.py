"""Exact two-label controls for the common permutation in the replica test."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb

n=3
m=[F(1,16),F(1,8),F(1,4)]
orders=list(permutations(range(n)))
a=sum(m)/n
b=sum(m[i]*m[j] for i in range(n) for j in range(i))/comb(n,2)
for k in range(1,5):
    # Independent products R_i of signs of means m_i, with independent copies.
    # A_i uniform independent and A'_i=R_i A_i realizes both fair marginals.
    first=second=F(0)
    for p in product(orders,repeat=k-1):
        x=m.copy()
        for pi in p:
            x=[v*m[j] for v,j in zip(x,pi)]
        first+=sum(x)/n
        second+=F(1,4)+sum(x[i]*x[j] for i in range(n) for j in range(i))/(2*n)
    count=len(orders)**(k-1)
    assert first/count==a**k
    assert second/count==F(1,4)+F(n-1,4)*b**k
    if k>1:
        assert sum(t**k for t in m)/n>a**k  # repeating a fixed placement
for n in range(2,500):
    k=1
    while 16**k<n:
        k+=1
    assert F(1,4)+F(n-1,4)*F(1,16)**k<F(1,2)
print("Common permutations, fixed-order perturbation and the trivial replica saving passed")
