"""Brute-force check of the corner-growth local weights at z = 6/25 (no Fourier, no lane code)."""
from fractions import Fraction as F
from itertools import combinations
z = F(6, 25)
E = [(i, j) for i in range(8) for j in range(i+1, 8) if i // 2 != j // 2]
assert len(E) == 24
def bnd(sub):
    deg = [0]*8
    for i, j in sub: deg[i] ^= 1; deg[j] ^= 1
    return frozenset(k for k in range(8) if deg[k])
# two odd rays 0,2: simple paths 0 -> 2 avoiding one forbidden edge at each end
adj = {k: [j for j in range(8) if j // 2 != k // 2] for k in range(8)}
def paths(forb):
    tot = F(0)
    def rec(vtx, used, L):
        nonlocal tot
        for w in adj[vtx]:
            e = (min(vtx, w), max(vtx, w))
            if w in used or e in forb: continue
            if w == 2: tot += z**(L+1); continue
            rec(w, used | {w}, L+1)
    rec(0, {0}, 0); return tot
worst = max((paths({(min(0,b),max(0,b)), (min(2,c),max(2,c))}), b, c) for b in adj[0] for c in adj[2])
print("two odd rays: max path weight", worst[0], float(worst[0]), "at forbidden (0,%d),(2,%d)" % worst[1:], " <=1:", worst[0] <= 1)
odd = frozenset({0, 2, 4, 6})
def four(forbidden):
    avail = [e for e in E if e != forbidden]
    cnt = {}
    for s in range(0, 8):
        cnt[s] = [sub for sub in combinations(avail, s) if bnd(sub) == odd]
    return cnt
c02 = four((0, 2)); c03 = four((0, 3))
print("odd-odd forbidden counts s=2..7:", [len(c02[s]) for s in range(2, 8)])
print("odd-even forbidden counts s=2..7:", [len(c03[s]) for s in range(2, 8)])
p02 = sum(len(c02[s])*z**s for s in range(8)); p03 = sum(len(c03[s])*z**s for s in range(8))
print("price odd-odd:", float(p02), "<=1:", p02 <= 1, "  price odd-even:", float(p03), " minus 2z^3+z^4:", float(p03 - 2*z**3 - z**4), "<=1:", p03 - 2*z**3 - z**4 <= 1)
# deletions: for every choice of other known odd-even edges at 2,4,6
ok = True; mins = []
for u in (1, 5, 7):
    for v in (1, 3, 7):
        for t in (1, 3, 5):
            known = {(min(2,u),max(2,u)), (min(4,v),max(4,v)), (min(6,t),max(6,t))}
            n3 = sum(1 for sub in c03[3] if known & set(sub)); n4 = sum(1 for sub in c03[4] if known & set(sub))
            mins.append((n3, n4))
            if n3 < 2 or n4 < 1: ok = False
print("deletion witnesses exist for all 27 cases:", ok, " min (#3-subsets, #4-subsets) hitting known:", min(mins))
# how much is actually deletable in the worst case
worst_del = min(sum(1 for sub in c03[s] if known2 & set(sub))*z**s for s in (3,) for known2 in [set()] )
