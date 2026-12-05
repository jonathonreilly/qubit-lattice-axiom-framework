"""Exact Z^4 cyclic words through node 0 at lengths 4,6,8: counts, zero-mark counts, residue pi."""
from collections import Counter
from g2 import step
def comp_links(a, c):  # lattice complementary links of arc a from node at cell vector c: (type, cellvec)
    return [(l, tuple(x+y for x, y in zip(c, tv))) for (l, tv) in step[a]['comp']]
res = {}
def enum(n):
    out = []
    def rec(v, k, c, first, path):
        if len(path) == n:
            if v == 0 and c == (0,0,0,0) and k != first and True:
                out.append(list(path))
            return
        for kk in range(6):
            if kk == k: continue
            a = 6*v+kk; s = step[a]
            rec(s['dest'], s['slot'], tuple(x+y for x,y in zip(c, s['t'])), first if path else kk, path+[(a, c)])
    rec(0, None, (0,0,0,0), None, [])
    return out
for n in (4, 6, 8):
    ws = enum(n)
    # cyclic: last arrival slot != first out slot (k != first) enforced above
    marks = []
    for w in ws:
        m = Counter()
        for a, c in w:
            for lk in comp_links(a, c): m[lk] ^= 1
        marks.append(frozenset(x for x, b in m.items() if b))
    zero = sum(1 for m in marks if not m)
    def pi(m):
        p = Counter(l for (l, _) in m); return frozenset(l for l, b in p.items() if b % 2)
    pizero = sum(1 for m in marks if not pi(m))
    print("length", n, "cyclic words at node0:", len(ws), " zero lifted mark:", zero, " pi=0:", pizero)
