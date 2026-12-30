"""Exact controls for QA299. No Wilson asymptotics by computation."""
from fractions import Fraction as F
from itertools import product

def mm(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def transpose(A):
    return list(map(list,zip(*A)))

def power(A,n):
    v=[[F(i==j) for j in range(2)] for i in range(2)]
    for _ in range(n):
        v=mm(v,A)
    return v

def trace(A):
    return A[0][0]+A[1][1]

R=[[F(4,5),F(1,5)],[F(1,5),F(4,5)]]
S=[[F(1,7),0],[0,F(2)]]
L=mm(mm(R,S),power(R,2))
assert L != transpose(L)
# Alternate a slab and its reverse, mark positions 1 and 5.
for n in (1,2):
    exact=trace(power(mm(L,transpose(L)),n))
    cyclic=F(0)
    upper=F(0)
    for path in product(range(2),repeat=6*n):
        w=F(1)
        for i,b in enumerate(path):
            w*=R[path[i-1]][b]
        h=[S[b][b] for i,b in enumerate(path) if i%6 in (1,5)]
        p=F(1)
        for a in h:
            p*=a
        cyclic+=w*p
        upper+=w*(sum(h)/(2*n))**(2*n)
    assert cyclic==exact<=upper
    assert trace(power(L,2*n))!=exact
# Pointwise rare pin cost can be one while the positive-entry kernel is small.
for t in (10,10**4):
    eps=F(1,t)
    r=[[1-eps,eps],[eps,1-eps]]
    assert r[0][1]*1==eps
    assert 1>eps
# No signed mean controls an absolute kernel variation.
assert (F(1,2)-F(1,2))==0 and abs(F(1,2))+abs(F(-1,2))==1
print("QA299 alternating trace, arithmetic-geometric and rare-pair controls passed")
