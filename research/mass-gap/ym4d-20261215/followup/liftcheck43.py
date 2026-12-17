"""Finite diagnostics for LC43. Python 3 + NumPy. No field-ensemble data."""
from fractions import Fraction
from itertools import combinations, product
from math import exp, gcd, log1p, pi
import numpy as np

E = list(combinations(range(4), 2))
FA = range(8)
char = lambda x, y: (-1) ** ((x & y).bit_count() % 2)
F = np.array([[char(x, y) for y in FA] for x in FA])
assert np.array_equal(F @ F, 8 * np.eye(8))

def pair_index(edge):
    if 0 in edge:
        return edge[1] - 1
    return next(i - 1 for i in (1, 2, 3) if i not in edge)

def row_index(r, a, m):
    return sum((((a if r in edge else m) >> pair_index(edge)) & 1) << j
               for j, edge in enumerate(E))

# Character restrictions for every oriented row, with basis labels preserved.
idx = np.array([[[row_index(r, a, m) for a in FA] for m in FA] for r in range(4)])
tables = np.empty((8, 64), dtype=int)
for c, a, m in product(FA, repeat=3):
    tables[c, idx[0, m, a]] = char(c, a & m)
for r, c, m in product(range(4), FA, FA):
    v = F @ tables[c, idx[r, m]]
    assert np.array_equal(v, 8 * np.eye(8)[c & m])
assert np.all(tables.sum(axis=1)[[0, 7]] == [64, 8])
assert (tables[:, 0] == 1).all()
# Derive all forced equalities using only normalization and row positivity.
# A row of total one with a known value one kills all negative components there.
classes = list(range(64))
def join(x, y):
    a, b = classes[x], classes[y]
    if a != b:
        classes[:] = [min(a, b) if j in (a, b) else j for j in classes]
for r, a in product(range(4), FA):
    join(0, idx[r, 0, a])
while True:
    before = classes.copy()
    for r, m in product(range(4), FA):
        u = idx[r, m]
        if classes[u[0]] == classes[0]:
            for a in FA:
                if classes[u[a]] == classes[0]:
                    for b in FA:
                        join(u[b], u[a ^ b])
    if before == classes:
        break
assert len(set(classes)) == 8
assert len({classes[x] for x in idx[0, 7]}) == 8
for x, y in product(range(64), repeat=2):
    assert (classes[x] == classes[y]) == np.array_equal(tables[:, x], tables[:, y])
print("character projections", 4 * 8 * 8, "forced flux classes", len(set(classes)))

# Binary basis-change generators. Verify invariance of the Pfaffian sign.
def transform(q, L):
    A = np.zeros((4, 4), dtype=int)
    for j, (u, v) in enumerate(E):
        A[u, v] = A[v, u] = (q >> j) & 1
    B = L.T @ A @ L % 2
    return sum(int(B[u, v]) << j for j, (u, v) in enumerate(E))
survive = set(FA)
for i, j in product(range(4), repeat=2):
    if i == j:
        continue
    L = np.eye(4, dtype=int)
    L[i, j] = 1
    action = [transform(q, L) for q in range(64)]
    survive = {c for c in survive if np.array_equal(tables[c], tables[c, action])}
assert survive == {0, 7}
print("all shear-invariant point masses", sorted(survive))

# Solve the seam-repair equations directly on a 3x3x3 binary torus.
g = 3
vertices = list(product(range(g), repeat=3))
def plus(x, h):
    return tuple((a+b) % g for a, b in zip(x, h))
def step(x, j):
    return plus(x, tuple(int(i == j) for i in range(3)))
faces = [(x, i, j) for x in vertices for i, j in combinations(range(3), 2)]
links = [(x, i) for x in vertices for i in range(3)]
def mask(L):
    return sum(1 << links.index(l) for l in L)
def boundary(x, i, j):
    return mask([(x, i), (step(x, i), j), (step(x, j), i), (x, j)])
def sign(x, i, j, m):
    return int(x[i] == x[j] == 0) * ((m >> (3-i-j)) & 1)
def solvable(equations):
    basis = {}
    for row, rhs in equations:
        while row:
            k = row.bit_length()
            if k not in basis:
                basis[k] = (row, rhs)
                break
            v, r = basis[k]
            row, rhs = row ^ v, rhs ^ r
        if not row and rhs:
            return False
    return True
for h, m in product(vertices, FA):
    assert solvable((boundary(x, i, j), sign(x, i, j, m) ^ sign(plus(x, h), i, j, m))
                    for x, i, j in faces)
print("solvable seam repairs", len(vertices) * 8)

# A non-involutive closing map commuting with all flat flips, on signed blocks.
# Each slice has eight sign labels and a 3-cycle. These are algebraic controls.
states = list(product(FA, range(3)))
def perm(a, t=0):
    return np.array([states.index((u ^ a, (v+t) % 3)) for u, v in states])
def ratio(u, v):
    return Fraction(2*u*v, u*u+v*v) if u or v else Fraction(0)
totalA, totalB, z4 = 0, 0, 0
shift, shift_direct, swap = Fraction(0), 0, Fraction(0)
negative = 0
signed_proposal = [Fraction(0) for c in FA]
basis = np.array([[1, 0, 1, 1], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, 1]])
conj = [transform(x, basis) for x in range(64)]
assert len(set(conj)) == 64 and not np.array_equal(tables[:,conj], tables)
for m in FA:
    # Strictly positive entrywise, symmetric and strictly diagonally dominant.
    A = np.array([[1 + (u ^ v) + 3*(i == j) + (200+m*7)*(u == v and i == j)
                   for v, j in states] for u, i in states], dtype=int)
    J = perm((m+1) % 8, 1)
    B = sum(char(a, m)*A[:, perm(a)] for a in FA)   # eight times the projection
    assert np.array_equal(B, B.T) and np.array_equal(B[J][:, J], B)
    assert np.array_equal(A @ B, (B @ B) // 8)
    A2 = sum(A[:, perm(a)]**2 for a in FA)
    assert (B**2 <= 8*A2).all()
    # Sum proposal*acceptance after orbit randomization, exactly.
    assert np.array_equal(sum(A[:, perm(a)]**2 * B[:, perm(a)]**2
                              for a in FA), A2 * B**2)
    totalA += int((A*A).sum())*64
    totalB += int((B*B).sum())
    z4 += int(((B @ B)**2).sum())
    shift_direct += int(np.trace((B @ B)[J]))
    for x, y in product(range(24), repeat=2):
        u, v = int(B[x, y]), int(B[x, J[y]])
        shift += u*u*ratio(u, v)
        negative += int(u*v < 0)
    # Original positive magnetic mixture with a fresh uniform electric twist.
    for a in FA:
        K = J[perm(a)]
        read = sum(int(A[x,y])**2*ratio(int(A[x,y]), int(A[x,K[y]]))
                   for x,y in product(range(24), repeat=2))
        assert read == int(np.trace((A @ A)[K]))
        for c in FA:
            signed_proposal[c] += 8*read*int(tables[c,conj[idx[0,m,a]]])
    # Group equal (u,v) before exact rational computation, retaining signs.
    u = B[:, :, None, None]*B[None, None, :, :]
    v = u.swapaxes(1, 3)
    pairs, multiplicities = np.unique(np.stack([u.ravel(), v.ravel()], axis=1),
                                     axis=0, return_counts=True)
    for (x, y), count in zip(pairs.tolist(), multiplicities.tolist()):
        swap += count*x*x*ratio(x, y)
assert shift == shift_direct and swap == z4 and negative > 0
assert shift_direct == signed_proposal[7]
assert max(map(abs, signed_proposal)) <= totalA
print("mixed signed reads", [str(x / totalA) for x in signed_proposal])
assert Fraction(1, 64) <= Fraction(totalB, totalA) <= 1
print("signed acceptance, shift, purity", str(Fraction(totalB, totalA)),
      str(shift / totalB), str(swap / (totalB**2)), "negative products", negative)

# Check the integer reductions for composite and dyadic moduli.
count = 0
for k in range(2, 19):
    b, N, s = 4, 4*k**4, 4*k**3
    assert b*N**3 == s**4
    for i in range(1, 4):
        for j in range(1, k**i):
            if gcd(j, k) == 1:
                assert gcd(k**(i-1) * (N*j//k**i), N) == s
                count += 1
d = Fraction(1, 4096)
# exp(d) <= 1/(1-d) for 0<=d<1.
assert 6*(1+8*d)**2/(1-d) < 8
assert log1p(exp(-2*pi)) > float(d)
print("projection gcd cases", count, "squeeze coefficient upper",
      float(6*(1+8*d)**2/(1-d)), "massless parity log lower", log1p(exp(-2*pi)))
delta, eta = 1e-5, 1e-18
bound = 2*(delta**2+56*(1+delta)**(2/3)*(delta**4+eta)**(1/3))
assert bound < 1/4096
print("charged lower witness bound", bound)
