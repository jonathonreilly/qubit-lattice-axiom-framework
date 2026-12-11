"""Control 14: exact integer recomputation of the six kernel-certified totals
of the elliptic column test (submission L845-L853), outside Lean.

Inputs: integer stencils obtained by rounding MY float operators (sys2,
automatic differentiation) at the submission's denominators 625 (K'), 22500
(F), 5062500000000 (A); my own orbit representatives; the submission's
deterministic integer proposal iteration (function `solve` of the archive's
fey_inttrial.py, copied below: the trial is arbitrary data, so its origin does
not matter, only that I evaluate the same columns).  Arithmetic: numpy int64
for the iteration and matvecs, Python integers for the dot products.

Pass criterion (before the run): the six totals
 (|u_F|^2, |v_F|^2, |v_I|^2, |v_A|^2, <u_I, a>, <u_A, v_I>) equal
 409335077716706, 9685468335266927882, 566000668651166044,
 256796938659885393399050645776, -51142926819832632136, -61108956282276
exactly.  Any mismatch in a stencil entry, a multiplicity or the residual
arithmetic would change them.
"""
import sys, time, itertools
import numpy as np
from scipy import sparse as sp
import sys2, blk

n = 324
S28 = 2**28; D = 2**24; W = 2**18
kd, fd, ad = 625, 22500, 5062500000000
lam = 3/128
Sy = sys2.System('full', 'c')
mid = np.array([sys2.link_pos(r, mu) for (r, mu) in blk.ALL_TYPES])

def to_real_space(I, J, ud, vals):
    z = ud - (mid[J] - mid[I]); zi = np.rint(z).astype(np.int64)
    assert np.abs(z - zi).max() < 1e-9 and np.abs(np.imag(vals)).max() < 1e-12
    out = {}
    keys, inv = np.unique(zi, axis=0, return_inverse=True); inv = inv.reshape(-1)
    for a, key in enumerate(keys):
        sel = inv == a
        m = sp.csr_matrix((np.real(vals[sel]), (I[sel], J[sel])), shape=(n, n)); m.eliminate_zeros()
        if m.nnz: out[tuple(int(c) for c in key)] = m
    return out
def combo(a, b, ca=1.0, cb=1.0):
    out = {}
    for z in set(a) | set(b):
        m = sp.csr_matrix((ca*a[z] if z in a else 0) + (cb*b[z] if z in b else 0)); m.eliminate_zeros()
        if m.nnz: out[z] = m
    return out
def conv(a, b):
    out = {}
    for x, A in a.items():
        for y, B in b.items():
            z = tuple(u+v for u, v in zip(x, y)); m = A @ B
            out[z] = out[z] + m if z in out else m
    return out
def adj(a): return {tuple(-c for c in z): m.T.tocsr() for z, m in a.items()}
def integerize(st, den, name):
    out = {}; worst = 0.0
    for z, m in st.items():
        c = m.tocoo(); x = c.data*den; xi = np.rint(x)
        worst = max(worst, np.abs(x - xi).max())
        mi = sp.csr_matrix((xi.astype(np.int64), (c.row, c.col)), shape=(n, n)); mi.eliminate_zeros()
        if mi.nnz: out[z] = mi
    print('integerize', name, 'denominator', den, 'max distance to an integer', worst, 'shifts', len(out), flush=True)
    assert worst < 1e-3
    return out

K = Sy.K; d0, d1 = K.ud[:, 0], K.ud[:, 1]
Kst = to_real_space(K.uI, K.uJ, K.ud, Sy.Kv)
G1 = to_real_space(K.uI, K.uJ, K.ud, Sy.Kv*d0); G2 = to_real_space(K.uI, K.uJ, K.ud, Sy.Kv*d1)
Fst = to_real_space(K.uI, K.uJ, K.ud, -Sy.Kv*(d0*d0 + d1*d1))
K12 = to_real_space(K.uI, K.uJ, K.ud, -Sy.Kv*d0*d1); K1122 = to_real_space(K.uI, K.uJ, K.ud, Sy.Kv*d0*d0*d1*d1)
V = Sy.V
V1 = to_real_space(V.uI, V.uJ, V.ud, -1j*Sy.Vt(1)); dV2 = to_real_space(V.uI, V.uJ, V.ud, 1j*V.ud[:, 1]*Sy.Vt(2))
U2 = to_real_space(Sy.U.uI, Sy.U.uJ, Sy.U.ud, Sy.Ut(2))
D0 = combo(V1, K12)
A0 = combo(combo(U2, dV2, -1.0, 4.0), K1122)
Asrc = combo(combo(A0, adj(A0), 0.5, 0.5), combo(conv(G2, conv(D0, G1)), conv(G1, conv(D0, G2)), 1.0, -1.0), 1.0, -2*lam)
Ki = integerize(Kst, kd, "K'"); Fi = integerize(Fst, fd, 'F'); Ai = integerize(Asrc, ad, 'A')
zero = (0, 0, 0, 0)

# ---- my own orbit representatives (same construction as t09_trial.py)
def act_reflect(t, a):
    r, mu = blk.ALL_TYPES[t]; r2 = list(r); r2[a] = -r2[a]
    if mu == a: r2[a] -= 1
    return blk.ALL_INDEX[(blk.split(tuple(r2))[1], mu)]
def act_swap(t):
    r, mu = blk.ALL_TYPES[t]
    return blk.ALL_INDEX[((r[0], r[1], r[3], r[2]), {0: 0, 1: 1, 2: 3, 3: 2}[mu])]
parent = list(range(n))
def find(x):
    while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
    return x
for t in range(n):
    for img in [act_reflect(t, a) for a in range(4)] + [act_swap(t)]:
        ra, rb = find(t), find(img)
        if ra != rb: parent[max(ra, rb)] = min(ra, rb)
orb = {}
for t in range(n): orb.setdefault(find(t), []).append(t)
reps = sorted((min(o), len(o)) for o in orb.values())
assert len(reps) == 40

def region(r): return sorted(z for z in itertools.product(range(-r, r+1), repeat=4) if sum(map(abs, z)) <= r)
def operator(k, rows, cols):
    loc = {z: i for i, z in enumerate(cols)}; out = None
    for z, m in k.items():
        pr, pc = [], []
        for i, x in enumerate(rows):
            y = tuple(u+v for u, v in zip(x, z))
            if y in loc: pr.append(i); pc.append(loc[y])
        if pr:
            sh = sp.csr_matrix((np.ones(len(pr), dtype=np.int64), (pr, pc)), shape=(len(rows), len(cols)))
            t = sp.kron(sh, m, format='csr')
            out = t if out is None else out + t
    return out
def getrhs(rows, field, ids):
    v = np.zeros((len(rows)*n, len(ids)), dtype=np.int64)
    for i, z in enumerate(rows):
        a = field.get(tuple(-x for x in z))
        if a is not None: v[i*n:i*n+n] = a[:, ids].toarray()
    return v
# ---- the submission's proposal iteration (archive fey_inttrial.py, copied)
def nearest(v, d): return (v + d//2)//d
def quant(m, den):
    out = {}
    for z, v in m.items():
        vals = np.array([nearest(int(x)*S28, den) for x in v.data], dtype=np.int64)
        out[z] = sp.csr_matrix((vals, v.indices, v.indptr), shape=v.shape)
    return out
def norms(v):
    maxima = np.max(np.abs(v), axis=0)
    sh = np.array([max(0, int(q).bit_length()-19) for q in maxima], dtype=np.int64)
    w = v >> sh
    small = np.einsum('ij,ij->j', w, w)
    return [int(a) << (2*int(s)) for a, s in zip(small, sh)]
def coeff(x, y, cap):
    return np.array([min(W*cap, nearest(W*a, b)) if b else 0 for a, b in zip(x, y)], dtype=np.int64)
def solve(Kp, E, k, T, Vv):
    a = np.zeros_like(T); d = np.zeros_like(T)
    for _ in range(100):
        r = T - nearest(Kp @ a, k); d = nearest(9*r + 40*d, 50); a += d
    r = Vv - nearest(E @ a, k); ET = E.T.tocsr(); s = nearest(ET @ r, k); p = s.copy(); g = norms(s)
    for _ in range(130):
        t = nearest(E @ p, k); al = coeff(g, norms(t), 1000)
        assert int(np.max(np.abs(p)))*int(np.max(al)) < 2**62 and int(np.max(np.abs(t)))*int(np.max(al)) < 2**62
        a += nearest(p*al, W); r -= nearest(t*al, W)
        s = nearest(ET @ r, k); g2 = norms(s); be = coeff(g2, g, 16)
        p = s + nearest(p*be, W); g = g2
    return nearest(a, S28//D)

t0 = time.time()
P = region(5); X6 = region(6)
extS = sorted({tuple(u-v for u, v in zip(x, z)) for x in P for z in Ki} | {tuple(-u for u in z) for z in Ai})
B = operator(Ki, P, P); E = operator(Ki, extS, P); KT = operator(Ki, X6, P)
fields = [quant(Fi, fd), {zero: S28*sp.identity(n, format='csr', dtype=np.int64)}, quant(Ai, ad)]
srcs = [Fi, {zero: sp.identity(n, format='csr', dtype=np.int64)}, Ai]
pidx = {x: i for i, x in enumerate(X6)}
patchAt = np.array([pidx[x] for x in P])
print('patch', len(P), 'exterior set of the iteration', len(extS), 'radius-6 cells', len(X6), 'build secs', round(time.time()-t0, 1), flush=True)
tot = [0, 0, 0, 0, 0, 0]
totNI = 0
def wdot(x, y, w):
    return [int(wj)*int(sum(int(a)*int(b) for a, b in zip(x[:, j].tolist(), y[:, j].tolist()))) for j, wj in enumerate(w)]
for b in range(0, 40, 4):
    ids = [j for j, w in reps[b:b+4]]; wts = [w for j, w in reps[b:b+4]]
    source = np.concatenate([getrhs(extS, m, ids) for m in fields], axis=1)
    tar = np.concatenate([getrhs(P, m, ids) for m in fields], axis=1)
    a = solve(B, E, kd, tar, source)
    assert int(np.abs(a).max()) < 2**26
    prod = KT @ a
    bf, bi, ba = np.hsplit(prod, 3)
    sf, si, sa = [getrhs(X6, w_, ids) for w_ in srcs]
    ei = kd*D*si - bi; ef = 4194304*sf - 9*bf
    assert int(np.abs(ba).max())*31640625 + int(np.abs(sa).max())*65536 < 2**63
    ea = 65536*sa - 31640625*ba
    ext = np.zeros((len(X6)*n, 12), dtype=np.int64)
    rows = (patchAt[:, None]*n + np.arange(n)[None, :]).ravel()
    ext[rows] = a
    af, ai, aa = np.hsplit(ext, 3)
    for q, (x, y) in enumerate([(af, af), (ef, ef), (ei, ei), (ea, ea), (ai, sa), (aa, ei)]):
        tot[q] += sum(wdot(x, y, wts))
    totNI += sum(wdot(ai, ai, wts))
    print('batch', b, 'secs', round(time.time()-t0, 1), flush=True)
target = [409335077716706, 9685468335266927882, 566000668651166044, 256796938659885393399050645776,
          -51142926819832632136, -61108956282276]
print('totals  ', tot)
print('targets ', target)
print('EXACT MATCH:', tot == target)
print('N_I numerator at denominator 2^48:', totNI, ' match with 3883201468120672 (L898):', totNI == 3883201468120672)
