"""Own construction of the projected link graph on a 4-torus of side N.

Colour of the positive i-link at z: i XOR XOR_j (z_j mod 2) J(i XOR j), J=(0,2,3,1)
(library/gap-sfsheet-repair-astra62.md, "Two link colours").
Nodes of pair `pair` = links whose colour is in pair; each plaquette joins its two
selected sides.  Union graph = both pairs.
"""
import itertools

J = (0, 2, 3, 1)


def colour(z, i):
    c = i
    for j in range(4):
        if z[j] % 2:
            c ^= J[i ^ j]
    return c


def build(N, pairs=((0, 1), (2, 3))):
    sites = list(itertools.product(range(N), repeat=4))
    sidx = {z: n for n, z in enumerate(sites)}
    def add(z, i, s=1):
        w = list(z); w[i] = (w[i] + s) % N; return tuple(w)
    def lid(z, i):
        return sidx[z] * 4 + i
    nlinks = len(sites) * 4
    col = [None] * nlinks
    for z in sites:
        for i in range(4):
            col[lid(z, i)] = colour(z, i)
    plaq = []      # (link a, link b) selected sides, per pair
    edges = []     # list of (u, v, plaquette id, pair index)
    pid = 0
    for z in sites:
        for i in range(4):
            for k in range(i + 1, 4):
                sides = [lid(z, i), lid(add(z, i), k), lid(add(z, k), i), lid(z, k)]
                cs = [col[s] for s in sides]
                assert sorted(cs) == [0, 1, 2, 3], (z, i, k, cs)
                for pi, pr in enumerate(pairs):
                    sel = [s for s in sides if col[s] in pr]
                    assert len(sel) == 2
                    edges.append((sel[0], sel[1], pid, pi))
                pid += 1
    return dict(N=N, sites=sites, sidx=sidx, col=col, edges=edges, nlinks=nlinks,
                lid=lid, add=add, nplaq=pid)


def adjacency_lists(G, pair_index=None):
    adj = {}
    for (u, v, p, pi) in G['edges']:
        if pair_index is not None and pi != pair_index:
            continue
        adj.setdefault(u, []).append((v, p))
        adj.setdefault(v, []).append((u, p))
    return adj


def arcs(G, pair_index=None):
    """Arcs (p, tail, head); successor lists for nonbacktracking walks."""
    A = []
    for (u, v, p, pi) in G['edges']:
        if pair_index is not None and pi != pair_index:
            continue
        A.append((p, pi, u, v)); A.append((p, pi, v, u))
    out = {}
    for n, (p, pi, t, h) in enumerate(A):
        out.setdefault((pi, t), []).append(n)
    succ = []
    for n, (p, pi, t, h) in enumerate(A):
        succ.append([m for m in out[(pi, h)] if A[m][0] != p])
    return A, succ, out
