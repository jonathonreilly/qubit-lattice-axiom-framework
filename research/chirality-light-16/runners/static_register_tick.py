"""Checks for part w2-static: the one-body tick u_X = exp(-i eps T_X) K_1 K_2 K_3 W_1 W_2 W_3 at frozen registers.
(1) Finite group: characters of the even diagonal sign group on Sym^2(S) and S x S*. Exact integers.
(2) Low-momentum expansion of the translation-invariant factor: identity at p = 0, slope 2 sin(KAP eps), no linear chirality mixing.
(3) Lowest quasi-energies at random registers, small Clifford model (X on S^3, 4 flavours). Floating point, a guide only.
Controls: no pairing (the mirror must become light); mixing angle not tuned (a linear mixing must appear).
Parameters: kinetic angle KAP*eps, mixing angle LAM*eps, pairing angle M*eps."""
AUDIT_TIMEOUT_SEC = 300
import os, sys, time
for v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'): os.environ.setdefault(v, '1')
from itertools import combinations
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
bad = []
def check(name, ok): print(('PASS ' if ok else 'FAIL ') + name); bad.extend([] if ok else [name])

# (1) weights of S: even number of minus signs among five; Gamma_a products act on Lambda^k by subset sign characters.
# A diagonal det-one sign matrix D_B (|B| even) acts on e_A by (-1)^{|A n B|}. The character of A is trivial iff A is empty or full.
full = (1 << 10) - 1; Bs = [b for b in range(1 << 10) if bin(b).count('1') % 2 == 0]
triv = lambda k: sum(all(bin(sum(1 << i for i in A) & b).count('1') % 2 == 0 for b in Bs) for A in combinations(range(10), k))
t = {k: triv(k) for k in (0, 1, 2, 4, 5)}
check('no invariant in Sym^2(S) = L1 + (L5)_+ for the finite group: %s' % {k: t[k] for k in (1, 5)}, t[1] == t[5] == 0)
check('S irreducible: one invariant in S x S* = L0 + L2 + L4: %s' % {k: t[k] for k in (0, 2, 4)}, (t[0], t[2], t[4]) == (1, 0, 0))

s0 = np.eye(2); S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1])]
KAP, LAM, M0 = .5, 2., 2.
rot = lambda B, th: np.cos(th) * np.eye(len(B)) + 1j * np.sin(th) * B       # exp(i th B), B^2 = 1
al = [S[1], S[2], S[0]]                                                      # alpha_i anticommutes with sigma_i
def angles(eps, tuned=True):
    c = LAM * eps / 2; a = .5 * np.arcsin(.5 * np.sin(2 * c)) if tuned else .4 * c # 2(a+b) = LAM eps
    return a, c - a
def factors(p, eps, tuned=True):
    g = np.kron(S[2], s0); a, b = angles(eps, tuned); out = []
    for i in range(3):
        B = lambda q: np.kron(S[2], al[i] * np.cos(q) + S[i] * np.sin(q))
        out.append(rot(B(p[i]), KAP * eps / 2) @ rot(B(-p[i]), -KAP * eps) @ rot(B(p[i]), KAP * eps / 2))
    for i in range(3):
        C = lambda q: np.kron(S[0] * np.cos(q) + S[1] * np.sin(q), s0)
        out.append(rot(C(p[i]), a) @ rot(C(-p[i]), b) @ rot(C(0), -LAM * eps) @ rot(C(-p[i]), b) @ rot(C(p[i]), a))
    return out
def u0(p, eps, tuned=True): return np.linalg.multi_dot(factors(p, eps, tuned))
for eps in (.4, .1):
    z = np.zeros(3); h = 1e-4
    lin = lambda tu: [(u0(h * e, eps, tu) - u0(-h * e, eps, tu)) / (2 * h) for e in np.eye(3)]
    want = [2j * np.sin(KAP * eps) * np.kron(S[2], S[i]) for i in range(3)]
    check('eps=%.1f u_0(0)=1 (%.0e), linear term 2i sin(KAP eps) gamma sigma.p (%.0e)' % (eps, np.abs(u0(z, eps) - np.eye(4)).max(),
          max(np.abs(x - y).max() for x, y in zip(lin(True), want))), np.abs(u0(z, eps) - np.eye(4)).max() < 1e-13 and
          max(np.abs(x - y).max() for x, y in zip(lin(True), want)) < 1e-6)
    c = max(np.abs(x - y).max() for x, y in zip(lin(False), want)); check('  control, untuned angle: linear mixing %.1e' % c, c > 1e-4)

# (3) flavour space C^4, N(X) = [[0,q],[q^T,0]], X on S^3: symmetric, N(X)^+ N(Y) + N(Y)^+ N(X) = 2 X.Y
qs = [np.eye(2, dtype=complex)] + [1j * s for s in S]
Nb = [np.block([[np.zeros((2, 2)), q], [q.T, np.zeros((2, 2))]]) for q in qs]
check('Clifford map of the small model', all(np.allclose(A, A.T) for A in Nb) and all(np.allclose(A.conj().T @ B + B.conj().T @ A, 2 * (i == j) * np.eye(4))
      for i, A in enumerate(Nb) for j, B in enumerate(Nb)))
def field(n, K, rng):                                                         # normalized multilinear interpolation of random corners
    X = rng.normal(size=(n, n, n, 4)); X /= np.linalg.norm(X, axis=-1, keepdims=True); Y = X
    for ax in range(3):
        Y = np.moveaxis(Y, ax, 0); w = (np.arange(K) / K); Z = np.roll(Y, -1, 0); r = np.empty((n * K,) + Y.shape[1:])
        for k in range(K): r[k::K] = (1 - w[k]) * Y + w[k] * Z
        Y = np.moveaxis(r, 0, ax)
    nm = np.linalg.norm(Y, axis=-1, keepdims=True); return Y / nm, nm.min()
def tick(N, eps, X, M=M0):                                                    # layout: (nambu, y1,y2,y3, chirality*spin, flavour)
    k = np.pi * (2 * np.arange(N) + 1) / N; F = np.empty((2, N, N, N, 4, 4), complex)
    for i in range(N):
        for j in range(N):
            for l in range(N): F[0, i, j, l] = u0((k[i], k[j], k[l]), eps)
    F[1] = F[0][::-1, ::-1, ::-1].conj()                                      # holes: conj u(-p)
    ph = np.exp(1j * np.pi * np.arange(N) / N); ph = ph[:, None, None] * ph[None, :, None] * ph[None, None, :]
    J = 1j * S[1]; NX = np.einsum('xyza,aij->xyzij', X, np.array(Nb))
    def app(v, dag=False):
        v = v.reshape(2, N, N, N, 4, 4)
        def free(v):
            w = np.fft.fftn(v / ph[None, ..., None, None], axes=(1, 2, 3))
            w = np.einsum('nxyzba,nxyzbf->nxyzaf', F.conj(), w) if dag else np.einsum('nxyzab,nxyzbf->nxyzaf', F, w)
            return np.fft.ifftn(w, axes=(1, 2, 3)) * ph[None, ..., None, None]
        def mass(v):                                                          # exp(-+ i eps M T), T^2 = 1 on rho (components 2,3)
            w = v.copy(); P, H = v[0, ..., 2:, :], v[1, ..., 2:, :]           # T: hole -> particle D = J x N^+, particle -> hole D^+
            c, s = np.cos(eps * M), -1j * np.sin(eps * M) * (-1 if dag else 1)
            DH = np.einsum('ab,xyzbf,xyzgf->xyzag', J, H, NX.conj().swapaxes(-1, -2)); DP = np.einsum('ab,xyzbf,xyzgf->xyzag', J.T, P, NX)
            w[0, ..., 2:, :] = c * P + s * DH; w[1, ..., 2:, :] = c * H + s * DP; return w
        return (free(mass(v)) if dag else mass(free(v))).ravel()
    return app
def low(app, dim, k, rng):
    A = LinearOperator((dim, dim), matvec=lambda v: 2 * v - app(v) - app(v, True), dtype=complex)
    return np.sqrt(np.abs(np.sort(eigsh(A, k=k, which='SA', tol=1e-6, v0=rng.normal(size=dim) + 0j, ncv=2 * k + 20, return_eigenvectors=False))))
rng = np.random.default_rng(7); eps = .2; N = 8; dim = 128 // 4 * N ** 3; quick = '--quick' in sys.argv
v = rng.normal(size=dim) + 1j * rng.normal(size=dim)
X, mn = field(2, 4, rng); app = tick(N, eps, X)
check('unitary: |u^+ u v - v| = %.0e' % np.linalg.norm(app(app(v), True) - v), np.linalg.norm(app(app(v), True) - v) < 1e-9)
v0 = 2 * np.sin(KAP * eps) / eps
shell = [np.linalg.norm(np.array(m) * np.pi / N) for m in ((1, 1, 1), (3, 1, 1))]
print('quasi-energies |theta|/eps, N = %d; free light Weyl %.3f |p|: first shell %.3f (128 levels), second %.3f' % (N, v0, v0 * shell[0], v0 * shell[1]))
def uniform(p, M):                                                            # one momentum, uniform X = e_0: 32 x 32 block
    P = np.kron(u0(p, eps), np.eye(4)); H = np.kron(u0(-np.array(p), eps).conj(), np.eye(4)); D = np.zeros((16, 16), complex)
    D[8:, 8:] = np.kron(1j * S[1], Nb[0].conj().T); T = np.block([[np.zeros((16, 16)), D], [D.conj().T, np.zeros((16, 16))]])
    R = np.diag([0.] * 8 + [1.] * 8 + [0.] * 8 + [1.] * 8)
    m = np.eye(32) + (np.cos(eps * M) - 1) * R - 1j * np.sin(eps * M) * T
    return np.abs(np.angle(np.linalg.eigvals(m @ np.block([[P, 0 * P], [0 * P, H]])))) / eps
grid = np.pi * (2 * np.arange(N) + 1) / N; ps = [(x, y, z) for x in grid for y in grid for z in grid]
e = np.sort(np.concatenate([uniform(p, M0) for p in ps])); print(' uniform X: levels 1..128 in [%.3f, %.3f], level 129 at %.3f' % (e[0], e[127], e[128]))
check('uniform X: 128 light levels in the first shell', e[128] > 1.4 * e[127] and abs(e[:128].mean() / (v0 * shell[0]) - 1) < .15)
e = np.sort(np.concatenate([uniform(p, 0.) for p in ps])); print(' control, no pairing: levels 1..256 in [%.3f, %.3f], level 257 at %.3f' % (e[0], e[255], e[256]))
check('control: without pairing the first shell is doubled (light mirror)', e[256] > 1.4 * e[255])
heavy = min(np.sort(uniform(p, M0))[16:].min() for p in ps); print(' uniform X: lowest heavy level %.3f' % heavy)
if not quick:
    for r in range(2):
        cfg, mn = field(2, 4, rng); t0 = time.time()
        e = 2 * np.arcsin(low(tick(N, eps, cfg), dim, 130, rng) / 2) / eps
        print(' random registers %d (K = 4, least norm before normalizing %.2f): levels 1..128 in [%.3f, %.3f], level 129 at %.3f   (%.0f s)' % (r, mn, e[0], e[127], e[128], time.time() - t0), flush=True)
        check('random registers %d: 128 light levels, then a gap' % r, e[128] > 1.2 * e[127])
print('FAILED: %s' % bad if bad else 'ALL PASS'); sys.exit(bool(bad))
