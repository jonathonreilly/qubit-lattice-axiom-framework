"""Exact Z^4 enumeration of closed words of length 4 and 6 through the 12 arcs at anchor link 0,
with exact physical marks; compare with shortWords / flatMarks claims."""
import pickle
from collections import Counter
import lean_data as L
from geom import colour, sides, add, res, tvec
sel, oth, arcs, rules = pickle.load(open("geom.pkl","rb"))
anchor = oth[0]
def lift_arcs_at(v):  # out-arcs of a lattice selected link v
    r = res(v); t = tvec(v); i = sel.index(r)
    out = []
    for k in range(6):
        vv, f = arcs[6*i+k]
        out.append((tuple(x+4*s for x,s in zip(vv,t)), tuple(x+4*s for x,s in zip(f,t))))
    return out
def step(v, f):
    return [s for s in sides(f) if s != v and colour(s) < 2][0]
def mark(f): return frozenset(s for s in sides(f) if colour(s) >= 2)
# 12 lattice arcs through the anchor
faces = [anchor[:j]+(anchor[j]+s,)+anchor[j+1:] for j in range(4) if anchor[j]%2==0 for s in (1,-1)]
start = []
for f in faces:
    for v in sides(f):
        if colour(v) < 2: start.append((v, f))
print("arcs through anchor:", len(start))
words = {4: [], 6: []}
def rec(path, n):
    v, f = path[-1]
    u = step(v, f)
    for (u2, f2) in lift_arcs_at(u):
        if f2 == f: continue
        if len(path) == n:
            if (u2, f2) == path[0]:
                m = frozenset()
                for (_, ff) in path: m = m ^ mark(ff)
                words[n].append(m)
            continue
        rec(path + [(u2, f2)], n)
for a in start:
    rec([a], 4); rec([a], 6)
print("counts:", len(words[4]), len(words[6]))
c4, c6 = Counter(words[4]), Counter(words[6])
print("four-word marks multiplicities:", sorted(c4.values()), " any empty:", frozenset() in c4)
print("four/six physical-mark overlap:", len(set(c4) & set(c6)))
print("max six-word multiplicity of a nonzero mark:", max(v for k,v in c6.items() if k), " zero-mark six-words:", c6.get(frozenset(),0))
