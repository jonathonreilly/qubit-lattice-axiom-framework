"""Finite controls for the neutral phase argument. Standard library."""
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(233)
for _ in range(128):
    # Transverse spectral sum with complex mark and unitary exterior flip.
    n = 6
    r = [Q(rng.randrange(1, 9), 8) for _ in range(n)]
    v = [rng.choice((-1, 1)) for _ in range(n)]
    a = [[rng.randrange(-9, 10)**2 + rng.randrange(-9, 10)**2
          for j in range(n)] for i in range(n)]
    row = [sum(r[i]**5*r[j]**3*a[i][j] for j in range(n))
           for i in range(n)]
    assert abs(sum(v[i]*row[i] for i in range(n))) <= sum(row)
print('128 signed transverse trace bounds passed')


def weights(m):
    return [sum((-1)**((a & e).bit_count())*m[e] for e in range(8))
            for a in range(8)]


def transverse(w):
    return all(abs(w[a]) <= w[a ^ bit]
               for bit in (1, 2, 4) for a in range(8) if a & bit)


accepted = 0
for m in product(range(3), repeat=8):
    w = weights(m)
    assert sum(w) == 8*m[0]
    if transverse(w):
        accepted += 1
        assert min(w[:7]) >= 0
        assert 8*m[0] >= sum(m)
        assert m[0] == max(m)
uniform = (1,)*8
assert transverse(weights(uniform)) and 8*uniform[0] == sum(uniform)
odd = tuple(e.bit_count() % 2 for e in range(8))
w = weights(odd)
assert min(w[:7]) >= 0 and odd[0] == 0 and not transverse(w)
print('Character tables tested', 3**8, 'admissible', accepted,
      'odd-only obstruction', w)

# A swap of equally weighted phases violates the untwisted reflection sign.
p = (1, -1, 0)
perm = (1, 0, 2)
off = sum(p[i]*p[perm[i]] for i in range(3))
assert off == -2
diagonal = 31
for copies in (1, 2, 17, 33):
    raw = sum(diagonal if i == j else off for i in range(copies)
              for j in range(copies))
    assert Q(raw, copies**2) == off + Q(diagonal-off, copies)
assert raw < 0
print('Averaging disjoint time slots detects a hidden phase swap')

for k in range(1, 13):
    m = (1, 2*Q(1,3)**k) + (0,)*6
    assert transverse(weights(m)) and m[0] > m[1]
print("Individual charge domination and higher energy failure control passed")
