"""Own check of the 14-step pending bounds (rows 2186): exact Z^4 DP (no fold) for
return counts, exact first-return probabilities, the note's birth lower bound, and the
reverse-path maximum Q_14. Also the lane-style 257-fold birth bound with own geometry."""
import sys, json, itertools
from fractions import Fraction as Fr
from functools import lru_cache
from collections import defaultdict
sys.path.insert(0, '.')
sys.setrecursionlimit(100000)
from geom import arcs, plaquettes_at, other_selected, selected, add

@lru_cache(maxsize=None)
def arcs_c(l):
    return tuple(arcs(l))

def future_counts(e0, pin, smax):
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

def first_return(e0, pin, smax):
    """first-return counts: walks avoiding e0 until step n."""
    fr = [0]*(smax+1)
    states = {(e0, pin): 1}
    for s in range(1, smax+1):
        nxt = defaultdict(int)
        for (l, q), c in states.items():
            for p, t in arcs_c(l):
                if p == q: continue
                if t == e0: fr[s] += c
                else: nxt[(t, p)] += c
        states = nxt
    return fr

LENGTHS = (4, 6, 8, 10, 12, 14)
def Qmax(e0, pin, H, hmax=14):
    lens = [n for n in LENGTHS if n <= hmax]
    top = hmax - 1
    def G(a, y):
        return sum(Fr(H[n-a].get(y, 0), 5**(n-a)) for n in lens if n > a)
    memo = {}
    def W(a, l, q):
        key = (a, l, q)
        if key in memo: return memo[key]
        best = Fr(0)
        if a < top:
            for p, t in arcs_c(l):
                if p == q: continue
                v = W(a+1, t, p)
                if v > best: best = v
        r = G(a, l) + best
        memo[key] = r
        return r
    x1 = other_selected(pin, e0)
    return W(1, x1, pin)

def kind(l, p):
    t = other_selected(p, l)
    ends = lambda m: {m[0], add(m[0], m[1])}
    return 'sq' if ends(l) & ends(t) else 'par'

prob = [Fr(k, 10**6) for k in (4800, 14655, 19225, 22417, 24653, 26315)]
e0 = ((0, 0, 0, 0), [i for i in range(4) if selected(((0, 0, 0, 0), i))][0])
res = {}
for pin in plaquettes_at(e0):
    k = kind(e0, pin)
    if k in res: continue
    H = future_counts(e0, pin, 14)
    rets = [H[n].get(e0, 0) for n in range(15)]
    fr = first_return(e0, pin, 14)
    res[k] = dict(pin=pin, H=H, rets=rets, fr=fr)
# later returns after a first return: max over the two classes, exact counts
def later(s):
    return max(sum(Fr(res[k]['rets'][n], 5**n) for n in LENGTHS if n <= s) for k in res)
out = {}
for k, d in res.items():
    r = d['rets']; fr = d['fr']
    print(k, 'returns n=4..14', [r[n] for n in LENGTHS], 'first returns', [fr[n] for n in LENGTHS])
    for i, h in enumerate(LENGTHS):
        exact = sum(Fr(fr[n], 5**n) for n in range(1, h+1))
        born = sum(Fr(r[n], 5**n) - Fr(r[n], 5**n)*later(h-n) for n in LENGTHS if n <= h)
        print('  h', h, 'exact Pr(first<=h)', float(exact), 'born(exact counts)', float(born), 'prob', float(prob[i]), 'ok', prob[i] <= born <= exact)
for k in res:
    for hmax in (10, 14):
        Q = Qmax(e0, res[k]['pin'], res[k]['H'], hmax)
        print(k, 'hmax', hmax, 'Q =', float(Q), 'units 5^-(hmax-1):', Q*5**(hmax-1))
