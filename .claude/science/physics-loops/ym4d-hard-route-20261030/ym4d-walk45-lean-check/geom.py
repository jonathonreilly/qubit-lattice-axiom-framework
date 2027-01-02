"""Own geometry from the physical description; compare with Board.lean / Basis.lean."""
from itertools import product
import lean_data as L
W = (1, 7, 19, 43)
J = (0, 2, 3, 1)
def colour(p):
    odd = [i for i in range(4) if p[i] % 2]; assert len(odd) == 1; i = odd[0]
    c = i
    for j in range(4):
        if (p[j] // 2) % 2: c ^= J[i ^ j]
    return c
def add(p, i, s): q = list(p); q[i] += s; return tuple(q)
def res(p): return tuple(x % 4 for x in p)
def tvec(p): return tuple(x // 4 for x in p)
def cellof(p): return sum(w*t for w, t in zip(W, tvec(p)))
def sides(f): return [add(f, j, s) for j in range(4) if f[j] % 2 for s in (1, -1)]
# all plaquettes mod 4 have four distinct colours?
bad = 0; nface = 0
for f in product(range(4), repeat=4):
    if sum(x % 2 for x in f) != 2: continue
    nface += 1
    if sorted(colour(s) for s in sides(f)) != [0, 1, 2, 3]: bad += 1
print("face residues", nface, "faces without 4 distinct colours:", bad)
links = []
for j in range(64):
    links.append(tuple(2*(((j >> 2) >> i) & 1) + (1 if j % 4 == i else 0) for i in range(4)))
sel = [p for p in links if colour(p) < 2]; oth = [p for p in links if colour(p) >= 2]
enc = lambda p: sum((8 + x) << (4*i) for i, x in enumerate(p))
print("selected matches Basis:", [enc(p) for p in sel] == L.selected, " otherLinks matches:", [enc(p) for p in oth] == L.otherLinks)
axis = lambda p: [i for i in range(4) if p[i] % 2][0]
arcs = []
for a in range(192):
    v = sel[a // 6]; k = (a % 6)//2; d = k if k < axis(v) else k+1
    arcs.append((v, add(v, d, 1 if a % 2 == 0 else -1)))
arcidx = {(v, f): a for a, (v, f) in enumerate(arcs)}
selidx = {p: i for i, p in enumerate(sel)}; othidx = {p: i for i, p in enumerate(oth)}
rules = []
for a, (v, f) in enumerate(arcs):
    ss = sides(f); assert v in ss
    u = [s for s in ss if s != v and colour(s) < 2]; assert len(u) == 1; u = u[0]
    l1 = [s for s in ss if colour(s) == 2][0]; l2 = [s for s in ss if colour(s) == 3][0]
    tu = tvec(u); fr = tuple(x - 4*t for x, t in zip(f, tu))
    rev = arcidx[(res(u), fr)]
    rules.append((rev, cellof(u), othidx[res(l1)], cellof(l1), othidx[res(l2)], cellof(l2)))
print("all 192 rules equal Board.lean:", rules == L.board)
print("rev involution:", all(rules[rules[a][0]][0] == a for a in range(192)))
# out-arcs per node: 6 distinct faces
print("6 faces per selected link:", all(len({arcs[6*v+i][1] for i in range(6)}) == 6 for v in range(32)))
import pickle; pickle.dump((sel, oth, arcs, rules), open("geom.pkl", "wb"))
