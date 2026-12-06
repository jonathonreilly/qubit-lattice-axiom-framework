"""GUIDE: minimise the folded top eigenvalue over the complementary field of the full tile.
Soft-max of the top K eigenvalues, projected gradient on (S^3)^n.  Float only."""
import numpy as np, sys
from scipy.sparse.linalg import eigsh
from fold import *
sel, comp, faces = build(6)
nf = len(faces); ar = np.arange(nf)
i0 = np.array([f[0] for f in faces]); i1 = np.array([f[1] for f in faces])
s0 = np.array([f[2] for f in faces]); s1 = np.array([f[3] for f in faces])
w = np.array([f[5] for f in faces])
cidx = np.array([f[4] for f in faces])            # (nf,4), -1 at selected slots
cs = np.array([[k for k in range(4) if f[4][k] >= 0] for f in faces])   # two comp slots
E = np.eye(4)
def grad(Q, V, coef):
    """gradient of sum_k coef_k v_k^T A v_k with respect to Q (R^4 per link)"""
    G = np.zeros_like(Q)
    for v, c in zip(V.T, coef):
        x = v.reshape(-1, 4)
        L = np.zeros((4, nf, 4))
        for k in range(4):
            ok = cidx[:, k] >= 0
            L[k, ok] = Q[cidx[ok, k]]
        L[s0, ar] = x[i0]; L[s1, ar] = x[i1]
        for j in range(2):
            slot = cs[:, j]; keep = L[slot, ar].copy()
            for a in range(4):
                L[slot, ar] = E[a]
                t = qmul(qmul(L[0], L[1]), qmul(L[2]*CONJ, L[3]*CONJ))[:, 0]
                np.add.at(G[:, a], cidx[ar, slot], 2 * c * w * t)
            L[slot, ar] = keep
    return G
rng = np.random.default_rng(2155)
Q = haar(len(comp), rng); K = 24; tau = 40.0; lr = 0.15
best = 9
for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 120):
    A = operator(sel, comp, faces, Q)
    val, vec = eigsh(A, k=K, which="LA", tol=1e-6)
    top = val.max()
    if top < best: best = top; np.save("descent_best.npy", Q)
    if it % 10 == 0: print(it, f"top {top:.5f} 24th {val.min():.5f}", flush=True)
    p = np.exp(tau * (val - top)); p /= p.sum()
    G = grad(Q, vec, p)
    G -= (G * Q).sum(1, keepdims=True) * Q
    Q = Q - lr * G; Q /= np.linalg.norm(Q, axis=1)[:, None]
Qb = np.load("descent_best.npy")
val = eigsh(operator(sel, comp, faces, Qb), k=3, which="LA", tol=1e-10)[0]
print("best field: top eigenvalues", val[::-1])
