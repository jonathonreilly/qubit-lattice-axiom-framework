"""Row 2030 test A: finite-torus G''(0) from row 1868 formula (1), by direct quaternion arithmetic.

Independent data path. It does NOT use formula (8), tree gauge, raw rows or any
phase rule. It uses:
  * right exponential frames U e^x on ALL fine links (orthonormal, x imaginary quaternion);
  * the Wilson action A = sum_P (1 - Re U_P);
  * the normalized coarse row F_c = log(unit(M_c) V_c^{-1}), M_c the weighted path mean;
  * the multiplier from least squares dA = Q^T lambda;
  * the root-fixed fine gauge derivative D;
  * G = 1/2 log|det S| - log det(D^T D), S = [[H + D D^T, Q^T], [Q, 0]], H = Hess(A - lambda.F).
Torus (6,3,3,3), fine background exp(t a(x0) T) on axis-1 links, a = (5,3,-3,-5,-3,3), T = i.
G is even in t (global conjugation), so G(t) = G0 + g2 t^2/2 + O(t^4); g2 is fitted.
Float arithmetic: a corroboration, not a proof step.
Run: python3 -I testA_formula1.py   (adds the user site-packages path for NumPy).
"""
import sys
sys.path.append('/Users/jonreilly/Library/Python/3.13/lib/python/site-packages')
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
import itertools as it
from math import factorial
import numpy as np

PER = (6, 3, 3, 3)
DIM = 4
AVAL = (5, 3, -3, -5, -3, 3)
SITES = list(it.product(*(range(L) for L in PER)))
SIDX = {x: i for i, x in enumerate(SITES)}
NL = len(SITES) * DIM          # links
N = 3 * NL                     # real coordinates
ROOTS = [(0, 0, 0, 0), (3, 0, 0, 0)]


def shift(x, j, s):
    y = list(x); y[j] = (y[j] + s) % PER[j]; return tuple(y)


def link(x, j):
    return SIDX[x] * DIM + j


# ---------- quaternion helpers (w, x, y, z) ----------
def qmul(a, b):
    a0, a1, a2, a3 = np.moveaxis(a, -1, 0)
    b0, b1, b2, b3 = np.moveaxis(b, -1, 0)
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3,
                     a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1,
                     a0*b3 + a1*b2 - a2*b1 + a3*b0], axis=-1)


def qconj(a):
    return a * np.array([1, -1, -1, -1])


def qexp_T(theta):
    return np.array([np.cos(theta), np.sin(theta), 0.0, 0.0])


def rot(q):
    """Rotation matrix of Ad_q on imaginary quaternions (columns = images of i,j,k)."""
    w, x, y, z = q
    return np.array([[1-2*(y*y+z*z), 2*(x*y-w*z), 2*(x*z+w*y)],
                     [2*(x*y+w*z), 1-2*(x*x+z*z), 2*(y*z-w*x)],
                     [2*(x*z-w*y), 2*(y*z+w*x), 1-2*(x*x+y*y)]])


def imag_mul(a, b):
    """Quaternion product of imaginary 3-vectors a, b (broadcast): (-a.b, a x b)."""
    return np.concatenate([-(a*b).sum(-1, keepdims=True), np.cross(a, b)], axis=-1)


# ---------- paths ----------
def walk(x, word):
    occ = []
    for st in word:
        j, s = abs(st) - 1, (1 if st > 0 else -1)
        if s > 0:
            occ.append((link(x, j), 1)); x = shift(x, j, 1)
        else:
            x = shift(x, j, -1); occ.append((link(x, j), -1))
    return occ, x


PLAQ = []
for x in SITES:
    for mu, nu in it.combinations(range(1, DIM+1), 2):
        occ, end = walk(x, (mu, nu, -mu, -nu))
        assert end == x
        PLAQ.append(occ)

DEN = 3**DIM * factorial(DIM)
ROWS = []   # (cell, mu, [(weight, occ)])
for c, R in enumerate(ROOTS):
    for mu in range(DIM):
        paths = []
        for r in it.product((-1, 0, 1), repeat=DIM):
            steps = [(k+1)*s for k, s in enumerate(r) if s]
            w = factorial(DIM) // factorial(len(steps))
            for out in it.permutations(steps):
                word = out + (mu+1,)*3 + tuple(-s for s in reversed(out))
                occ, end = walk(R, word)
                assert end == shift(R, mu, 3) or PER[mu] == 3 and end == R
                paths.append((w / DEN, occ))
        assert abs(sum(w for w, _ in paths) - 1) < 1e-15
        ROWS.append((c, mu, paths))


def background(t):
    U = np.zeros((NL, 4)); U[:, 0] = 1.0
    for x in SITES:
        U[link(x, 1)] = qexp_T(t * AVAL[x[0]])
    return U


def path_jets(U, occ):
    """Return P, E (n_occ,3,3): dP/dx_{o,alpha} = E[o][:,alpha] * P (left-inserted generators)."""
    g = [U[e] if s > 0 else qconj(U[e]) for e, s in occ]
    pre = [np.array([1.0, 0, 0, 0])]
    for q in g:
        pre.append(qmul(pre[-1], q))
    E = np.empty((len(occ), 3, 3))
    for o, (e, s) in enumerate(occ):
        E[o] = rot(pre[o+1]) if s > 0 else -rot(pre[o])
    return pre[-1], E


def accumulate(U, occ, weight, functional, H, grad4=None):
    """Add weight * functional(second derivative of path) to H (N x N).
    functional: 4-vector f; value = f . quaternion.  Returns dP as (4, N) sparse dict if grad4."""
    P, E = path_jets(U, occ)
    n = len(occ)
    idx = np.array([3*e for e, _ in occ])
    # first derivatives: E[o][:,a] * P
    Ev = np.transpose(E, (0, 2, 1))                    # (n, alpha, 3)
    dq = qmul(np.concatenate([np.zeros((n, 3, 1)), Ev], -1), P)   # (n,3,4)
    # pair terms o < o'
    for o in range(n):
        for o2 in range(o+1, n):
            prod = imag_mul(Ev[o][:, None, :], Ev[o2][None, :, :])   # (3,3,4)
            val = qmul(prod, P) @ functional * weight                 # (3,3)
            r = idx[o] + np.arange(3); c = idx[o2] + np.arange(3)
            H[np.ix_(r, c)] += val
            H[np.ix_(c, r)] += val.T
        r = idx[o] + np.arange(3)
        H[np.ix_(r, r)] += -np.eye(3) * (P @ functional) * weight
    return P, dq, idx


def build(t, want_parts=False):
    U = background(t)
    # Wilson action: value -Re(.)
    fW = np.array([-1.0, 0, 0, 0])
    HA = np.zeros((N, N))
    gA = np.zeros(N)
    for occ in PLAQ:
        P, dq, idx = accumulate(U, occ, 1.0, fW, HA)
        for o in range(len(occ)):
            gA[idx[o]:idx[o]+3] += dq[o] @ fW
    # rows: raw mean M_c, its first derivative dM (4, N)
    Ms, dMs = [], []
    for c, mu, paths in ROWS:
        M = np.zeros(4); dM = np.zeros((4, N))
        for w, occ in paths:
            P, E = path_jets(U, occ)
            M += w * P
            Ev = np.transpose(E, (0, 2, 1))
            dq = qmul(np.concatenate([np.zeros((len(occ), 3, 1)), Ev], -1), P)
            for o, (e, s) in enumerate(occ):
                dM[:, 3*e:3*e+3] += w * dq[o].T
        Ms.append(M); dMs.append(dM)
    nr = len(ROWS)
    Q = np.zeros((3*nr, N))
    Vinv, r0s = [], []
    for c in range(nr):
        M = Ms[c]; r0 = np.linalg.norm(M); V = M / r0
        vi = qconj(V); Vinv.append(vi); r0s.append(r0)
        eps = qmul(np.moveaxis(dMs[c], 0, -1), vi)          # (N,4) = dM V^{-1}
        Q[3*c:3*c+3] = eps[:, 1:].T / r0
    lam, res, *_ = np.linalg.lstsq(Q.T, gA, rcond=None)
    resid = np.linalg.norm(Q.T @ lam - gA)
    # Lagrangian Hessian: HA - sum_c lam_c . Hess F_c
    HF = np.zeros((N, N))
    for c, (cc, mu, paths) in enumerate(ROWS):
        lc = lam[3*c:3*c+3]
        # functional on quaternions: q -> lc . Im(q V^{-1}) / r0
        f = np.zeros(4)
        for k in range(4):
            e4 = np.zeros(4); e4[k] = 1
            f[k] = lc @ qmul(e4, Vinv[c])[1:] / r0s[c]
        for w, occ in paths:
            accumulate(U, occ, w, f, HF)
        # phi'' term: lambda.phi''[d1,d2] = -(Re e1 (lam.Im e2) + Re e2 (lam.Im e1))/r0^2
        eps = qmul(np.moveaxis(dMs[c], 0, -1), Vinv[c])
        a = eps[:, 0]; b = eps[:, 1:] @ lc
        HF += -(np.outer(a, b) + np.outer(b, a)) / r0s[c]**2
    H = HA - HF
    # gauge derivative, root-fixed
    nonroot = [x for x in SITES if x not in ROOTS]
    gidx = {x: i for i, x in enumerate(nonroot)}
    D = np.zeros((N, 3*len(nonroot)))
    for x in SITES:
        for j in range(DIM):
            e = link(x, j); y = shift(x, j, 1)
            if x in gidx:
                D[3*e:3*e+3, 3*gidx[x]:3*gidx[x]+3] += rot(qconj(U[e]))
            if y in gidx:
                D[3*e:3*e+3, 3*gidx[y]:3*gidx[y]+3] -= np.eye(3)
    return H, Q, D, resid


def G_parts(t):
    H, Q, D, resid = build(t)
    out = {}
    for name, comps in (('neutral', [0]), ('charged', [1, 2]), ('full', [0, 1, 2])):
        ci = np.array([3*e + a for e in range(NL) for a in comps])
        gi = np.array([3*g + a for g in range(D.shape[1]//3) for a in comps])
        ri = np.array([3*c + a for c in range(Q.shape[0]//3) for a in comps])
        Hs = H[np.ix_(ci, ci)]; Ds = D[np.ix_(ci, gi)]; Qs = Q[np.ix_(ri, ci)]
        S = np.block([[Hs + Ds @ Ds.T, Qs.T], [Qs, np.zeros((len(ri), len(ri)))]])
        s1, l1 = np.linalg.slogdet(S)
        s2, l2 = np.linalg.slogdet(Ds.T @ Ds)
        assert s2 > 0
        out[name] = 0.5*l1 - l2
    # sanity: block structure at a Cartan background
    cn = np.array([3*e for e in range(NL)]); cc = np.array([3*e + a for e in range(NL) for a in (1, 2)])
    mix = np.abs(H[np.ix_(cn, cc)]).max()
    return out, resid, mix


if __name__ == '__main__':
    ts = [float(x) for x in sys.argv[1:]] or [0.0, 0.002, 0.004, 0.006, 0.008]
    vals = []
    for t in ts:
        g, resid, mix = G_parts(t)
        vals.append(g)
        print(f"t={t}: G={g}  |Q^T lam - dA|={resid:.3e}  neutral-charged Hessian mixing={mix:.2e}", flush=True)
    divisor = 2 * 4 * 11**2
    T2 = np.array([t*t for t in ts[1:]])
    for name in ('neutral', 'charged', 'full'):
        y = np.array([v[name] - vals[0][name] for v in vals[1:]])
        A = np.stack([T2/2, T2**2, T2**3], 1)
        coef = np.linalg.lstsq(A, y, rcond=None)[0]
        A2 = np.stack([T2/2, T2**2], 1)
        coef2 = np.linalg.lstsq(A2, y, rcond=None)[0]
        A4 = np.stack([T2/2, T2**2, T2**3, T2**4], 1)[:, :min(4, len(T2))]
        coef4 = np.linalg.lstsq(A4, y, rcond=None)[0]
        print(f"{name}: G''(0) = {coef[0]:.10f} (2-term fit {coef2[0]:.10f}, 4-term fit {coef4[0]:.10f}); "
              f"decrement contribution -G''/968 = {-coef[0]/divisor:.12f} (4-term {-coef4[0]/divisor:.12f})")
