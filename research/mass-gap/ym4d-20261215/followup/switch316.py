"""Exact finite diagnostics for switch316.md. Run python3 switch316.py."""
from fractions import Fraction as Q
from itertools import product


def packing(s, b, joined):
    # The two sewings need not have the same link incidences at a seam.
    n = (s, s, s, b * (1 + joined))
    selected = set()
    faces = set()
    touched = set()
    for i in range(2 - joined):
        for x in product(*map(range, n)):
            def step(j):
                return tuple((a + (h == j)) % n[h] for h, a in enumerate(x))
            if x[0] % 2 == x[1] % 2 == 0:
                new = {(i, x, 0), (i, x, 1), (i, step(1), 0), (i, step(0), 1)}
                assert not new & faces
                faces.update(new)
            if all(x[j] % 2 == 0 for j in (1, 2, 3)):
                selected.add((i, x, 0))
                for j in (1, 2, 3):
                    y = tuple((a - (h == j)) % n[h] for h, a in enumerate(x))
                    new = {(i, x, j), (i, y, j)}
                    assert not touched & new
                    touched.update(new)
    V = 2 * b * s**3
    assert len(faces) == V and len(selected) == V // 8
    assert len(touched) == 6 * len(selected)


for joined in (0, 1):
    packing(8, 4, joined)
# Arcsine factorization and signs on both sides of the threshold.
for a, c, cos in product((Q(1), Q(3, 4), Q(-1, 5)), repeat=3):
    t = (1 - cos) / 2
    assert 4 * ((1-t)*a*a + t*c*c) == (a+c)**2 + (a-c)**2 + 2*cos*(a*a-c*c)
for d in (0, 4):
    m = b = 100
    v = Q(m-1, m+1)
    u = Q(2*m-1, 2*m+1)
    q = v/u
    y = (v**4 * (1+d*(1-v)))**b
    p = (1+y*y)/(1+y)**2
    # Equivalently ((1-q^(4b))/(1+q^(4b)))^2 is the no-cost lower.
    lower = ((1-q**(4*b))/(1+q**(4*b)))**2
    assert lower > Q(79, 100)
    assert (p >= lower) == (d == 0)
    if d == 4:
        assert p < Q(79, 100)
# A global switch has posterior tp/(1-t+tp), not t.
t, p = Q(3, 5), Q(2, 3)
assert t*p/(1-t+t*p) == Q(1, 2) != t
print("Both sewings, arcsine factorization, two spectral controls and switch passed.")
