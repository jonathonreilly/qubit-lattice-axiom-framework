"""Exact angular checks for AP208b, in units with pi^2 C unscaled."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, prod

axes = range(4)
pairs = list(combinations(axes, 2))
zero = (0,)*4


def add(p, i, n=1):
    y = list(p)
    y[i] += n
    return tuple(y)


def bump(h, p, n):
    h[p] = h.get(p, 0)+n


def column(i, j):
    # Column 12 of the exterior square of the scaled radial reflection.
    h = {}
    if (i, j) == (1, 2):
        for a in axes:
            bump(h, add(zero, a, 2), 1)
    for x, y, sign in ((i, j, 1), (j, i, -1)):
        if y == 2:
            bump(h, add(add(zero, x), 1), -2*sign)
        if y == 1:
            bump(h, add(add(zero, x), 2), 2*sign)
    return h


def derivative(h, i, n):
    # H/|x|^(6+2n) -> (|x|^2 partial_i H - (6+2n)x_i H)/|x|^(8+2n)
    out = {}
    for p, c in h.items():
        if p[i]:
            for d in axes:
                bump(out, add(add(p, i, -1), d, 2), p[i]*c)
        bump(out, add(p, i), -(6+2*n)*c)
    return out


def crossed(n):
    result = {}
    e = add(zero, 0, n+2)
    for ij in pairs:
        for word in product(axes, repeat=n):
            h = column(*ij)
            for k, i in enumerate(word):
                h = derivative(h, i, k)
            for p, c in h.items():
                bump(result, p, 2**n*c*h.get(e, 0))
    assert result[e] == 4**n*factorial(n+2)*factorial(n+3)//12
    return result


def mean(p):
    if any(a % 2 for a in p):
        return F()
    return F(prod(prod(range(1, a, 2)) for a in p),
             prod(range(4, 4+sum(p), 2)))


def dot(h, g):
    return sum(a*b*mean(tuple(i+j for i, j in zip(p, q)))
               for p, a in h.items() for q, b in g.items())


ks = [crossed(n) for n in range(5)]
mixed = {}
signs = [1, -3, 2, 8, -4]
for n, h in enumerate(ks):
    for p, v in h.items():
        bump(mixed, p, signs[n]*v)
for n, h in enumerate(ks):
    assert dot(h, h) > 0
    assert dot(mixed, h)/dot(h, h) == signs[n]
    for f in ks[:n]:
        assert not dot(f, h)

# Singles alone can miss an off-diagonal component of the crossed tensor.
v = (1,0,0,0,0,0)
w = (0,1,0,0,0,0)
assert sum((a*b)**2 for a,b in zip(v,w)) == 0
norm2 = F()
for i,j in combinations(range(6),2):
    measured = F((v[i]+v[j])*(w[i]+w[j]), 2)
    entry = measured - F(v[i]*w[i]+v[j]*w[j], 2)
    norm2 += 2*entry**2
assert norm2 == F(1,2)
assert [8+4*j for j in range(3)] == [8,12,16]
print("Exact curl derivatives through order four, signed projections and polarization passed.")
