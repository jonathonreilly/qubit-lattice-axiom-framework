"""NG140 algebraic controls. Run with assertions enabled."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial

assert __debug__


def side_faces(k, v):
    axes = (0, 1, k)
    base = tuple(v if j == k else 0 for j in range(4))
    for i in axes:
        for t in (0, 1):
            yield tuple(base[j] + t*(i == j) for j in range(4)), tuple(a for a in axes if a != i)


p = ((0,)*4, (0, 1))
cubes = [set(side_faces(k, v)) for k in (2, 3) for v in (0, -1)]
assert all(len(c) == 6 and p in c for c in cubes)
assert all(c & d == {p} for c, d in combinations(cubes, 2))
assert len(set.union(*cubes) - {p}) == 20
assert len(set.union(*cubes[:-1]) - {p}) != 20

# On n=4 every squared forward symbol is integral. The zero mode is absent.
pairs = list(combinations(range(4), 2))
totals = [F(0) for _ in pairs]
for k in product(range(4), repeat=4):
    b = [(0, 2, 4, 2)[v] for v in k]
    if not sum(b):
        continue
    # The component of e_i wedge e_j along the range of exterior
    # multiplication by a unit vector is its contraction by that vector.
    d = [F(b[i]+b[j], sum(b)) for i, j in pairs]
    assert sum(d) == 3
    totals = [t+x for t, x in zip(totals, d)]
assert all(t / 256 == F(255, 512) for t in totals)
assert totals[0] / 256 != F(1, 2)


def atan(x, k):
    return sum((-1)**i * x**(2*i+1)/(2*i+1) for i in range(k))


def cos(x, k):
    return sum((-1)**i * x**(2*i)/factorial(2*i) for i in range(k))


# Machin and alternating remainders.
lo = 16*atan(F(1,5), 12)-4*atan(F(1,239), 13)
hi = 16*atan(F(1,5), 13)-4*atan(F(1,239), 12)
L0 = 1 + 20*(1-cos(lo/10, 9))
L1 = 1 + 20*(1-cos(hi/10, 8))
# U = L + pi^2 / 40
U0, U1 = L0+lo**2/40, L1+hi**2/40
assert F('1.9788') < L0 < L1 < F('1.9789')
assert F('2.2256') < U0 < U1 < F('2.2257')
assert 4/U1 > F('1.797') > 4/(1+lo**2/8)
assert 1+20*(1-cos(lo/8, 9)) > U1
print('NG140: four cubes, 20 distinct faces, torus zero mode, costs, and omission controls passed')
