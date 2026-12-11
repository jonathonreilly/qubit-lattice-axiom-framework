"""Control 9: independent float rebuild of the two prices of the upper test.

Own operators (sys2, automatic differentiation), own trial columns: exact
Galerkin solutions of K' a = source column on the patch |x|_1 <= R, by
conjugate gradients.  Nothing is taken from the submission's archive.

For each link type j (orbit representatives under the 32 signed isometries
fixing axes 0,1 up to sign and swapping axes 2,3; orbits computed here):
   e_X = X_j - K' a_X   on the whole lattice (finite support),
   N = sum |a_F|^2,  E_X = sum |e_X|^2,  T = sum <A_j, a_I> + <a_A, e_I>.
Then (submission L811-L816, re-derived in section 5 of the check note):
   | Re <tr C' A> - T | <= 14 sqrt(E_A E_I),      |C' F| <= sqrt N + 14 sqrt E_F.
Criteria written before the run: (i) the float interval T +- 14 sqrt(E_A E_I)
contains my zone-quadrature value -0.60270 and overlaps the certified window;
(ii) (sqrt N + 14 sqrt E_F)^2/4 >= 0.3906 (my quadrature of |C'F|^2/4);
(iii) the resulting float upper endpoint for J is negative.
Second mode 'lsq': trial columns minimizing the whole-lattice residual
|X_j - K' a| over patch-supported a (LSQR); this is the natural choice for the
bound, whose error terms are residual norms.
usage: python3 t09_trial.py R [galerkin|lsq]
"""
import sys, time, itertools
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import cg, lsqr
import sys2, blk

R = int(sys.argv[1])
MODE = sys.argv[2] if len(sys.argv) > 2 else 'galerkin'
ALLCOLS = len(sys.argv) > 3 and sys.argv[3] == 'all'
lam = 3/128
S = sys2.System('full', 'c')
n = 324
mid = np.array([sys2.link_pos(r, mu) for (r, mu) in blk.ALL_TYPES])

def to_real_space(I, J, ud, vals):
    z = ud - (mid[J] - mid[I])
    zi = np.rint(z).astype(np.int64)
    assert np.abs(z - zi).max() < 1e-9
    assert np.abs(np.imag(vals)).max() < 1e-12, np.abs(np.imag(vals)).max()
    out = {}
    keys, inv = np.unique(zi, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    for a, key in enumerate(keys):
        sel = inv == a
        m = sp.csr_matrix((np.real(vals[sel]), (I[sel], J[sel])), shape=(n, n))
        m.eliminate_zeros()
        if m.nnz:
            out[tuple(int(c) for c in key)] = m
    return out

def combo(a, b, ca=1.0, cb=1.0):
    out = {}
    for z in set(a) | set(b):
        m = (ca*a[z] if z in a else 0) + (cb*b[z] if z in b else 0)
        m = sp.csr_matrix(m); m.eliminate_zeros()
        if m.nnz: out[z] = m
    return out
def conv(a, b):
    out = {}
    for x, A in a.items():
        for y, B in b.items():
            z = tuple(u+v for u, v in zip(x, y))
            m = A @ B
            out[z] = out[z] + m if z in out else m
    return out
def adj(a):
    return {tuple(-c for c in z): m.T.tocsr() for z, m in a.items()}
def bloch(a, k):
    M = np.zeros((n, n), dtype=complex)
    for z, m in a.items():
        c = m.tocoo()
        M[c.row, c.col] += c.data*np.exp(1j*((np.array(z) + mid[c.col] - mid[c.row]) @ k))
    return M

K = S.K; d0, d1 = K.ud[:, 0], K.ud[:, 1]
Kst = to_real_space(K.uI, K.uJ, K.ud, S.Kv)
G1 = to_real_space(K.uI, K.uJ, K.ud, S.Kv*d0)
G2 = to_real_space(K.uI, K.uJ, K.ud, S.Kv*d1)
Fst = to_real_space(K.uI, K.uJ, K.ud, -S.Kv*(d0*d0 + d1*d1))
K12 = to_real_space(K.uI, K.uJ, K.ud, -S.Kv*d0*d1)
K1122 = to_real_space(K.uI, K.uJ, K.ud, S.Kv*d0*d0*d1*d1)
V = S.V
V1 = to_real_space(V.uI, V.uJ, V.ud, -1j*S.Vt(1))
dV2 = to_real_space(V.uI, V.uJ, V.ud, 1j*V.ud[:, 1]*S.Vt(2))
U2 = to_real_space(S.U.uI, S.U.uJ, S.U.ud, S.Ut(2))
D0 = combo(V1, K12)
A0 = combo(combo(U2, dV2, -1.0, 4.0), K1122)
Ah = combo(A0, adj(A0), 0.5, 0.5)
Cst = combo(conv(G2, conv(D0, G1)), conv(G1, conv(D0, G2)), 1.0, -1.0)
Asrc = combo(Ah, Cst, 1.0, -2*lam)
print('shifts: K', len(Kst), 'F', len(Fst), 'D0', len(D0), 'A', len(Asrc),
      ' max |z|_1 of A:', max(sum(abs(c) for c in z) for z in Asrc), flush=True)
# consistency of the real-space source with the Bloch formula used in t05
k = np.random.default_rng(1).uniform(-np.pi, np.pi, 4)
K1b = S.Kmat(k, (0,)); K2b = S.Kmat(k, (1,)); D0b = -1j*S.Vcal(1, k) + S.Kmat(k, (0, 1))
A0b = -S.Ucal(2, k) + 4*S.Vcal(2, k, (1,)) + S.Kmat(k, (0, 0, 1, 1))
Ab = (A0b + A0b.conj().T)/2 + 2*lam*(K2b @ D0b @ K1b - K1b @ D0b @ K2b)
print('real-space A vs Bloch A at random k:', np.abs(bloch(Asrc, k) - (Ab + Ab.conj().T)/2).max(), flush=True)

# ---- orbits of link types
def act_reflect(t, a):
    r, mu = blk.ALL_TYPES[t]
    r2 = list(r); r2[a] = -r2[a]
    if mu == a:
        r2[a] -= 1
    x, rr = blk.split(tuple(r2))
    return blk.ALL_INDEX[(rr, mu)]
def act_swap(t):
    r, mu = blk.ALL_TYPES[t]
    r2 = (r[0], r[1], r[3], r[2]); mu2 = {0: 0, 1: 1, 2: 3, 3: 2}[mu]
    return blk.ALL_INDEX[(r2, mu2)]
parent = list(range(n))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
for t in range(n):
    for img in [act_reflect(t, a) for a in range(4)] + [act_swap(t)]:
        ra, rb = find(t), find(img)
        if ra != rb: parent[max(ra, rb)] = min(ra, rb)
orbits = {}
for t in range(n): orbits.setdefault(find(t), []).append(t)
reps = sorted((min(o), len(o)) for o in orbits.values())
print('orbits', len(reps), 'reps:size', ' '.join('%d:%d' % rw for rw in reps), flush=True)
if ALLCOLS:
    reps = [(j, 1) for j in range(n)]
    print('using all 324 columns with weight 1', flush=True)

# ---- patch operators
cells = [x for x in itertools.product(range(-R, R+1), repeat=4) if sum(abs(c) for c in x) <= R]
ext = [x for x in itertools.product(range(-R-1, R+2), repeat=4) if sum(abs(c) for c in x) == R+1]
cidx = {x: a for a, x in enumerate(cells)}; eidx = {x: a for a, x in enumerate(ext)}
def lift(st, rows, ridx, cols, cix):
    blocks = None
    for z, m in st.items():
        pr, pc = [], []
        for x in rows:
            y = tuple(u+v for u, v in zip(x, z))
            if y in cix:
                pr.append(ridx[x]); pc.append(cix[y])
        if pr:
            sh = sp.csr_matrix((np.ones(len(pr)), (pr, pc)), shape=(len(rows), len(cols)))
            t = sp.kron(sh, m, format='csr')
            blocks = t if blocks is None else blocks + t
    return blocks
t0 = time.time()
KPP = lift(Kst, cells, cidx, cells, cidx)
KEP = lift(Kst, ext, eidx, cells, cidx)
print('patch cells', len(cells), 'exterior', len(ext), 'unknowns', KPP.shape[0], 'nnz', KPP.nnz, 'build secs', round(time.time()-t0, 1), flush=True)
def column(st, j):
    """column j at the origin: entry at (cell x, type i) is st[-x][i, j]."""
    v = np.zeros(len(cells)*n)
    for z, m in st.items():
        x = tuple(-c for c in z)
        col = m[:, j].tocoo()
        if col.nnz:
            assert x in cidx, 'source leaves the patch'
            v[cidx[x]*n + col.row] += col.data
    return v
Ist = {(0, 0, 0, 0): sp.identity(n, format='csr')}
KFULL = sp.vstack([KPP, KEP], format='csr')
def solve(b):
    if MODE == 'lsq':
        bb = np.concatenate([b, np.zeros(KEP.shape[0])])
        if not np.any(bb):
            print('  zero source column met', flush=True)
            return np.zeros(KPP.shape[0])
        out = lsqr(KFULL, bb, atol=1e-13, btol=1e-13, conlim=1e12, iter_lim=20000)
        assert out[1] in (1, 2), (out[1], out[2], np.linalg.norm(bb))
        return out[0]
    a, info = cg(KPP, b, rtol=1e-12, atol=0.0, maxiter=4000)
    assert info == 0, info
    return a
tot = dict(N=0.0, NI=0.0, EF=0.0, EI=0.0, EA=0.0, T=0.0)
t0 = time.time()
for num, (j, w) in enumerate(reps):
    res = {}
    for name, st in (('I', Ist), ('F', Fst), ('A', Asrc)):
        b = column(st, j)
        if not np.any(b): print('  zero column: source', name, 'type', j, blk.ALL_TYPES[j], flush=True)
        a = solve(b)
        rin = b - KPP @ a
        eext = -(KEP @ a)
        res[name] = (a, rin, eext, b)
    aI, rI, eI, bI = res['I']; aF, rF, eF, bF = res['F']; aA, rA, eA, bA = res['A']
    tot['N'] += w*(aF @ aF); tot['NI'] += w*(aI @ aI)
    tot['EF'] += w*(rF @ rF + eF @ eF); tot['EI'] += w*(rI @ rI + eI @ eI); tot['EA'] += w*(rA @ rA + eA @ eA)
    tot['T'] += w*(bA @ aI + aA @ rI)
    if num % 8 == 0:
        print('  rep', num, 'type', j, 'weight', w, 'secs', round(time.time()-t0, 1), flush=True)
N, NI, EF, EI, EA, T = (tot[q] for q in ('N', 'NI', 'EF', 'EI', 'EA', 'T'))
err = 14*np.sqrt(EA*EI); quad = (np.sqrt(N) + 14*np.sqrt(EF))**2/4
cL = -318290781191359/1687500000000000
print('R =', R, 'mode', MODE)
print('own trial:  T = %.9f  N = %.9f  N_I = %.9f  E_F = %.6e  E_I = %.6e  E_A = %.6e' % (T, N, NI, EF, EI, EA))
print('submission: T = %.9f  N = %.9f  N_I = %.9f  E_F = %.6e  E_I = %.6e  E_A = %.6e' % (
    -838409094408605067181849/1391569403904000000000000, 204667538858353/140737488355328, 3883201468120672/2**48,
    4842734167633463941/4453022092492800000000, 141500167162791511/27487790694400000000,
    16049808666242837087440665361/6879707136000000000000000000000000))
print('trace price: Re<tr C\'A> in [%.6f, %.6f]  (half-width %.3e)' % (T-err, T+err, err))
print('quadratic price: |C\'F|^2/4 <= %.6f   (lower trial value N/4 = %.6f)' % (quad, N/4))
print('float upper endpoint for J_ell: %.6f ; for J_perp: %.6f ; for J: %.6f' % (
    T + err + quad + cL, T + err + quad + cL - 77/20736, T + err + quad + cL - 77/20736 - 0.246671))
