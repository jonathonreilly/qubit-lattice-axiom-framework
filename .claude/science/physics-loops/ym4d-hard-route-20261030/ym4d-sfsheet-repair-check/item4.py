import sys, itertools, math; sys.path.insert(0, sys.argv[1])
from graph import *
from fractions import Fraction as Q
from collections import defaultdict, Counter
# (a) four-cycles through each selected node: images
P = (6,6,6,6)
for pair in ((0,1),(2,3)):
    sel = lambda l: col(*l) in pair
    nb = defaultdict(list); bdof = {}
    for b, bd in plaqs(P):
        bdof[b] = [l for l, o in bd]
        s = [l for l, o in bd if sel(l)]
        nb[s[0]].append((s[1], b)); nb[s[1]].append((s[0], b))
    summary = Counter()
    for z in itertools.product(range(2), repeat=4):
        for i in range(4):
            v = (z, i)
            if not sel(v): continue
            cyc = set()
            for (a, p1) in nb[v]:
                for (bn, p2) in nb[a]:
                    if p2 == p1: continue
                    for (c, p3) in nb[bn]:
                        if p3 == p2: continue
                        for (d, p4) in nb[c]:
                            if p4 != p3 and d == v and p4 != p1:
                                cyc.add(frozenset((p1, p2, p3, p4)))
            for cy in cyc:
                links = Counter(l for p in cy for l in bdof[p])
                planes = {(p[1], p[2]) for p in cy}
                internal = [l for l, n in links.items() if n == 2]
                boundary = [l for l, n in links.items() if n == 1]
                verts = Counter(e for l in internal for e in endpoints(l, P))
                centre = [e for e, n in verts.items() if n == 4]
                summary[(len(cyc), len(planes), len(internal), all(sel(l) for l in internal),
                         len(boundary), all(not sel(l) for l in boundary), len(centre) == 1,
                         centre[0] in endpoints(v, P))] += 1
    print(pair, '(#4-cycles at node, #planes, #internal, internal selected, #boundary, boundary unselected, one centre, centre is endpoint of node):', dict(summary))
# (b) projector identity sum_P |eps_P><eps_P| = (s+1)! * orthogonal projector, s = 1..4
def eps_vec(match, n):
    v = {}
    for idx in itertools.product(range(2), repeat=n):
        val = 1
        for a, b in match:
            if idx[a] == idx[b]: val = 0; break
            val *= 1 if idx[a] < idx[b] else -1
        if val: v[idx] = val
    return v
def all_matchings(pts):
    if not pts: yield []; return
    a = pts[0]
    for t in range(1, len(pts)):
        for m in all_matchings(pts[1:t] + pts[t+1:]): yield [(a, pts[t])] + m
for s in range(1, 5):
    n = 2*s
    vecs = [eps_vec(m, n) for m in all_matchings(list(range(n)))]
    # M = sum |v><v|; check M v_Q = (s+1)! v_Q for every Q (so M/(s+1)! is identity on span, zero off it)
    ok = True
    for w in vecs:
        Mw = defaultdict(int)
        for v in vecs:
            ip = sum(v[k] * w.get(k, 0) for k in v)
            if ip:
                for k, val in v.items(): Mw[k] += ip * val
        if {k: x for k, x in Mw.items() if x} != {k: math.factorial(s+1)*x for k, x in w.items()}: ok = False
    # Haar check: invariants of (C^2)^{(x)2s} have dimension Catalan(s); rank of span(eps_P)
    print(f's={s}: #matchings={len(vecs)}, M eps_Q = (s+1)! eps_Q for all Q: {ok}, trace/((s+1)!)={Q(sum(sum(x*x for x in v.values()) for v in vecs), math.factorial(s+1))}, Catalan={math.comb(2*s, s)//(s+1)}')
# (c) final arithmetic
x = Q(3,20); beta = Q(11,20); c = Q(3,200)+Q(1,1000)
S = 2*(4*x**4 + 170*x**6 + 7110*x**8/(1-25*x**2))
print('S', S, S < Q(1,60), 'c', c)
print('price', beta/4, '<', x*(1-2*c-3*Q(1,60)), beta/4 < x*(1-2*c-3*S))
fin = Q(1,60) - 8*x**4*(1-Q(20,60))
print('final', fin, fin == Q(419,30000), fin < Q(3,200), 'margin', Q(3,200)-fin)
