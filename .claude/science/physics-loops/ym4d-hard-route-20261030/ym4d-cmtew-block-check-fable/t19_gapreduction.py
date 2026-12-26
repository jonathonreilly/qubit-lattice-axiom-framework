"""Control 18: falsification test of the scalar reduction behind K' > I/14
(submission L758-L782).  For a real momentum k and a trial delta the
submission's sufficient conditions are
   81 delta h < 1,   1 + 81 d h (1 - 2 w delta) > delta m_*,
   d >= delta  or  (1 - w delta)^2 > (delta - d) m_*,
with h, m_* built from the high aliases (and D_m > delta for them).
If the reduction is right, the largest delta they certify at k can never
exceed the true smallest eigenvalue of K'(k).
Criterion (before the run): delta_cert(k) <= lambda_min(K'(k)) + 1e-9 at every
sampled k; and delta_cert(k) >= 1/14 everywhere (so the boxes can pass)."""
import itertools, numpy as np
w = 2/25
MS = [m for m in itertools.product((-1, 0, 1), repeat=4)]
def pieces(k):
    out = []
    for m in MS:
        th = (k + 2*np.pi*np.array(m))/3
        v = 2*np.sin(th/2); D = v @ v
        L = np.array([(-1)**abs(mi)*(1 + 2*np.cos(t))/9 for mi, t in zip(m, th)])
        out.append((m, v, D, L))
    return out
def Kalias(k):
    K = np.zeros((324, 324), dtype=complex); Q = np.zeros((4, 324), dtype=complex); r = np.zeros(324, dtype=complex)
    for a, (m, v, D, L) in enumerate(pieces(k)):
        K[4*a:4*a+4, 4*a:4*a+4] = D*np.eye(4)
        Q[:, 4*a:4*a+4] = np.diag(L) @ ((1 - w*D)*np.eye(4) + w*np.outer(v, v))
        r[4*a:4*a+4] = 1j*v/9
    return K + Q.conj().T @ Q - np.outer(r, r.conj())
def certified(k, delta):
    P = pieces(k)
    d = None; L0 = None; h = 0.0; chi = np.zeros(4)
    for (m, v, D, L) in P:
        if m == (0, 0, 0, 0):
            d = D; L0 = L; continue
        if D <= delta: return False
        h += 1/(81*(D - delta)); chi += L*L*(1 - w*D)**2/(D - delta)
    if not 81*delta*h < 1: return False
    if np.any(np.abs(L0) < 1e-14): return False
    mstar = np.max((1 + chi)/(L0*L0))
    if not 1 + 81*d*h*(1 - 2*w*delta) > delta*mstar: return False
    return d >= delta or (1 - w*delta)**2 > (delta - d)*mstar
def dcert(k):
    lo, hi = 0.0, 20.0
    if not certified(k, 1e-9): return 0.0
    for _ in range(60):
        mid = (lo + hi)/2
        if certified(k, mid): lo = mid
        else: hi = mid
    return lo
rng = np.random.default_rng(19)
ks = [np.zeros(4), np.array([1e-3, 0, 0, 0]), np.array([0.3, 0.2, 0.1, 0.05]), np.full(4, np.pi), np.array([np.pi, 0, 0, 0])]
ks += [rng.uniform(-np.pi, np.pi, 4) for _ in range(1500)] + [0.3*rng.normal(size=4) for _ in range(500)]
worst = -1e9; mincert = 1e9; rows = []
for k in ks:
    lam = np.linalg.eigvalsh(Kalias(k))[0]; dc = dcert(k)
    worst = max(worst, dc - lam); mincert = min(mincert, dc)
    if len(rows) < 5: rows.append((np.round(k, 3), lam, dc))
for r in rows: print('k', r[0], 'lambda_min %.6f' % r[1], 'largest certified delta %.6f' % r[2])
print('samples', len(ks), ' max over samples of (certified delta - lambda_min) = %.3e (must be <= 0)' % worst)
print('smallest certified delta over samples = %.6f  (1/14 = %.6f)' % (mincert, 1/14))
