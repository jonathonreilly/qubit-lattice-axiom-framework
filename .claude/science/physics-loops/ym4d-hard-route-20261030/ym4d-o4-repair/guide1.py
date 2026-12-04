import sys, numpy as np
from scipy.sparse.linalg import eigsh
from fold import *
# sanity: flat field gives 6 on full tile
sel, comp, faces = build(6)
one = np.tile([1., 0, 0, 0], (len(comp), 1))
A = operator(sel, comp, faces, one)
print("nodes", len(sel), "comp", len(comp), "faces", len(faces))
print("flat full tile top", eigsh(A, k=1, which="LA")[0][0])
keys = list(sel)
for seed in range(1, 7):
    rng = np.random.default_rng(seed)
    A = operator(sel, comp, faces, haar(len(comp), rng))
    val, vec = eigsh(A, k=3, which="LA", tol=1e-9)
    v = vec[:, -1].reshape(-1, 4); mass = (v**2).sum(1)
    # distance to nearest corner (sup norm of folded coords of the link midpoint)
    def cd(key):
        s, a = key
        return max(min(x, 6 - x) if j != a else min(x + .5, 5.5 - x) for j, x in enumerate(s))
    d = np.array([cd(k) for k in keys])
    print(f"seed {seed} top3 {val[::-1].round(4)} mass within corner dist<=1:{mass[d<=1].sum():.3f} <=2:{mass[d<=2.5].sum():.3f}")
