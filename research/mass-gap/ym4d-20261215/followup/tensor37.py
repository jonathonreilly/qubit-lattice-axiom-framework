"""Finite algebra controls for AT37, no lattice gauge simulation. Python 3."""
from fractions import Fraction as Q
from itertools import product
from math import cos, sin, pi


def transpose(a):
    return list(zip(*a))


def mul(a, b):
    bt = transpose(b)
    return [[sum(x*y for x, y in zip(s, t)) for t in bt] for s in a]


def pair(a, b):
    return sum(x*y for s, t in zip(a, b) for x, y in zip(s, t))


def column(a):
    return [[t] for t in a]


# One stationary two-state crossing. The odd input has norm one in L^2(pi).
R = [[Q(3, 4), Q(1, 4)], [Q(1, 4), Q(3, 4)]]
g = [1, -1]
read = [[1, -1], [1, 0], [0, -1]]
paths = [(s, t, R[s][t] / 2) for s in range(2) for t in range(2)]
S = lambda s, t: Q(sum(a[s]*a[t] for a in read), len(read))
target = sum(p*g[s]*g[t]*S(s, t) for s, t, p in paths)
direct = sum(p*abs(g[s]*g[t])*S(s, t)**2 for s, t, p in paths)
bad = sum(p*g[s]*g[t]*S(s, t)**2 for s, t, p in paths)
assert bad < target**2 <= direct
# At u=1, R^{-1}g=2g. Work in the uniform orthonormal basis.
h = column([2, 2])
hh = [[Q(x*y, 2) for (x,) in h] for (y,) in h]
V = [[[a[i]*b[i]*z for z in row] for i, row in enumerate(R)]
     for a, b in product(read, repeat=2)]
trace = sum(pair(v, mul(mul(R, v), hh)) for v in V) / len(V)
gram = sum(pair(v, w)**2 for v, w in product(V, repeat=2)) / len(V)**2
assert trace == 4*direct
assert trace**2 <= gram*pair(R, R)*pair(hh, hh)
print("endpoint, signed mistake, absolute, padded", target**2, bad, direct, trace)

# Two mirror lists, same periodic field. Exact 4 x 4 Ising torus with
# weights 4 on equal neighbours and 1 otherwise. Mark a time difference
# on columns 0 and 2. Small geometry tests trace identities only.
spins = list(product((-1, 1), repeat=4))
M = [2**sum(x[i] == x[(i+1) % 4] for i in range(4)) for x in spins]
T = [[M[i]*M[j]*4**sum(u == v for u, v in zip(x, y))
      for j, y in enumerate(spins)] for i, x in enumerate(spins)]
T2 = mul(T, T)
Z = pair(T2, T2)
W = [[(x[0]-y[0])*(x[2]-y[2]) for y in spins] for x in spins]


def marked(k):
    return [[s*w**k for s, w in zip(row, marks)] for row, marks in zip(T, W)]


lists = list(product((0, 1), repeat=2))
K = {x: mul(marked(x.count(0)), marked(x.count(1))) for x in lists}
total = 0
for X, Y in product(lists, repeat=2):
    def both(z):
        a = 1
        for j in Y:
            a *= z[j] - z[j+1]
        for j in X:
            a *= z[-j] - z[-j-1]
        return a
    D = list(map(both, spins))
    # Rotate the two marked slabs to opposite time slices.
    rotated = sum(D[i]*D[j]*t*t for i, row in enumerate(T2)
                  for j, t in enumerate(row))
    assert pair(K[X], K[Y]) == rotated
    # Empty gaps s=t=2 with u=1. Check Q and the n-2u Gram padding.
    Dmatrix = [[d if i == j else 0 for j in range(16)]
               for i, d in enumerate(D)]
    assert pair(Dmatrix, mul(mul(T2, Dmatrix), T2)) == rotated
    graded = sum(D[i]*D[j]*t*t for i, row in enumerate(T)
                 for j, t in enumerate(row))
    assert graded == pair(Dmatrix, mul(mul(T, Dmatrix), T))
    total += rotated
independent = Q(total, len(lists)**2*Z)
shared = Q(sum(pair(k, k) for k in K.values()), len(lists)*Z)
assert independent < shared
# Independent raw enumeration from nearest-neighbour weights and marks.
numerator = denominator = 0
for s in product(spins, repeat=4):
    z = 4**sum((s[t][i] == s[t][i-1]) + (s[t][i] == s[t-1][i])
               for t in range(4) for i in range(4))
    b = [(s[t][0]-s[t-1][0])*(s[t][2]-s[t-1][2]) for t in range(4)]
    denominator += z
    numerator += z*(b[1]+b[2])**2*(b[3]+b[0])**2
assert denominator == Z and independent == Q(numerator, 16*denominator)
print("rotated square, shared-list mistake", independent, shared)

# Fourier lower bounds and the balancing exponent.
for ell in (1, 3, 9):
    for J in (1, 2, 4, 8):
        for k in range(1, 64):
            p = pi*k/64
            if p*J*ell <= 1:
                amp = sum(cos(j*p*ell) for j in range(J))/J
                assert amp >= cos(1) - 1e-14
            if p*J*ell > 0.5:
                c = sum(sin(j*p/2)**4 for j in range(1, 20*J*ell+1))/(20*J*ell)
                assert c >= (1-pi/10)**2/4 - 1e-14
for u in range(1, 8):
    for v in range(1, 8):
        x, y = Q(u, 15), Q(v, 9)
        for j in range(32):
            alpha = Q(j, 31)
            assert max(min(alpha, x), Q(3, 2)*y-alpha/2) >= min(x, y)
print("Fourier windows and dyadic balance tested")
