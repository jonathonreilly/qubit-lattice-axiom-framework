"""Finite exact checks for CW40. No random samples. Python 3.12, standard library."""
from fractions import Fraction as F
from collections import Counter
from itertools import product

# Rotate the test color and the face separately using exact rational rotations.
def transpose(A):
    return list(zip(*A))

def dot(u, v):
    return sum(x*y for x, y in zip(u, v))

def mm(A, B):
    return [[dot(u, v) for v in transpose(B)] for u in A]

def mv(A, v):
    return [dot(u, v) for u in A]

def cross_matrix(v):
    a, b, c = v
    return [[0, -c, b], [c, 0, -a], [-b, a, 0]]

def rotation(i, j, c, s):
    Q = [[int(i == j) for j in range(3)] for i in range(3)]
    Q[i][i] = Q[j][j] = c
    Q[i][j], Q[j][i] = s, -s
    return Q

R = rotation(0, 2, F(3, 5), F(4, 5))
A = rotation(1, 2, F(5, 13), F(-12, 13))
V = rotation(0, 1, F(-7, 25), F(24, 25))
I = [[int(i == j) for j in range(3)] for i in range(3)]
D = cross_matrix([1, -3, 4])
z = [2, -1, 6]
def color_map(V, z, kind):
    if kind == 0:
        return [[a - b for a, b in zip(x, y)] for x, y in zip(V, I)]
    return mm(V, cross_matrix(z))

for kind in [0, 1]:
    L = color_map(V, z, kind)
    def full(A2):
        return sum(dot(mv(R, e), mv(D, mv(R, mv(A, f)))) *
                   dot(mv(L, e), mv(A2, f)) for e in I for f in I)
    def trace(R):
        mat = mm(D, color_map(mm(mm(R, V), transpose(R)), mv(R, z), kind))
        return sum(mat[i][i] for i in range(3))
    assert full(A) == trace(R)
    assert full(A) != trace(I) and full(I) != trace(R)
    print('contract', kind, full(A), 'drop_R', trace(I), 'mismatch', full(I))

# The sorted loop retraces on each axis. Compare oriented boundary of unit
# plaquettes, rebuilt below from lower corners, against the original link list.
def step(x, k, s):
    return tuple(v + (s if i == k else 0) for i, v in enumerate(x))

def path_boundary(path):
    x = (0,)*4
    boundary = Counter()
    for k, s in path:
        q = step(x, k, s)
        boundary[(min(x, q), k)] += s
        x = q
    assert x == (0,)*4
    return boundary

def tiling(runs):
    faces = Counter()
    visits = Counter()
    copies = list(runs)
    exchanges = 0
    while True:
        h = next((h for h in range(len(copies)-1)
                  if copies[h][0] > copies[h+1][0]), None)
        if h is None:
            break
        j, y = copies[h]
        i, x = copies[h+1]
        base = tuple(sum(l for a, l in copies[:h] if a == k) for k in range(4))
        for r, s in product(range(min(0, x), max(0, x)),
                            range(min(0, y), max(0, y))):
            key = (step(step(base, i, r), j, s), i, j)
            faces[key] -= 1 if x*y > 0 else -1
            visits[key] += 1
        exchanges += 1
        copies[h:h+2] = reversed(copies[h:h+2])
    assert max(visits.values(), default=0) <= exchanges
    tiled = Counter()
    for (base, i, j), w in faces.items():
        tiled[base, i] += w
        tiled[step(base, i, 1), j] += w
        tiled[step(base, j, 1), i] -= w
        tiled[base, j] -= w
    return tiled, max(visits.values(), default=0)

worst, killed = 0, 0
for signs in product([-1, 1], repeat=4):
    runs = [(i, signs[i]*(i+1)) for i in [3, 1, 2, 0]]
    runs += [(i, -signs[i]*(i+1)) for i in [2, 3, 0, 1]]
    runs *= 2
    raw = path_boundary([(k, 1 if l > 0 else -1) for k, l in runs
                        for _ in range(abs(l))])
    tiled, visits = tiling(runs)
    assert raw == tiled
    worst = max(worst, visits)
    if visits > 1:
        killed += 1
assert killed
print('signed_sweeps', 'max_visits', worst, 'reject_unit_multiplicity', killed)

def third(a, g, d):
    return [3-2*a + x for x in
            (g-2+3*d/2, d-1, g-a, 3*d/2-a, 2*d-2)]

def exponents(a, g):
    t, d, s = F(7, 8), F(1, 3), F(2, 3)
    e = 3-2*a
    h = max(t, g)
    M = 1 + h
    G = max(t/2, 2*t+g-2)
    # Residual, path replacement, moving coefficients and real errors.
    parts = third(a, g, d) + [
        e-d, e-a/3, e+t-a, e+a-2*t, 2+g-2*a, (1-a)/2, g-a,
        e-s/2, e+g-1, e+g-a, e+3*s/2-a, e-2+2*s, e+s-a, e-1]
    # Exact square, retaining reversed derivative pairing.
    sq = [x-2*a for x in [2, 1+2*M-2*a, 2+h-a, 2*M-a,
                            1+2*g, 2*M+2*G-2*a]]
    return max(parts), max(sq), 2*M+F(1, 2)-3*a

eps = F(1, 1000)
for a, g in [(F(4, 3), F(2, 3)), (F(16, 11), F(10, 11))]:
    assert max(exponents(a, g)[:2]) == 0
    above = exponents(a+eps, g)
    below = exponents(a-eps, g)
    assert max(above[:2]) < 0 and max(below[:2]) > 0
    print('powers', a, 'margin', -max(above[:2]), 'below', max(below[:2]),
          'full_HS', above[2])
assert exponents(F(4, 3)+eps, F(2, 3))[2] > 0
assert max(exponents(F(4, 3)+eps, F(10, 11))[:2]) > 0
check3 = lambda a: max(third(a, F(3, 4), F(1, 2)))
assert check3(F(5, 4)+eps) < 0 < check3(F(5, 4)-eps)
print('third_margin', -check3(F(5, 4)+eps), 'below', check3(F(5, 4)-eps))
