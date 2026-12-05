"""Follow-up: per-mark rooted counts with integer-bitmask marks (same definition as permark.py).
Each link gets a lazily assigned bit; the mark of a word is the XOR of the bits of the
complementary sides of its plaquettes.  Usage: python3 permark2.py m [nclasses]"""
import sys, itertools
from collections import defaultdict, Counter
import permark as PM

_bit = {}
def bit(l):
    if l not in _bit:
        _bit[l] = 1 << len(_bit)
    return _bit[l]
_pm = {}
def pmark(p):
    if p not in _pm:
        _, com = PM.selinfo(p)
        b = 0
        for s in com: b ^= bit(s)
        _pm[p] = b
    return _pm[p]

def half(a0, steps, fwd):
    res = []
    stack = [(a0, 0, 0)]
    while stack:
        a, d, mk = stack.pop()
        if d == steps:
            res.append((a, mk)); continue
        if fwd:
            m2 = mk ^ pmark(a[0])
            for b in PM.succ(a): stack.append((b, d + 1, m2))
        else:
            for b in PM.pred(a): stack.append((b, d + 1, mk ^ pmark(b[0])))
    return res

def count_link(e, m):
    hf, hb = m // 2, m - m // 2
    eb = bit(e)
    arcs = []
    for p in PM.plaqs_of(e):
        sel, com = PM.selinfo(p)
        assert e in com
        arcs.append((p, sel[0], sel[1])); arcs.append((p, sel[1], sel[0]))
    cnt = Counter(); total = 0
    for a0 in arcs:
        F = defaultdict(list)
        for a, mk in half(a0, hf, True):
            F[a].append(mk)
        for a, mk in half(a0, hb, False):
            fl = F.get(a)
            if not fl: continue
            total += len(fl)
            for mf in fl:
                h = mf ^ mk
                if h & eb:
                    cnt[h] += 1
    return total, cnt

if __name__ == '__main__':
    m = int(sys.argv[1]); ncl = int(sys.argv[2]) if len(sys.argv) > 2 else 32
    links = [(z, i) for z in itertools.product((0, 1), repeat=4) for i in range(4) if PM.colour(z, i) not in PM.PAIR]
    best = 0
    for e in links[:ncl]:
        total, cnt = count_link(e, m)
        mx = max(cnt.values()) if cnt else 0
        best = max(best, mx)
        print(e, 'rooted closed words at 12 arcs:', total, ' marks containing e:', len(cnt), ' max_h R_%d(h) =' % m, mx, flush=True)
        PM._succ.clear(); PM._pred.clear(); _pm.clear(); _bit.clear()
    print('m=%d classes=%d max R=%d -> per-mark mass <= %d' % (m, min(ncl, len(links)), best, 2 * best))
