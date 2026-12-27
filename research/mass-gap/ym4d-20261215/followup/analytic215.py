"""Exact finite controls for AN215. No Wilson asymptotic is tested."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

# Compute each plaquette coefficient by literal cube incidence, then
# compare to the product of discrete second-difference stencils.
axes = range(4)
for face in combinations(axes,2):
    other = [i for i in axes if i not in face]
    actual, expected = defaultdict(F), defaultdict(F)
    for base in product((-1,0),repeat=4):
        for offset in product((0,1),repeat=2):
            pos = list(base)
            for i,v in zip(other,offset):
                pos[i] += v
            actual[tuple(pos)] -= F(1,64)
    for x in product((-1,0),repeat=2):
        pos = [0]*4
        for i,v in zip(face,x):
            pos[i] = v
        actual[tuple(pos)] += F(1,4)
        expected[tuple(pos)] += F(1,4)
        for s in product((-1,0,1),repeat=2):
            for i,v in zip(other,s):
                pos[i] = v
            expected[tuple(pos)] -= F(prod(2-abs(v) for v in s),64)
    assert actual == expected and sum(actual.values()) == 0
    assert all(sum(k[i]*v for k,v in actual.items()) == 0 for i in axes)
    assert any(sum(k[i]**2*v for k,v in actual.items()) != 0 for i in axes)

# One-dimensional signed spacing and a change of order of absolute values.
def mul(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def power(a,k):
    z = [[1,0],[0,1]]
    for _ in range(k):
        z = mul(z,a)
    return z
def tr(a):
    return a[0][0]+a[1][1]
P = [[3,1],[1,3]]
def moment(d,p,h):
    T = power(P,d)
    A = mul(mul(T,[[h[0],0],[0,h[1]]]),T)
    return F(tr(power(A,p)),tr(power(P,2*d*p)))
for g in ((1,-1),(-3,2),(1,1)):
    assert moment(3,4,g)**3 <= moment(1,12,g)
assert moment(3,4,(1,-1)) < moment(3,4,(1,1)) == 1
print("cube coefficients, nonzero quadratic term, signed and unsigned roots")
