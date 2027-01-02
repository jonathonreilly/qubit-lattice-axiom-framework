# Unmarked return counts by arc propagation (matrix powers of B), exact integers.
#  - on Z^4 with closing translations D = {0, +-6e_j, +-8e_j} ("enlarged", torus-free bound)
#  - on actual tori.
# Quantities: per selected node, sum over 6 outgoing arcs of (B^m)_ff, m = 4, 6, 8;
# D_5 sums over the 6 incoming and the 6 outgoing arcs; sum over outgoing f of
# (D_5(f) + D_5(fbar))/2  (>= sum sqrt(D_5(f) D_5(fbar)));
# the same three for the six plaquette arcs at an unselected link.
import sys
from collections import Counter
from lat import Graph, reps, pair_of, plaqs_at_link

D = [(0, 0, 0, 0)]
for j in range(4):
    for s in (6, -6, 8, -8):
        t = [0, 0, 0, 0]
        t[j] = s
        D.append(tuple(t))


def tr_node(n, t, P):
    z, i = n
    w = tuple(z[k] + t[k] for k in range(4))
    if P is not None:
        w = tuple(w[k] % P[k] for k in range(4))
    return (w, i)


def tr_arc(a, t, P):
    return (tr_node(a[0], t, P), tr_node(a[1], t, P))


def rev(a):
    return (a[1], a[0])


def prop(G, f, steps):
    cur = Counter({f: 1})
    for _ in range(steps):
        nxt = Counter()
        for (u, v), c in cur.items():
            for w, _, _ in G.nbrs(v):
                if w != u:
                    nxt[(v, w)] += c
        cur = nxt
    return cur


def closed(G, f, m, P, enlarged):
    a = m // 2
    b = m - a
    F = prop(G, f, a)
    R = prop(G, rev(f), b)
    ts = D if enlarged else [(0, 0, 0, 0)]
    tot = 0
    for g, c in F.items():
        for t in ts:
            # (B^b)_{g, f+t} = (B^b)_{g-t, f} = R[rev(g-t)]
            mt = tuple(-x for x in t)
            tot += c * R.get(rev(tr_arc(g, mt, P)), 0)
    return tot


def d5(G, f, P, enlarged):
    E = prop(G, f, 5)
    ts = D if enlarged else [(0, 0, 0, 0)]
    tot = 0
    for g, c in E.items():
        for t in ts:
            tot += c * E.get(tr_arc(g, t, P), 0)
    return tot


def run(P, enlarged):
    rows = []
    for link in reps():
        pr = pair_of(link)
        G = Graph(P, pr)
        v = link
        outs = [(v, w) for w, _, _ in G.nbrs(v)]
        cl = [sum(closed(G, f, m, P, enlarged) for f in outs) for m in (4, 6, 8)]
        dout = [d5(G, f, P, enlarged) for f in outs]
        din = [d5(G, rev(f), P, enlarged) for f in outs]
        half = sum(dout) + sum(din)  # = 2 * sum (D5(f)+D5(fbar))/2
        # unselected: same link for the other pair, its six plaquette arcs (lower->upper sel)
        H = Graph(P, 1 - pr)
        arcs = []
        for pid in plaqs_at_link(link, P):
            sel, uns = H.plaq_info(pid)
            arcs.append((sel[0], sel[1]))
        ucl = [sum(closed(H, f, m, P, enlarged) for f in arcs) for m in (4, 6, 8)]
        ua = [d5(H, f, P, enlarged) for f in arcs]
        ub = [d5(H, rev(f), P, enlarged) for f in arcs]
        rows.append((link, cl, sum(din), sum(dout), half, ucl, sum(ua), sum(ub), sum(ua) + sum(ub)))
    return rows


if __name__ == "__main__":
    arg = sys.argv[1]
    enlarged = arg == "Z4"
    P = None if arg == "Z4" else tuple(int(t) for t in arg.split(","))
    rows = run(P, enlarged)
    tag = "Z4 enlarged by D" if enlarged else f"torus {P}"
    print(tag)
    print(" node closed m=4,6,8 values:", sorted(set(tuple(r[1]) for r in rows)))
    print(" node D5 incoming-sum max:", max(r[2] for r in rows), " outgoing-sum max:", max(r[3] for r in rows),
          " max (in+out)/2:", max(r[4] for r in rows) / 2)
    print(" unsel closed m=4,6,8 values:", sorted(set(tuple(r[5]) for r in rows)))
    print(" unsel D5 sums max (one orientation, other):", max(r[6] for r in rows), max(r[7] for r in rows),
          " max (a+b)/2:", max(r[8] for r in rows) / 2)
    print(" all <= 73630 (half-sum test):", all(r[4] <= 2 * 73630 and r[8] <= 2 * 73630 for r in rows))
    print(" closed m=8 <= 1430:", all(r[1][2] <= 1430 and r[5][2] <= 1430 for r in rows),
          " m=6 <= 170:", all(r[1][1] <= 170 and r[5][1] <= 170 for r in rows),
          " m=4 <= 4:", all(r[1][0] <= 4 and r[5][0] <= 4 for r in rows))
