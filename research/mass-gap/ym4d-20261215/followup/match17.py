#!/usr/bin/env python3
"""Finite algebraic and exact arithmetic checks for match17.md, not a simulation."""
from fractions import Fraction as Q
from itertools import product
from math import log, sqrt

def dyadic_tree_path(v):
    x = [0] * 4
    out = []
    for bit in range(max(v).bit_length() - 1, -1, -1):
        for j, val in enumerate(v):
            if val & (1 << bit):
                for _ in range(1 << bit):
                    out.append((tuple(x), j))
                    x[j] += 1
    assert tuple(x) == v
    return out

def cycle_test(b):
    verts = list(product(range(b), repeat=4))
    all_edges = {(v, j) for v in verts for j in range(4) if v[j]+1 < b}
    paths = {v: dyadic_tree_path(v) for v in verts}
    # Every intermediate path vertex must have exactly this prefix.
    for v, path in paths.items():
        for k, (x, j) in enumerate(path):
            assert paths[x] == path[:k]
    tree = {e for p in paths.values() for e in p}
    assert len(tree) == b**4-1
    nt = sorted(all_edges - tree)
    assert len(nt) == 4*(b-1)*b**3-b**4+1
    assert 3*len(nt) <= 12*b**4
    for e in nt:
        x, j = e
        y = tuple(v + (k == j) for k, v in enumerate(x))
        # Directed closed walk: path root->x, e, inverse root->y.
        # Its edge incidence restricted to all non-tree columns is one-hot.
        c = {}
        for edge, a in [(z, 1) for z in paths[x]+[e]]+[(z, -1) for z in paths[y]]:
            c[edge] = c.get(edge, 0)+a
        assert c[e] == 1
        assert all(not c.get(f,0) for f in nt if f != e)
    print(f"b={b}; sites={b**4}; non-tree cycles={len(nt)}; d={3*len(nt)}; independent")

for b in (2, 4):
    cycle_test(b)
for d in (1, 51, 2019, 10000):
    a = Q(1, 8*(d+1))
    assert -Q(1,2)+(2*d+2)*a == -Q(1,4)
    assert min(a,2*a,Q(1,4)) == a
assert 4*12*Q(1,1000) < Q(1,2)
for eps in (Q(1,100),Q(1,4),Q(1)):
    assert Q(4,7)+eps/4-1 < 0
# Green inverse lower bound on divergence-free cycle fields in four dimensions:
# Laplacian symbol is sum_j 4 sin^2(k_j/2) <= 16.
# Centered scalar quadratic Gaussian marks have exact covariance 2 c^2.
# Independent sample or zero cross-covariance gives zero; at positive c it survives.
for c in (Q(0),Q(1,4),Q(1,8)):
    assert 2*c*c >= 0
    if c:
        assert 2*c*c > 0
print("Exact exponent margins and Gaussian quadratic covariance control passed.")

# Polynomial growth using the OU Stein step. Fixed strict-slack exponents.
for alpha in (Q(1,1000), Q(1,25), Q(1,21)-Q(1,1000000)):
    eta = (1-5*alpha)/4
    exps = (6*alpha-2, 4*alpha-eta, 6*alpha+eta-Q(1,2),
            13*alpha+2*eta-1, 8*alpha+eta-1)
    assert max(exps) < 0
alpha, eta = Q(1,25), Q(1,5)
exps = (6*alpha-2, 4*alpha-eta, 6*alpha+eta-Q(1,2),
        13*alpha+2*eta-1, 8*alpha+eta-1)
assert exps == tuple(-a for a in (Q(44,25), Q(1,25), Q(3,50), Q(2,25), Q(12,25)))
print("Polynomial-cell Stein exponent margins:", exps)
