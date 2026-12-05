"""Exact Z^4 recomputation of the pending-return maxima (units 5^-9) and the birth lower bound."""
import sys, itertools
from fractions import Fraction as Fr
from functools import lru_cache
from collections import defaultdict
sys.path.insert(0, '.')
from geom import *

@lru_cache(maxsize=None)
def arcs_c(l):
    return tuple(arcs(l))

def future_counts(e0, pin, smax):
    """H[s][y]: nonbacktracking s-step continuations from (e0, arrived via pin)."""
    H = [defaultdict(int) for _ in range(smax+1)]
    states = {(e0, pin): 1}
    H[0][e0] = 1
    for s in range(1, smax+1):
        nxt = defaultdict(int)
        for (l, q), c in states.items():
            for p, t in arcs_c(l):
                if p == q: continue
                nxt[(t, p)] += c
        states = nxt
        for (l, q), c in states.items():
            H[s][l] += c
    return H

def analyse(e0, pin):
    H = future_counts(e0, pin, 10)
    rets = [H[t].get(e0, 0) for t in range(11)]
    def G(a, y):
        return sum(5**(9-(L-a))*H[L-a].get(y, 0) for L in (4, 6, 8, 10) if L > a)
    @lru_cache(maxsize=None)
    def W(a, l, q):
        if a == 10: return 0
        best = 0
        if a < 9:
            for p, t in arcs_c(l):
                if p == q: continue
                best = max(best, W(a+1, t, p))
        return G(a, l) + best
    x1 = other_selected(pin, e0)
    val = W(1, x1, pin)
    return rets, val

def kind(l, p):
    t = other_selected(p, l)
    ends = lambda m: {m[0], add(m[0], m[1])}
    return 'sq' if ends(l) & ends(t) else 'par'

res = {}
bases = []
for v in [(0,0,0,0), (1,0,0,0), (0,1,1,0), (1,1,1,0), (3,2,5,1)]:
    for i in range(4):
        if selected((v, i)): bases.append((v, i))
for e0 in bases:
    for pin in plaquettes_at(e0):
        rets, val = analyse(e0, pin)
        k = kind(e0, pin)
        res.setdefault(k, set()).add((tuple(rets[4:11:2]), val))
for k, s in res.items():
    print(k, sorted(s))

def born(r4, r6, r8, r10):
    EN = Fr(r4, 5**4) + Fr(r6, 5**6) + Fr(r8, 5**8) + Fr(r10, 5**10)
    up4 = Fr(4, 5**4); up6 = up4 + Fr(154, 5**6)
    return EN - Fr(r4, 5**4)*up6 - Fr(r6, 5**6)*up4
for k, s in res.items():
    for (r, val) in s:
        b = born(*r)
        print(k, 'returns', r, 'born', float(b), b > Fr(22417, 10**6), 'Qbound', val, Fr(val, 5**9) <= Fr(1023, 1000))
