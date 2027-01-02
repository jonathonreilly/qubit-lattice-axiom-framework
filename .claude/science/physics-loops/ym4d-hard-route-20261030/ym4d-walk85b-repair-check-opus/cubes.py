"""Brute-force tests of the distinct-cube saving on random binary cycles in Z^4 (no holes; fixed colour 2)."""
import sys, random, itertools
from fractions import Fraction as Fr
sys.path.insert(0, '.')
from geom import colour, add, plaquette_sides
from collections import defaultdict
random.seed(7)
FIX = 2; SELP = (2, 0)   # selected pair contains the fixed colour
def faces_of_cube(c, axes):
    a, b, d = axes
    fs = []
    for (u, w, n) in ((a, b, d), (a, d, b), (b, d, a)):
        for s in (0, 1):
            corner = add(c, n, s)
            fs.append((corner, min(u, w), max(u, w)))
    return fs
def cube_edges(c, axes):
    es = set()
    for f in faces_of_cube(c, axes):
        es.update(plaquette_sides(*f))
    return es
def cubes_containing_link(l):
    v, i = l
    out = []
    others = [k for k in range(4) if k != i]
    for j, k in itertools.combinations(others, 2):
        for sj in (0, -1):
            for sk in (0, -1):
                c = add(add(v, j, sj), k, sk)
                out.append((c, tuple(sorted((i, j, k)))))
    return out
def test(S, ws, wu, h, rho_f):
    S = set(S)
    E = defaultdict(int)
    for f in S:
        for l in plaquette_sides(*f):
            E[l] += 1
    Ep = {l for l in E if colour(l[0], l[1]) != FIX}
    assert all(E[l] >= 2 for l in Ep)
    w = lambda l: ws if colour(l[0], l[1]) in SELP else wu
    cubes = set()
    for l in Ep:
        cubes.update(cubes_containing_link(l))
    actual = 0; L = 0; meets = 0
    for (c, ax) in cubes:
        fs = set(faces_of_cube(c, ax))
        n = len(fs & S)
        ed = cube_edges(c, ax) & Ep
        dC = len(ed)
        L += max(dC - 1, 0)
        if n >= 1:
            actual += sum(w(l) for l in ed) - wu
    F = len(S)
    rhs = sum(7*w(l) + wu/2 for l in Ep) - 4*F*wu
    return actual, rhs, L, F
ws, wu = Fr(415, 10**6), Fr(496, 10**6)
worst = None
for trial in range(300):
    S = set()
    ncub = random.randint(1, 6)
    for _ in range(ncub):
        c = tuple(random.randint(0, 3) for _ in range(4))
        ax = tuple(sorted(random.sample(range(4), 3)))
        S ^= set(faces_of_cube(c, ax))
    if not S: continue
    actual, rhs, L, F = test(S, ws, wu, 0, 0)
    assert actual >= rhs, (trial, float(actual), float(rhs))
    assert 3*L >= 16*F, (trial, L, F)
    r = float(actual - rhs)/F
    worst = r if worst is None else min(worst, r)
print('cube saving bound and L>=16F/3 hold on 300 random binary cycles; min (actual-bound)/F =', worst)
