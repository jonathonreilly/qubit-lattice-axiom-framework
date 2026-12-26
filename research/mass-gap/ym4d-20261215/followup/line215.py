"""Finite algebra and adverse controls for LN215. No Wilson data."""
from fractions import Fraction as F
from itertools import product
from math import prod

def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]

def tr(*args):
    a = args[0]
    for b in args[1:]:
        a = mul(a, b)
    return sum(a[i][i] for i in range(len(a)))

# Two signed slabs at unequal spacings in (2), row units fixed throughout.
P = [[3, 1], [1, 3]]
B = [[1, 2], [2, -1]]
C = [[2, -1], [-1, -2]]
z = tr(*([P]*8))
left = abs(tr(B, P, C, P, P, P))**4
parts = tr(*([B]*4))*tr(*([C]*4))
assert parts < left <= parts*z**2  # omission of the empty-arc factors fails

# A boundary variable on directions 0,1 and another on 2,3.
# Weights are q=(1,16)/17, with the common denominator restored at the end.
bits = (0, 1)
w = (1, 2)
f = ((-4, 3), (2, -1))
def sew(power):
    t = {(a,b,c,d): (w[a]*w[c])**power*f[a][c]*(a == b)*(c == d)
         for a,b,c,d in product(bits, repeat=4)}
    for i in range(4):
        rows = sorted({key[0] for key in t})
        cols = sorted({key[1:] for key in t})
        m = [[t[(r,)+j] for j in cols] for r in rows]
        gram = mul(list(zip(*m)), m)
        assert sum(v*v for v in t.values())**2 <= (
            min(len(rows),len(cols))*sum(v*v for row in gram for v in row))
        t = {tuple(zip(j,k)): gram[a][b] for a,j in enumerate(cols)
             for b,k in enumerate(cols)}
    return F(t[()],17**8)

# Direct periodic sum, independent of the successive flattenings.
direct = F(0)
for x in product(bits, repeat=8):
    weight = prod(w[a]**4 for a in x)
    value = prod(f[x[2*k+l]][x[4+2*i+j]] for i,j,k,l in product(bits,repeat=4))
    direct += F(weight*value,17**8)
assert sew(1) == direct > 0
assert sew(2) != direct  # wrong fractional weight at face intersections
print("signed Holder and four seam contractions", direct)
