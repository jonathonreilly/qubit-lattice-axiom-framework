"""Diagnostic only (floating point): spectrum of node adjacency A on the side-6 torus;
exact moments <v^j> = tr A^(2j)/N by integer propagation at the 32 node classes."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'side6.py')).read().split("reps_sel =")[0])
from fractions import Fraction
A = np.zeros((N, N))
for u_, v_ in edges:
    A[u_, v_] += 1; A[v_, u_] += 1
ev = np.linalg.eigvalsh(A)
v = np.sort(ev ** 2)[::-1]
print("max v", v[0], "count of v > 35.99:", int((v > 35.99).sum()), "of", N, "-> normalized", int((v > 35.99).sum()), "/", N)
print("largest v below 35.99:", v[v < 35.99][0], " h = 841/25 =", 841 / 25)
As = sp.csr_matrix(A.astype(np.int64))
reps = [nid[l] for l in sel if all(x < 2 for x in l[0])]
X = np.zeros((N, len(reps)), dtype=np.int64)
for c, r in enumerate(reps): X[r, c] = 1
tr = []
for k in range(1, 11):
    X = As @ X
    if k % 2 == 0:
        tr.append([int(X[r, c]) for c, r in enumerate(reps)])
print("closed walk counts (A^2j)_vv, j=1..5, distinct over 32 classes:", [sorted(set(t)) for t in tr])
