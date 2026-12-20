"""Finite algebra for SA114. Python 3, standard library. No Wilson draws."""
from fractions import Fraction as Q
from itertools import product
from math import log

# Enumerate a full-support sign law with four rectangles of two sites each.
# Inter-rectangle dependence can be invisible to the individual signs.
words = list(product((-1, 1), repeat=8))
P = {w: Q(8 + 2*w[0]*w[1]*w[2]*w[3] + w[4]*w[6] +
           2*w[0]*w[2]*w[4]*w[6] + w[1]*w[5], 8*256) for w in words}
assert sum(P.values()) == 1 and min(P.values()) > 0

def marg(a, b):
    d = {}
    for w, p in P.items():
        d[w[a:b]] = d.get(w[a:b], 0) + p
    return d

def entropy(a, b):
    return sum(-float(p)*log(p) for p in marg(a, b).values())

def predictor(a, i):
    d = marg(a, i+1)
    return {x: (d[x+(1,)] - d[x+(-1,)])/p for x,p in marg(a, i).items()}

squared = Q()
for i in range(8):
    a = 2*(i//2)
    f, g = predictor(0, i), predictor(a, i)
    squared += sum(p*(f[w[:i]]-g[w[a:i]])**2 for w,p in P.items())
cost = sum(entropy(i, i+2) for i in range(0, 8, 2)) - entropy(0,8)
plane = entropy(0,4)+entropy(4,8)-entropy(0,8)
inside = sum(entropy(i,i+2)+entropy(i+2,i+4)-entropy(i,i+4)
             for i in (0,4))
assert abs(cost-plane-inside) < 1.e-13 and min(plane, inside)>0
assert 0 < squared < 2*cost and squared > 2*inside
print("mean-square sum", squared, "KL", round(cost,9),
      "within-plane KL alone fails", squared>2*inside)

# Exact rectangle incidence and separation at two model scales.
for j in (6, 12):
    m = 2**j
    S = m**11
    L = S//(64*11*j)
    K = m//4
    R = L*(L//K)
    n = R*L*K
    assert 2*n >= L**3 and R >= L and (L+R)*L*K <= 2*n
    assert L**2>m and K<=m
print("rectangle counts and reduced expansion size ok")

# Exact arithmetic for angular cuts, including images of the earlier groups.
D = Q(1024)
for group in (0,1,2,3):
    points = [(t, *[(-D if i==group else Q(0)) for i in range(1,4)])
              for t in (-1, 1)]
    for j in range(1,4):
        a = D/2**(4-j)
        if group == j:
            assert all(x[0]+x[j] < -a for x in points)
            break
        assert all(x[0]+x[j] > -a for x in points)
        images = []
        for x in points:
            y = list(x)
            y[0],y[j] = -a-x[j],-a-x[0]
            images.append(tuple(y))
        points += images
    if group == 0:
        assert len(points)==16 and max(x[0] for x in points[2:])<=-D/8
print("three reflection cuts and separation ok")
gamma = Q(23,22)
assert 1<gamma<Q(12,11) and 3-Q(12,11)==Q(21,11)
assert 3-gamma>Q(21,11) and 3-gamma<2
print("strict exponent interval", gamma, "edge coefficient", 3-gamma)
