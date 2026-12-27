"""Exact sign and degree controls for the stationary rank comparison."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod

# A small Walsh expansion. Orthogonality fixes the squared error separately.
n = 5
rho = Q(1, 8)
bits = tuple(product((-1, 1), repeat=n))
def polynomial(z, k):
    a = [Q(1)]
    for j in z:
        a = [p+rho*j*q for p,q in zip(a+[0],[0]+a)]
    return sum(a[:k+1])
for k in range(n+1):
    error = [prod(1+rho*j for j in z)-polynomial(z,k) for z in bits]
    assert sum(d*d for d in error)/len(bits) == sum(
        comb(n,j)*rho**(2*j) for j in range(k+1,n+1))
    if k == 2:
        assert sum(map(abs,error))/len(bits) < Q(1,4)
# Reuse of one pair invalidates the n-fold score variance.
for reps in range(2,10):
    scores = tuple(product((-1, 1), repeat=reps))
    assert sum(Q(sum(s),reps)**2 for s in scores)/len(scores) == Q(1,reps)
    assert sum(Q(sum([j]*reps),reps)**2 for j in (-1,1))/2 > Q(1,reps)
assert Q(15,16)-Q(5,32)-Q(1,4)>Q(1,2)
print("Signed error, Walsh degrees and shared-copy failure verified.")
