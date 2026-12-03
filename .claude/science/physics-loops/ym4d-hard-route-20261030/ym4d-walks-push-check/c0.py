# Direct DFS count of closed cyclically non-backtracking words (all, and zero-mark)
# with a fixed first arc, lengths 4..10, by distance-pruned depth-first search.
# Method differs from the row's half-path join.  Exact integers.
import sys
from collections import Counter
from lat import Graph, reps, pair_of, plaqs_at_link

MMAX = 10


def ball(G, v, R):
    dist = {v: 0}
    frontier = [v]
    for d in range(1, R + 1):
        nf = []
        for x in frontier:
            for w, _, _ in G.nbrs(x):
                if w not in dist:
                    dist[w] = d
                    nf.append(w)
        frontier = nf
    return dist


def words_from_arc(G, v, w1, m1, dist):
    """Closed words starting with arc v->w1 (mark bits m1). Returns (all[m], zero[m])."""
    allc = Counter()
    zero = Counter()

    def rec(prev, cur, k, mark):
        # k arcs used, at node cur, came from prev
        for w, _, m in G.nbrs(cur):
            if w == prev:
                continue
            kk = k + 1
            mk = mark ^ m
            if w == v:
                # closing arc cur->v; cyclic condition: first arc v->w1 is not the reverse (v->cur)
                if w1 != cur and kk >= 2:
                    allc[kk] += 1
                    if mk == 0:
                        zero[kk] += 1
            if kk < MMAX:
                rem = MMAX - kk
                if rem <= 5 and dist.get(w, 99) > rem:
                    continue
                rec(cur, w, kk, mk)

    rec(v, w1, 1, m1)
    return allc, zero


def run(P):
    res_node = {}
    res_uns = {}
    for link in reps():
        pr = pair_of(link)
        G = Graph(P, pr)
        v = link
        dist = ball(G, v, 5)
        tot_a, tot_z = Counter(), Counter()
        for w1, _, m1 in G.nbrs(v):
            a, z = words_from_arc(G, v, w1, m1, dist)
            tot_a += a
            tot_z += z
        res_node[link] = (tot_a, tot_z)
        # same link as an UNSELECTED link for the other pair
        H = Graph(P, 1 - pr)
        ua, uz = Counter(), Counter()
        for pid in plaqs_at_link(link, P):
            sel, uns = H.plaq_info(pid)
            assert link in uns
            s0, s1 = sel
            m1 = H.linkbit(uns[0]) ^ H.linkbit(uns[1])
            d0 = ball(H, s0, 5)
            a, z = words_from_arc(H, s0, s1, m1, d0)
            ua += a
            uz += z
        res_uns[link] = (ua, uz)
    return res_node, res_uns


if __name__ == "__main__":
    arg = sys.argv[1]
    P = None if arg == "Z4" else tuple(int(t) for t in arg.split(","))
    rn, ru = run(P)
    for name, res in (("selected node", rn), ("unselected link (6 arcs)", ru)):
        for m in range(4, MMAX + 1, 2):
            va = sorted(set(r[0][m] for r in res.values()))
            vz = sorted(set(r[1][m] for r in res.values()))
            print(f"P={arg} {name} m={m}: all-words values {va}  zero-mark values {vz}")
        odd = [m for r in res.values() for m in list(r[0]) if m % 2]
        print(f"P={arg} {name}: odd lengths seen: {sorted(set(odd))}")
