"""Own quotient DP (explicit successor loops) vs Tables.lean counts."""
import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"): os.environ[v]="1"
import numpy as np, pickle, sys
import lean_data as L
sel, oth, arcs, rules = pickle.load(open("geom.pkl","rb"))
def run(q, bits, depth, seed):
    nb = 1 << bits
    planes = L.linkPlanes
    moves = []
    for a,(rev,jump,l1,s1,l2,s2) in enumerate(rules):
        lab = np.zeros(q, dtype=np.int64)
        for j in range(q):
            x = 0
            for k in range(bits):
                x |= (((planes[l1][k] >> ((j+s1) % q)) & 1) ^ ((planes[l2][k] >> ((j+s2) % q)) & 1)) << k
            lab[j] = x
        tgt_cell = (np.arange(q) + jump) % q
        # index map: source (j,h) -> target (tgt_cell[j], h ^ lab[j])
        tgt = (tgt_cell[:,None]*nb + (np.arange(nb)[None,:] ^ lab[:,None])).ravel()
        succ = [6*(rev//6)+i for i in range(6) if 6*(rev//6)+i != rev]
        moves.append((tgt, succ))
    V = np.zeros((192, q*nb), dtype=np.uint64); V[seed, 0] = 1
    out = []
    for n in range(1, depth+1):
        N = np.zeros_like(V)
        for a,(tgt,succ) in enumerate(moves):
            moved = np.zeros(q*nb, dtype=np.uint64); moved[tgt] = V[a]
            for b in succ: N[b] += moved
        V = N
        if n % 2 == 0:
            row = V[seed].reshape(q, nb)[0]
            out.append((int(row[0]), int(row.max())))
    return out
for f in range(4):
    q, bits, depth = L.boxes[f]; seed = 0 if f % 2 == 0 else 4
    got = run(q, bits, depth, seed)
    print(f, (q,bits,depth,seed), "equal to Tables.lean:", got == L.counts[f])
    if got != L.counts[f]: print(got); print(L.counts[f])
    sys.stdout.flush()
