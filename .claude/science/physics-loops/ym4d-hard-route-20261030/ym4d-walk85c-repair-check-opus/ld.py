"""Sanity test of L_d >= sum_u F_d(v,u)^2 and L_d >= max_u F_2d(v,u) on Z^4 (own geometry)."""
import sys, json
from collections import defaultdict
from functools import lru_cache
sys.path.insert(0, '.')
from geom import arcs, selected
@lru_cache(None)
def arcs_c(l): return tuple(arcs(l))
O = json.load(open('heat_tables.json'))['O']
def L(d): return 6*5**(d-1) + O[d] + 4*sum(5**(k-1)*O[d-k] for k in range(1, d))
v = ((0, 0, 0, 0), [i for i in range(4) if selected(((0, 0, 0, 0), i))][0])
states = {(v, None): 1}
F = [None]
for n in range(1, 17):
    nxt = defaultdict(int)
    for (l, q), c in states.items():
        for p, t in arcs_c(l):
            if p == q: continue
            nxt[(t, p)] += c
    states = nxt
    Fn = defaultdict(int)
    for (l, q), c in states.items(): Fn[l] += c
    F.append(Fn)
for d in range(1, 9):
    sq = sum(c*c for c in F[d].values())
    mx = max(F[2*d].values())
    print(d, 'L_d', L(d), 'sum F_d^2', sq, 'max F_2d', mx, sq <= L(d), mx <= L(d), 'F_2d(v,v)', F[2*d][v], 'O', O[d])
