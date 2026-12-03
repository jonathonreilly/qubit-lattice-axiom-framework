# Compare exact Haar integrals (derived by disk gluing, see report) with the
# conditional bound prod_v 1/(s_v+1)! * sum_{allowed pairings} 4^{L} and with
# the multiset form sum_M 4^{|M|} prod k_p!/prod h_l!.
import sys, itertools, math; sys.path.insert(0, sys.argv[1])
from graph import *
from fractions import Fraction as Q
from collections import Counter, defaultdict
P = (6, 6, 6, 6)
def pl(z, i, j):
    z = tuple(c % 6 for c in z)
    for (b, bd) in plaqs(P):
        if b == (z, min(i,j), max(i,j)): return b, bd
def matchings(slots, block):
    if not slots: yield []; return
    a = slots[0]
    for t in range(1, len(slots)):
        b = slots[t]
        if block[a] == block[b]: continue
        rest = slots[1:t] + slots[t+1:]
        for m in matchings(rest, block): yield [(a, b)] + m
def bound(support, pair):
    sel = lambda l: col(*l) in pair
    ends = {}   # plaquette -> (v, w)
    inc = defaultdict(list)
    for b, bd, k in support:
        s = [l for l, o in bd if sel(l)]
        ends[b] = (s[0], s[1]); inc[s[0]].append((b, k)); inc[s[1]].append((b, k))
    kp = {b: k for b, bd, k in support}
    nodes = list(inc)
    coeff = Q(1)
    per_node = []
    for v in nodes:
        slots = [(b, i) for b, k in inc[v] for i in range(k)]
        assert len(slots) % 2 == 0
        s = len(slots) // 2
        coeff /= math.factorial(s + 1)
        per_node.append(list(matchings(slots, {sl: sl[0] for sl in slots})))
    total = 0; walks = Counter()
    for choice in itertools.product(*per_node):
        pairmap = {}
        for v, m in zip(nodes, choice):
            for a, b in m: pairmap[(v, a)] = (v, b); pairmap[(v, b)] = (v, a)
        seen = set(); L = 0; ms = []
        for v in nodes:
            for (b, k) in inc[v]:
                for i in range(k):
                    st = (v, (b, i))
                    if st in seen: continue
                    L += 1; seq = []
                    cur = st
                    while cur not in seen:
                        seen.add(cur)
                        v0, (bb, ii) = cur
                        x, y = ends[bb]; other = y if v0 == x else x
                        nxt = (other, (bb, ii)); seen.add(nxt); seq.append(bb)
                        cur = pairmap[nxt]
                    ms.append(seq)
        total += 4 ** L
        # canonical multiset of unoriented cyclic plaquette sequences
        def canon(seq):
            n = len(seq); cands = []
            for s in (seq, seq[::-1]):
                for r in range(n): cands.append(tuple(s[r:] + s[:r]))
            return min(cands)
        walks[tuple(sorted(canon(s) for s in ms))] += 1
    msum = 0
    for M, cnt in walks.items():
        h = Counter(M)
        msum += 4 ** len(M) * math.prod(math.factorial(k) for k in kp.values()) // math.prod(math.factorial(x) for x in h.values())
        assert cnt <= math.prod(math.factorial(k) for k in kp.values()) // math.prod(math.factorial(x) for x in h.values())
    return coeff * total, coeff * msum, len(walks)
def cube(z0, axes, k, skip=None):
    a, b, c = axes; out = []
    for (i, j) in ((a, b), (a, c), (b, c)):
        other = ({a, b, c} - {i, j}).pop()
        for s in (0, 1):
            z = list(z0); z[other] += s
            if skip == (other, s): continue
            bb, bd = pl(z, i, j); out.append((bb, bd, k))
    return out
tests = []
# fundamental cube and doubled cube
tests.append(('cube k=1', cube((0,0,0,0), (0,1,2), 1), Q(1, 16)))
tests.append(('cube k=2 (doubled)', cube((0,0,0,0), (0,1,2), 2), Q(1, 81)))
tests.append(('cube k=2 on axes 1,2,3 at odd base', cube((1,0,1,0), (1,2,3), 2), Q(1, 81)))
for (a, bk, m) in ((1,1,2), (1,2,1), (1,2,3), (2,2,2), (2,2,4), (2,1,3)):
    sup = cube((0,0,0,0), (0,1,2), a, skip=(0,1)) + cube((1,0,0,0), (0,1,2), bk, skip=(0,0))
    bb, bd = pl((1,0,0,0), 1, 2); sup.append((bb, bd, m))
    exact = Q(1, (a+1)**4 * (bk+1)**4)
    tests.append((f'two cubes, cube1 k={a}, cube2 k={bk}, middle k={m}', sup, exact))
    sup = cube((0,1,0,1), (1,2,3), a, skip=(1,1)) + cube((0,2,0,1), (1,2,3), bk, skip=(1,0))
    bb, bd = pl((0,2,0,1), 2, 3); sup.append((bb, bd, m))
    tests.append((f'  same, axes 1,2,3 shifted', sup, exact))
for name, sup, exact in tests:
    for pair in ((0,1), (2,3)):
        A, Bm, nM = bound(sup, pair)
        print(f'{name:45s} pair {pair}: exact {exact} = {float(exact):.3e}; pairing bound {float(A):.3e}; multiset bound {float(Bm):.3e}; ratio exact/pairing {float(exact/A):.3f}; ok {exact <= A <= Bm}')
        sys.stdout.flush()
