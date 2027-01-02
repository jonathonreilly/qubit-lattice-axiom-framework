"""Row 2155 guide tools (float; GUIDE only). Own implementation of the folded operator.
Folded graph: selected links of the closed tile [0,SIDE]^4 (optionally the sub-box [0,m]^4
at the origin corner, Dirichlet outside).  Weight of a plaquette edge: w_p/sqrt(w_v w_v')."""
import os
for o in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"):
    os.environ[o] = "1"
import numpy as np
from itertools import product, combinations
from math import sqrt

ROT = (0, 2, 3, 1)
def colour(site, axis):
    v = axis
    for o, c in enumerate(site):
        if c % 2:
            v ^= ROT[axis ^ o]
    return v
def step(s, a):
    t = list(s); t[a] += 1; return tuple(t)
def plaq(s, a, b):
    return ((s, a), (step(s, a), b), (step(s, b), a), (s, b))   # U1 U2 U3^* U4^*

def build(SIDE=6, m=None, mirrors_hi=True):
    """returns selected index, complementary index, list of faces
    (face = (i_sel0, i_sel1, slot0, slot1, [comp idx or -1]*4, weight))"""
    if m is None: m = SIDE
    def bdry(x):
        return x == 0 or (mirrors_hi and x == SIDE)
    def mult(site, active):
        return 2 ** sum((a in active) or (not bdry(x)) for a, x in enumerate(site))
    sel, comp, faces = {}, {}, []
    for s in product(range(m + 1), repeat=4):
        for a in range(4):
            if s[a] < m:
                (sel if colour(s, a) < 2 else comp).setdefault((s, a), None)
    for d in (sel, comp):
        for k, key in enumerate(d): d[key] = k
    for s in product(range(m + 1), repeat=4):
        for a, b in combinations(range(4), 2):
            if s[a] < m and s[b] < m:
                f = plaq(s, a, b)
                slots = [k for k, e in enumerate(f) if e in sel]
                assert len(slots) == 2
                e0, e1 = f[slots[0]], f[slots[1]]
                w = mult(s, (a, b)) / sqrt(mult(e0[0], (e0[1],)) * mult(e1[0], (e1[1],)))
                faces.append((sel[e0], sel[e1], slots[0], slots[1],
                              [comp.get(e, -1) for e in f], w))
    return sel, comp, faces

def qmul(p, q):
    a, u = p[..., :1], p[..., 1:]
    b, v = q[..., :1], q[..., 1:]
    return np.concatenate((a*b - np.sum(u*v, -1, keepdims=True), a*v + b*u + np.cross(u, v)), -1)
CONJ = np.array([1., -1, -1, -1])

def operator(sel, comp, faces, Q):
    """dense symmetric matrix 4|sel| from complementary quaternions Q (n,4)"""
    from scipy.sparse import coo_matrix
    nf = len(faces)
    i0 = np.array([f[0] for f in faces]); i1 = np.array([f[1] for f in faces])
    s0 = np.array([f[2] for f in faces]); s1 = np.array([f[3] for f in faces])
    w = np.array([f[5] for f in faces])
    L = np.zeros((4, nf, 4))
    for k in range(4):
        idx = np.array([f[4][k] for f in faces])
        ok = idx >= 0
        L[k, ok] = Q[idx[ok]]
    rows, cols, vals = [], [], []
    ar = np.arange(nf); E = np.eye(4)
    for a, b in product(range(4), repeat=2):
        L[s0, ar] = E[a]; L[s1, ar] = E[b]
        t = qmul(qmul(L[0], L[1]), qmul(L[2]*CONJ, L[3]*CONJ))[:, 0]
        rows.append(4*i0 + a); cols.append(4*i1 + b); vals.append(w * t)
    n = 4 * len(sel)
    H = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)).tocsr()
    return H + H.T

def haar(n, rng):
    q = rng.normal(size=(n, 4)); return q / np.linalg.norm(q, axis=1)[:, None]
