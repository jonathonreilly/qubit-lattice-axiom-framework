"""Exact Z^4 closed-walk counts (period-5 t-torus = period 10, exact for n<=8) for all 192 arcs;
check they depend only on the arcParents class label; check the label = adjacent/parallel selected sides."""
import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"): os.environ[v]="1"
import numpy as np, pickle
from itertools import product
import lean_data as L
from geom import colour, sides, tvec, add
sel, oth, arcs, rules = pickle.load(open("geom.pkl","rb"))
P = 5
cells = list(product(range(P), repeat=4)); cid = {c:i for i,c in enumerate(cells)}
nC = len(cells)
disp = []
for a,(v,f) in enumerate(arcs):
    u = [s for s in sides(f) if s != v and colour(s) < 2][0]
    disp.append(tvec(u))
# predecessor gather: state (b, c) <- (a, c - disp[a]) for a with b in succ(a)
preds = [[] for _ in range(192)]
for a,(rev,*_) in enumerate(rules):
    for i in range(6):
        b = 6*(rev//6)+i
        if b != rev: preds[b].append(a)
assert all(len(p)==5 for p in preds)
shifted = {}
def shift_idx(d):
    if d not in shifted:
        shifted[d] = np.array([cid[tuple((c[k]-d[k]) % P for k in range(4))] for c in cells])
    return shifted[d]
V = np.zeros((192, nC, 192), dtype=np.uint32)
for s in range(192): V[s, 0, s] = 1
res = {}
for n in range(1, 9):
    N = np.zeros_like(V)
    for b in range(192):
        for a in preds[b]:
            N[b] += V[a][shift_idx(disp[a])]
    V = N
    if n % 2 == 0:
        res[n] = [int(V[s,0,s]) for s in range(192)]
lab = [r[3] for r in L.arcParents]
print("labels: #0 =", lab.count(0), " #4 =", lab.count(4))
for n in res:
    by = {}
    for s in range(192): by.setdefault(lab[s], set()).add(res[n][s])
    print("n=%d per-class values:" % n, {k: sorted(v) for k,v in by.items()},
          " per-node 4A+2B =", 4*min(by[0])+2*min(by[4]))
# geometric meaning of labels
def parallel(a):
    v,f = arcs[a]; u = [s for s in sides(f) if s != v and colour(s) < 2][0]
    return [i for i in range(4) if v[i]%2] == [i for i in range(4) if u[i]%2]
print("label 4 <=> parallel selected sides:", all((lab[a]==4) == parallel(a) for a in range(192)))
