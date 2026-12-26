"""Exact cyclically nonbacktracking closed-word counts on the side-6 torus (row 2166 check).
Upper bounds for Z^4 counts by folding (covering map injective on rooted words)."""
import itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import scipy.sparse as sp
from geom import *

L = (6, 6, 6, 6)
sites = list(itertools.product(range(6), repeat=4))
links = [(z, i) for z in sites for i in range(4)]
sel = [l for l in links if colour(*l) in SEL]
unsel = [l for l in links if colour(*l) not in SEL]
nid = {l: k for k, l in enumerate(sel)}
plaqs = [(z, a, b) for z in sites for a, b in itertools.combinations(range(4), 2)]
edges = []
for p in plaqs:
    s, u = split(p, L)
    edges.append((nid[s[0]], nid[s[1]]))
N = len(sel)
# arcs: 2k = edge k forward (s0->s1), 2k+1 reverse
arcs = []
for k, (u_, v_) in enumerate(edges):
    arcs.append((u_, v_, k)); arcs.append((v_, u_, k))
out = [[] for _ in range(N)]
for a, (t, h, k) in enumerate(arcs):
    out[t].append(a)
assert all(len(o) == 6 for o in out)
rows, cols = [], []
for a, (t, h, k) in enumerate(arcs):
    for b in out[h]:
        if arcs[b][2] != k:
            rows.append(a); cols.append(b)
M = len(arcs)
B = sp.csr_matrix((np.ones(len(rows), dtype=np.int64), (rows, cols)), shape=(M, M))
assert (np.asarray(B.sum(axis=1)).ravel() == 5).all() and (np.asarray(B.sum(axis=0)).ravel() == 5).all()
BT = B.T.tocsr()

def closed_counts(start_arcs, mmax):
    X = np.zeros((M, len(start_arcs)), dtype=np.int64)
    for c, a in enumerate(start_arcs):
        X[a, c] = 1
    res = {}
    for m in range(1, mmax + 1):
        X = BT @ X   # column c = e_a^T B^m
        res[m] = int(sum(int(X[a, c]) for c, a in enumerate(start_arcs)))
        if m == 12:
            d12 = int(sum(int((X[:, c].astype(object) ** 2).sum()) for c in range(len(start_arcs))))
    return res, d12

reps_sel = [l for l in sel if all(x < 2 for x in l[0])]
reps_uns = [l for l in unsel if all(x < 2 for x in l[0])]
print("nodes", N, "arcs", M, "selected reps", len(reps_sel), "unselected reps", len(reps_uns))
allC = []
for l in reps_sel:
    C, d12 = closed_counts(out[nid[l]], 22)
    allC.append((tuple(C[m] for m in range(2, 23, 2)), d12))
# unselected: six incident plaquettes, each oriented once (forward arc)
eid = {p: k for k, p in enumerate(plaqs)}
for l in reps_uns:
    ps = plaqs_at_link(l[0], l[1], L)
    st = [2 * eid[p] for p in ps]
    C, d12 = closed_counts(st, 22)
    allC.append((tuple(C[m] for m in range(2, 23, 2)), d12))
vals = set(allC)
print("distinct (C_2..C_22, D_12) lines over 32 selected + 32 unselected reps:", len(vals))
for v in vals:
    print("C_2..C_22 =", list(v[0])); print("D_12 =", v[1])
