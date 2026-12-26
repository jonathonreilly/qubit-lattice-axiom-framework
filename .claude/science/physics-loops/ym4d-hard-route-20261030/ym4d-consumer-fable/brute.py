"""ym4d-consumer-fable/brute.py  (FINISH row 2138).  Run: python3 -I brute.py
Second program for the (n, d, P) histograms of walks.c, n <= 6, roots of both selected colours.
Other construction of G (all plaquettes of a box, one edge each), multisets for the link counts,
P recomputed from the visit counts at the leaf.  Integers only."""
import os, itertools
from collections import defaultdict, Counter
from math import factorial
HERE = os.path.dirname(os.path.abspath(__file__))
J = {0: 0, 1: 2, 2: 3, 3: 1}
def colour(z, i):
    c = i
    for j in range(4):
        if z[j] % 2: c ^= J[i ^ j]
    return c
def build(R):
    adj = defaultdict(list)
    for z in itertools.product(range(-R, R + 1), repeat=4):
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
def run(N, adj, root):
    H = Counter(); saw = Counter()
    def dfs(path, l2, l3):
        n = len(path) - 1
        if n > 0:
            vis = Counter(path[:-1]); P = 1
            for v in vis.values(): P *= factorial(v + 1)
            d2 = sum(1 for v in Counter(l2).values() if v == 1)
            d3 = sum(1 for v in Counter(l3).values() if v == 1)
            H[(n, max(d2, d3), P)] += 1
            if len(set(path)) == len(path): saw[n] += 1
        if n == N: return
        for nx, a, b in adj[path[-1]]:
            dfs(path + [nx], l2 + [a], l3 + [b])
    dfs([root], [], [])
    return H, saw
def cfile(fn, N):
    H = Counter(); saw = Counter()
    for line in open(os.path.join(HERE, fn)):
        t = line.split()
        if t[0] == "SAW":
            if int(t[1]) <= N: saw[int(t[1])] += int(t[2])
        elif int(t[0]) <= N: H[(int(t[0]), int(t[1]), int(t[2]))] += int(t[3])
    return H, saw
adj = build(8)
assert all(len(v) == 6 for k, v in adj.items() if max(abs(t) for t in k[0]) <= 6)
for rd, fn in ((0, "w8_r0.txt"), (1, "w8_r1.txt")):
    root = ((0, 0, 0, 0), rd); assert colour(*root) < 2
    a = run(6, adj, root); b = cfile(fn, 6)
    assert a[0] == b[0] and a[1] == b[1], rd
    print("root direction %d (colour %d): (n, d, P) histograms and self-avoiding counts of brute.py and walks.c agree for n <= 6; SAW counts %s" % (rd, colour(*root), [a[1][n] for n in range(1, 7)]))
h0 = cfile("w8_r0.txt", 8); h1 = cfile("w8_r1.txt", 8)
print("walks.c histograms of the two root colours are equal to depth 8:", h0 == h1)
