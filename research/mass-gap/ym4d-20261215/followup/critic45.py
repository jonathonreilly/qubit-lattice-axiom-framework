"""Small exact controls for CR45. No Wilson estimates tested numerically."""
from fractions import Fraction as Q
from itertools import product
import sympy as sp

# Ordered product of rational orthogonal matrices. One geometric edge occurs
# twice, with a reversed step. Hold the final column fixed during differentiation.
t = sp.Symbol("t")
def rotation(a, b, x):
    g = sp.eye(3)
    g[a, a] = g[b, b] = (1-x*x)/(1+x*x)
    g[a, b], g[b, a] = -2*x/(1+x*x), 2*x/(1+x*x)
    return g

def path(x):
    u = rotation(0, 1, x+t)
    return [u, rotation(1, 2, 2*x-3*t), u.T, rotation(0, 2, 1-x+2*t)]

def prod(ms):
    p = sp.eye(3)
    for m in ms:
        p = p*m
    return p

def dual(ms):
    return [(m.subs(t, 0), m.diff(t).subs(t, 0)) for m in ms]

a, v = path(sp.Rational(1, 3)), path(sp.Rational(-1, 5))
expected = (prod(a)-prod(v)).diff(t).subs(t, 0)
A, V = dual(a), dual(v)
parts = [sp.zeros(3) for _ in range(3)]
for i in range(len(A)):
    inc = (A[i][0]-V[i][0], A[i][1]-V[i][1])
    ms = A[:i]+[inc]+V[i+1:]
    for j in range(len(ms)):
        parts[(j > i)-(j < i)+1] += prod([m[int(s == j)] for s, m in enumerate(ms)])
assert sum(parts, sp.zeros(3)) == expected
assert all(m != sp.zeros(3) for m in parts)
print("ordered derivative exact, all three contributions nonzero")

# Affine endpoint checks identify strict losses and the failed crude extension.
for d in (Q(0), Q(1,100)):
    m = Q(5,6)-d/4
    small = Q(37,36)-d-m
    large = Q(13,12)-d-m
    assert 3*small + m/2 - 1 == -19*d/8
    assert 5*small - 1 == -Q(1,36)-15*d/4
    assert 5*large-1 > 0
    assert 4*large-1 == -3*d
    assert 3*large+3*m/2-2 == -21*d/8
    assert d/4+2*large+m/2-1 < 0
print("strict power margins for positive slack, crude large-window bound fails")

# Exact quantile model. Given either hidden sign, both marginals are uniform.
# Adjacent pairs are swapped only for the negative sign.
for h in (2, 7, 31):
    indices = list(range(2*h))
    for sign in (-1, 1):
        perm = [i if sign == 1 else i ^ 1 for i in indices]
        assert sorted(perm) == indices
        assert sum((-1)**i for i in perm) == 0
        assert max(abs(i-j) for i,j in zip(indices,perm)) <= 1
        assert all((-1)**(i+j) == sign for i,j in zip(indices,perm))
    # The single selected parity has zero return for two independent indices.
    # Its product with its partner on each side returns the same hidden sign.
    pairs = list(product(indices, repeat=2))
    assert sum((-1)**(i+j) for i,j in pairs) == 0
    assert sum((-1)**(i+j+(i^1)+(j^1)) for i,j in pairs) == len(pairs)
print("singular stack, individual parity returns 0, product return 1")
