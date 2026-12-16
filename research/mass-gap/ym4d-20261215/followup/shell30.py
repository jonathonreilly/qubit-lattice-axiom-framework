"""Finite diagnostics only, from the followup directory with python3 -E shell30.py."""
from collections import Counter
from itertools import product
from fractions import Fraction as F

axes = range(4)


def shift(x, i, h=1):
    z = list(x)
    z[i] += h
    return tuple(z)


def path(x):
    for i in axes:
        for m in range(x[i]):
            yield (x[:i] + (m,) + (0,) * (3-i), i)


def check_cycle(x, mu):
    c = Counter(path(x))
    c[x, mu] += 1
    c.subtract(path(shift(x, mu)))
    faces = []
    for j in range(mu+1, 4):
        for m in range(x[j]):
            y = x[:j] + (m,) + (0,) * (3-j)
            faces.append((y, mu, j))
            assert y[mu] == x[mu]
            c[y, j] -= 1
            c[shift(y, j), mu] -= 1
            c[y, mu] += 1
            c[shift(y, mu), j] += 1
    assert not any(c.values())
    assert len(faces) == len(set(faces))
    if faces:
        assert (x, mu) not in set(path(shift(x, mu)))
    return len(faces)


def geometry(b):
    lo = (-5,)*3 + (-b,)
    hi = (b+4,)*3 + (b,)
    surface = set()
    interior = set()
    for x in product(*(range(i, j+1) for i, j in zip(lo, hi))):
        for mu in axes:
            if x[mu] == hi[mu]:
                continue
            wall = any(x[j] in (lo[j], hi[j]) for j in axes if j != mu)
            (surface if wall else interior).add((x, mu))
    inside = surface | interior
    for x, mu in interior:
        for j in axes:
            if j == mu:
                continue
            for y in (x, shift(x, j, -1)):
                assert {(y, mu), (y, j), (shift(y, j), mu),
                        (shift(y, mu), j)} <= inside
    probes = {(v+(0,), i) for v in product(range(b), repeat=3) for i in range(3)}
    assert probes <= interior
    def vertices(edges):
        return {v for x, i in edges for v in (x, shift(x, i))}
    assert vertices(surface).isdisjoint(vertices(probes))
    loads = Counter()
    longest = 0
    for x, i in surface | probes:
        loads[i, x[i]] += 1
        base = tuple(z-a+1 for z, a in zip(x, lo))
        longest = max(longest, check_cycle(base, i))
    assert max(loads.values()) <= 6*max(b+10, 2*b+1)**2 + b*b
    print("b, links U/S, max load, longest row", b, len(probes), len(surface),
          max(loads.values()), longest)


for b in (2, 4):
    geometry(b)

# Exact rational two-dimensional Gaussian check with a nonsymmetric defect.
def mm(x, y):
    return [[sum(a*b for a, b in zip(r, c)) for c in zip(*y)] for r in x]


def plus(x, y, a=1, b=1):
    return [[a*s+b*t for s, t in zip(u, v)] for u, v in zip(x, y)]


def inv(x):
    (a, b), (c, d) = x
    det = a*d-b*c
    return [[F(d, det), F(-b, det)], [F(-c, det), F(a, det)]]


S = [[4, 1], [1, 2]]
C = [[3, -1], [-1, 6]]
L = [[0, 1], [-2, 0]]
B = plus(plus(C, S, 1, -1), mm(L, C), 1, -1)
assert mm(S, C) != mm(C, S) and B[0][1] != B[1][0]
for a in (F(3, 5), F(5, 13), F(12, 13)):
    q2 = 1-a*a
    Ct = plus(C, S, a*a, q2)
    direct = mm(plus(S, C, a*a, -a*a), inv(Ct))
    # Gaussian drift L Z, defect B=C-S-LC. Evaluate both velocities.
    via = mm(plus(mm(L, C), B, -a*a, -a*a), inv(Ct))
    wrong = mm(plus(mm(L, C), list(zip(*B)), -a*a, -a*a), inv(Ct))
    assert direct == via != wrong
for k in range(1, 50):
    alpha = F(1, 4) - F(k, 400)
    assert 5*alpha-1 < alpha and 9*alpha-2 < alpha
assert 5*F(1,4)-1 == 9*F(1,4)-2 == F(1,4)
print("Gaussian OU checks 3, transpose controls rejected 3, slack checks 49")
