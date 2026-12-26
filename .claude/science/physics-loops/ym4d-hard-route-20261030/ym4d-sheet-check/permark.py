"""Item 5 (independent of row 2166's scripts): per-mark rooted counts on Z^4.

For an unselected link e (pair {0,1}), enumerate all cyclically nonbacktracking closed words
of length m rooted at the 12 arcs (both orientations) of the six plaquettes containing e,
by meet in the middle; group by full F_2 mark (sum of complementary sides).  Report
max over marks h containing e of the rooted count R_m(h).  Walk mass with mark h is at most
2 R_m(h) (each such walk gives >= 2/j rooted words there, weight 4/j).
Usage: python3 permark.py m [nclasses]
"""
import sys, itertools
from collections import defaultdict, Counter
J = (0, 2, 3, 1)
PAIR = (0, 1)

def colour(z, i):
    c = i
    for j in range(4):
        if z[j] % 2:
            c ^= J[i ^ j]
    return c

def add(z, i, s=1):
    w = list(z); w[i] += s; return tuple(w)

def sides(p):
    z, i, k = p
    return [(z, i), (add(z, i), k), (add(z, k), i), (z, k)]

_sel = {}
def selinfo(p):
    if p not in _sel:
        ss = sides(p)
        sel = [s for s in ss if colour(*s) in PAIR]
        com = frozenset(s for s in ss if colour(*s) not in PAIR)
        assert len(sel) == 2 and len(com) == 2
        _sel[p] = (sel, com)
    return _sel[p]

def plaqs_of(l):
    z, i = l
    out = []
    for k in range(4):
        if k == i: continue
        a, b = min(i, k), max(i, k)
        out.append((z, a, b))
        out.append((add(z, k, -1), a, b))
    return out

def other(p, u):
    sel, _ = selinfo(p)
    return sel[1] if sel[0] == u else sel[0]

_succ = {}
def succ(a):
    if a not in _succ:
        p, u, v = a
        _succ[a] = [(q, v, other(q, v)) for q in plaqs_of(v) if q != p]
    return _succ[a]

_pred = {}
def pred(a):
    if a not in _pred:
        p, u, v = a
        _pred[a] = [(q, other(q, u), u) for q in plaqs_of(u) if q != p]
    return _pred[a]

def half_paths(a0, steps, fwd):
    # returns list of (end arc, mark) ; fwd: marks of arcs a0..a_{steps-1}; bwd: marks of a_{m-steps}..a_{m-1}
    res = []
    def rec(a, depth, mark):
        if depth == steps:
            res.append((a, mark)); return
        nxt = succ(a) if fwd else pred(a)
        for b in nxt:
            if fwd:
                rec(b, depth + 1, mark ^ selinfo(a[0])[1])
            else:
                rec(b, depth + 1, mark ^ selinfo(b[0])[1])
    rec(a0, 0, frozenset())
    return res

def count_link(e, m):
    hf, hb = m // 2, m - m // 2
    arcs = []
    for p in plaqs_of(e):
        sel, com = selinfo(p)
        assert e in com
        arcs.append((p, sel[0], sel[1])); arcs.append((p, sel[1], sel[0]))
    cnt = Counter(); total = 0
    for a0 in arcs:
        F = defaultdict(list)
        for (a, mk) in half_paths(a0, hf, True):
            F[a].append(mk)
        for (a, mk) in half_paths(a0, hb, False):
            for mf in F.get(a, ()):
                h = mf ^ mk
                total += 1
                if e in h:
                    cnt[h] += 1
    return total, cnt

if __name__ == '__main__':
    m = int(sys.argv[1]); ncl = int(sys.argv[2]) if len(sys.argv) > 2 else 32
    links = [(z, i) for z in itertools.product((0, 1), repeat=4) for i in range(4) if colour(z, i) not in PAIR]
    best = 0
    for e in links[:ncl]:
        total, cnt = count_link(e, m)
        mx = max(cnt.values()) if cnt else 0
        best = max(best, mx)
        print(e, 'rooted closed words at 12 arcs:', total, ' max_h R_%d(h) =' % m, mx, flush=True)
        _succ.clear(); _pred.clear()
    print('m=%d classes=%d max R=%d -> per-mark mass <= %d' % (m, min(ncl, len(links)), best, 2 * best))
