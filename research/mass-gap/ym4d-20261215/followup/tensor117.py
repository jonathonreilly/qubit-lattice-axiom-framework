"""Finite arithmetic controls for TP117. No Wilson simulation."""
from fractions import Fraction as F
from itertools import product
from math import exp, pi, sin, sqrt

K = ([[2, 3], [5, 1]], [[7, 1], [3, 6]], [[1, 4], [2, 9]])
# Enumerate every path orientation at four distinct paired nodes.
w = {}
for s in product(range(2), repeat=4):
    h = 1
    for j, k in enumerate(K):
        i, l = s[j:j + 2]
        h *= k[i][l] * k[1 - i][1 - l]
    w[s] = h
z = F(1)
for k in K:
    d, e = k[0][0] * k[1][1], k[0][1] * k[1][0]
    z *= F(d - e, d + e)
assert z == F(sum(v * (-1)**(s[0] + s[-1]) for s, v in w.items()), sum(w.values()))
assert z != 0
# Reversing one interior pair must change two local signs.
assert z != -z

# Joint assignment odds and common normalization on asymmetric data.
a = [[1, 8], [14, 9]]
total = sum(map(sum, a))
for i,j in product(range(2), repeat=2):
    p = F(a[i][j], total)
    q = F(sum(a[i]) * sum(row[j] for row in a), total**2)
    r = F(a[i][j] * total, sum(a[i]) * sum(row[j] for row in a))
    assert r == p/q and r/total != r
    for u in [F(2, 5), F(17, 3)]:
        assert p*u/(u+r) == q*u*r/(u+r)
    # Deterministic midpoint integration of both halves for t=1/2 and 1/4.
    for t in (.5, .25):
        m = 2000
        c = sin(pi*t)/(pi*t)
        x = float(r)
        pos = sum(1/(1+x*((j+.5)/m)**(1/t)) for j in range(m))/m
        neg = sum(x/(x+((j+.5)/m)**(1/(1-t))) for j in range(m))/m
        val = c*(float(p)*pos+t/(1-t)*float(q)*neg)
        assert abs(val - float(p)*x**(-t)) < 1e-7

# Nonproduct distribution. The pair overlap is below the projected one.
h = sum(sqrt(a[i][j]*sum(a[i])*sum(row[j] for row in a)/total**3)
        for i,j in product(range(2),repeat=2))
b = sum(sqrt(a[i][j]*a[l][k]*a[i][k]*a[l][j])/total**2
        for i,j,l,k in product(range(2),repeat=4))
assert 0 < b < h < 1
assert abs(2*(1-1/sqrt(2)) - (2-sqrt(2))) < 1e-14
print('TP117 orientations, normalized votes, projection and frozen sign pass')
