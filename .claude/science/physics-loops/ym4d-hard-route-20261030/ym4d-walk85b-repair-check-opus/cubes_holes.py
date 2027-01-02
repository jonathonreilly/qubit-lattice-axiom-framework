import sys, random
from fractions import Fraction as Fr
sys.path.insert(0, '.')
import cubes
from cubes import *
random.seed(11)
ws, wu = Fr(415, 10**6), Fr(496, 10**6)
bad = 0; tested = 0
for trial in range(400):
    S = set()
    for _ in range(random.randint(1, 5)):
        c = tuple(random.randint(0, 3) for _ in range(4))
        ax = tuple(sorted(random.sample(range(4), 3)))
        S ^= set(faces_of_cube(c, ax))
    if not S: continue
    links = set()
    for f in S: links.update(plaquette_sides(*f))
    fixed = [l for l in links if colour(l[0], l[1]) == FIX]
    holes = set(l for l in fixed if random.random() < 0.15)
    # enforce row 2159: no cube contains two holes of different axes; parallel holes in one cube also excluded
    ok = True
    for l in holes:
        for (c, ax) in cubes_containing_link(l):
            if len(cube_edges(c, ax) & holes) > 1: ok = False
    if not ok: continue
    E = defaultdict(int)
    for f in S:
        for l in plaquette_sides(*f): E[l] += 1
    Ep = {l for l in E if colour(l[0], l[1]) != FIX or l in holes}
    w = lambda l: ws if colour(l[0], l[1]) in SELP else wu
    cset = set()
    for l in Ep: cset.update(cubes_containing_link(l))
    actual = 0; L = 0
    for (c, ax) in cset:
        n = len(set(faces_of_cube(c, ax)) & S)
        ed = cube_edges(c, ax) & Ep
        L += max(len(ed) - 1, 0)
        if n: actual += sum(w(l) for l in ed) - wu
    F = len(S)
    rhs = sum(7*w(l) + wu/2 for l in Ep) - 4*F*wu
    tested += 1
    if actual < rhs or 3*L < 16*F: bad += 1
print('tested', tested, 'violations', bad)
