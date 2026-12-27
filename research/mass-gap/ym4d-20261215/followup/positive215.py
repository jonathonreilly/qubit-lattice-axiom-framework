"""Positive components with genuinely shared input, in one cyclic dimension."""
from fractions import Fraction as F
from itertools import product
from math import prod

bits = (0,1)
def h(a,b):
    return F(1+a+b,100)
def weight(active):
    return sum(prod(h(z[i],z[(i+1)%len(z)]) for i in active)
               for z in product(bits,repeat=n))/F(2**n)
for n in (4,5,6,7):
    full = sum(prod(1+h(z[i],z[(i+1)%n]) for i in range(n))
               for z in product(bits,repeat=n))/F(2**n)
    trunc, expansion = F(0), F(0)
    for arr in product(bits,repeat=n):
        w = weight([i for i,x in enumerate(arr) if x])
        expansion += w
        if not any(arr[i]*arr[(i+1)%n] for i in range(n)):
            trunc += w
    assert expansion == full > trunc
    assert weight([0,1]) != weight([0])*weight([1])
    assert weight([0,2]) == weight([0])*weight([2])
    delta=F(3,100)
    assert full <= trunc*prod((1+delta**k)**n for k in range(2,n+1))
    # Empty and active bits. One active site cannot follow another.
    w = weight([0])
    def mat(A,B):
        return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
    G=[[1,w],[1,0]]
    U=[[F(1+h(i,j),2) for j in bits] for i in bits]
    def tr(A):
        B=A
        for _ in range(n-1):
            B=mat(A,B)
        return B[0][0]+B[1][1]
    assert tr(G)==trunc and tr(U)==full
    # Bound both matrix roots by bisection, then normalize at matched powers.
    def root(A):
        low,high=F(1),F(2)
        for _ in range(55):
            x=(low+high)/2
            if (x-A[0][0])*(x-A[1][1])<A[0][1]*A[1][0]:
                low=x
            else:
                high=x
        return low,high
    lo,hi=root(G)
    a,b=root(U)
    budget=1/(1-delta**2/(1-delta))
    assert 1 < a/hi <= b/lo <= budget
    assert budget**(-n)<=full/trunc*(lo/b)**n<=full/trunc*(hi/a)**n<=budget**n
print("PT215 common inputs, positive deletion and Perron normalization passed")
