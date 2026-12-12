"""ym4d-annealed-fable/brute.py  (FINISH row 2135).  Run: python3 -I brute.py
Second program for the d-histograms of pairs.c at k = 4, 5.  Other construction of G: all plaquettes
of a box are listed and each gives one edge between its two selected links.  Integers only."""
import sys, os, itertools
from collections import defaultdict, Counter
HERE = os.path.dirname(os.path.abspath(__file__))
J = {0: 0, 1: 2, 2: 3, 3: 1}
def colour(z, i):
    c = i
    for j in range(4):
        if z[j] % 2: c ^= J[i ^ j]
    return c
def build(R):
    adj = defaultdict(list)
    rng = range(-R, R + 1)
    for z in itertools.product(rng, repeat=4):
        for a in range(4):
            for c in range(a + 1, 4):
                za = list(z); za[a] += 1; zc = list(z); zc[c] += 1
                links = [(z, a), (tuple(za), c), (tuple(zc), a), (z, c)]
                cols = [colour(l[0], l[1]) for l in links]
                assert sorted(cols) == [0, 1, 2, 3]
                sel = [l for l, cc in zip(links, cols) if cc < 2]
                u2 = [l for l, cc in zip(links, cols) if cc == 2][0]
                u3 = [l for l, cc in zip(links, cols) if cc == 3][0]
                adj[sel[0]].append((sel[1], u2, u3)); adj[sel[1]].append((sel[0], u2, u3))
    return adj
def run(k, adj, first_parallel):
    root = ((0, 0, 0, 0), 0)
    firsts = [n for n, _, _ in adj[root] if (n[1] == 0) == first_parallel]
    first = firsts[0]
    groups = defaultdict(list)
    def dfs(p, c, depth, l2, l3):
        if depth == k:
            groups[(p, c)].append((Counter(l2), Counter(l3))); return
        for n, u2, u3 in adj[c]:
            if n != p: dfs(c, n, depth + 1, l2 + [u2], l3 + [u3])
    dfs(root, first, 0, [], [])
    out = []
    for g, paths in groups.items():
        H = [0] * (2 * k + 1); zeq = 0
        for a2, a3 in paths:
            for b2, b3 in paths:
                m2 = a2 + b2; m3 = a3 + b3
                d = max(sum(1 for v in m2.values() if v == 1), sum(1 for v in m3.values() if v == 1))
                H[d] += 1
                if all(v % 2 == 0 for v in m2.values()) and all(v % 2 == 0 for v in m3.values()): zeq += 1
        out.append((len(paths), zeq, tuple(H)))
    return sorted(out)
def cfile(k, fs):
    rows = []
    for line in open(os.path.join(HERE, "h_%d_%d.txt" % (k, fs))):
        t = line.split(); rows.append((int(t[1]), int(t[2]), tuple(int(x) for x in t[3:])))
    return sorted(rows)
adj = build(7)
for k in (4, 5):
    for fs, par in ((0, False), (4, True)):
        a = run(k, adj, par); b = cfile(k, fs)
        assert a == b, (k, fs)
        print("k = %d %s: %d end arcs, per-arc (N, Zeq, H) multisets of brute.py and pairs.c agree; Zeq total %d" % (k, "parallel" if par else "adjacent", len(a), sum(r[1] for r in a)))
