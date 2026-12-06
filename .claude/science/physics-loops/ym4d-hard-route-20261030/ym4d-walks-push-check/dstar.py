# D*_r(f') = sum_g (B_*^r)_{f' g}^2 on the parity cover, by propagation of (arc, parity) states.
# Lifted arc = (base arc, parity at its tail); stepping over arc a adds mark(a).
import sys
from collections import Counter
from lat import Graph, reps, pair_of


def dstar(G, f, r):
    marks = {}
    cur = Counter({(f, 0): 1})
    for _ in range(r):
        nxt = Counter()
        for ((u, v), h), c in cur.items():
            ma = marks.get((u, v))
            if ma is None:
                ma = [m for w, _, m in G.nbrs(u) if w == v][0]
                marks[(u, v)] = ma
            h2 = h ^ ma
            for w, _, _ in G.nbrs(v):
                if w != u:
                    nxt[((v, w), h2)] += c
        cur = nxt
    return sum(c * c for c in cur.values())


if __name__ == "__main__":
    arg = sys.argv[1]
    r = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    P = None if arg == "Z4" else tuple(int(t) for t in arg.split(","))
    vals = []
    for link in reps():
        G = Graph(P, pair_of(link))
        for w, _, _ in G.nbrs(link):
            vals.append(dstar(G, (link, w), r))
    print(f"P={arg} r={r}: D*_r over all 384 representative arcs: max {max(vals)} min {min(vals)} distinct {sorted(set(vals))}")
