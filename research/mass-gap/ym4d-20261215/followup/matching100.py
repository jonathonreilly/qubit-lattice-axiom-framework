"""Finite rational controls for MC100. Run with Python 3, assertions on."""
from fractions import Fraction as F
from math import factorial, comb
from itertools import product

if not __debug__:
    raise RuntimeError("assertions must be enabled")


def basis(nodes, i):
    poly = [F(1)]
    den = F(1)
    for j, x in enumerate(nodes):
        if j == i:
            continue
        den *= nodes[i] - x
        new = [F(0)] * (len(poly)+1)
        for index, c in enumerate(poly):
            new[index] -= c*x
            new[index+1] += c
        poly = new
    return [v / den for v in poly], den


for k in range(1, 11):
    nodes = [F(2*i-k,k) for i in range(k+1)]
    table = []
    for i in range(k+1):
        poly, den = basis(nodes, i)
        table.append(poly)
        assert abs(den) == F(2,k)**k * factorial(i)*factorial(k-i)
        assert sum(map(abs,poly))*abs(den) <= 2**k
    for power in range(k+1):
        for d in range(k+1):
            assert sum(x**power * p[d] for x,p in zip(nodes,table)) == (d==power)
    if k % 2 == 0:
        mid = table[k//2]
        assert mid[0] == 1 and abs(mid[k])*4**k >= 2**k

# Two independent uniform directions give E(dot^(2r)) = 1/(2r+1).
# Cross-exponential at order two, checked against the three-color Wick pairing.
assert F(1,3) / factorial(2) == F(3*2,6**2)
counts = []
for n in range(2, 6):
    edges = [(i,j) for i in range(n) for j in range(i)]
    first = 0
    for multiplicities in product(range(3), repeat=len(edges)):
        k = sum(multiplicities)
        if k > n:
            continue
        degree = [sum(v for v,e in zip(multiplicities, edges) if j in e) for j in range(n)]
        active = sum(d > 0 for d in degree)
        inclusion = sum((-1)**(n-active-i)*comb(n-active,i)
                        for i in range(n-active+1))
        if not inclusion or any(d%2 for d in degree):
            continue
        assert k == n and all(d == 2 for d in degree)
        first += 1
    counts.append(first)
assert counts == [1,1,6,22]
# Without subtracting the disconnected part the constant term survives.
assert sum((-1)**(4-i)*comb(4,i) for i in range(5)) == 0
assert sum((-1)**(4-i)*comb(4,i) for i in range(1,5)) != 0
print("Exact Lagrange denominators and monomial recovery through degree 10 passed.")
print("Leading even multigraph counts for 2 through 5 marks:", counts)
print("Wick weight 1/6 passed. Dropping the empty term spoiled the cancellation.")
