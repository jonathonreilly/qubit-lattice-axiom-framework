"""Own geometry helpers (from my row-2175 geom.py; colour formula from the physical description)."""
import pickle, os
HERE = os.path.dirname(os.path.abspath(__file__))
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
def sides(f): return [add(f, j, s) for j in range(4) if f[j] % 2 for s in (1, -1)]
sel, oth, arcs, rules = pickle.load(open(os.path.join(HERE, "geom.pkl"), "rb"))
# per arc a=(v,f) in base box: destination node type, arrival slot, cell translation of u,
# and the two complementary links (type index, cell translation vector)
step = []
for a, (v, f) in enumerate(arcs):
    ss = sides(f)
    u = [s for s in ss if s != v and colour(s) < 2][0]
    comp = [s for s in ss if colour(s) >= 2]
    rev = rules[a][0]
    step.append(dict(dest=rev // 6, slot=rev % 6, t=tvec(u),
                     comp=[(oth.index(res(s)), tvec(s)) for s in comp], rev=rev))
W = (1, 7, 19, 43)
def L(t): return sum(w * x for w, x in zip(W, t))
