"""TJ191. Finite conditional laws checked by enumerating a binary circle."""
from itertools import product
from collections import defaultdict
import math

n = 13
states = list(product((-1,1),repeat=n))
def weight(x):
    return math.exp(.63*sum(a*b for a,b in zip(x,x[1:]+x[:1])))

masses = [weight(x) for x in states]
total = sum(masses)
def data(r):
    # One-stride version with an origin sign.
    groups = defaultdict(lambda:[0.,0.,0.,0.])
    for x,v in zip(states,masses):
        key = tuple(x[i] for i in range(r+1,n-r))
        p = v/total
        u = groups[key]
        for i,c in enumerate((1,x[0],x[-2],x[2])):
            u[i] += p*c
    a = b = delta = refl = 0.
    for w,z,l,h in groups.values():
        a += z*z/w
        b += (z-l)**2/w
        delta += z*(z-h)/w
        refl += z*(z-l)/w
    assert abs(delta-refl)<1e-11
    return a,b,delta

A,B,D = zip(*(data(r) for r in range(1,6)))
for i in range(2,5):
    assert B[i] <= 2*D[i]+A[i-2]-A[i]+1e-11
    assert B[i] <= B[i-1]+1e-11
assert B[4] <= D[2]+D[4]+.5
wrong = sum(w*(1-x[0]*x[2]) for x,w in zip(states,masses))/total
assert wrong > abs(D[4])+.01
print("one displaced defect and whole-path reuse",D[4],wrong)
