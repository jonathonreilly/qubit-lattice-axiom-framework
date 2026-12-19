"""F2: sheared-torus falsifiers for row 2298 section 2. GUIDE only."""
import itertools
import numpy as np
import mpmath as mp

rng = np.random.default_rng(2310)

# ---------- F2a: carry identity ----------
fails = 0
checks = 0
for n in range(1, 41):
    for x in range(n):
        for xi in range(n):
            d = lambda y: (y + xi) // n
            w = lambda y: 1 if y == n - 1 else 0
            lhs = d(x) + w((x + xi) % n)
            rhs = d((x + 1) % n) + w(x)
            checks += 1
            fails += lhs != rhs
print(f"F2a carry identity: {checks} cases, {fails} failures")

# ---------- quaternion helpers (w,x,y,z) ----------
def qmul(a, b):
    w1, x1, y1, z1 = np.moveaxis(a, -1, 0)
    w2, x2, y2, z2 = np.moveaxis(b, -1, 0)
    return np.stack([w1*w2 - x1*x2 - y1*y2 - z1*z2,
                     w1*x2 + x1*w2 + y1*z2 - z1*y2,
                     w1*y2 - x1*z2 + y1*w2 + z1*x2,
                     w1*z2 + x1*y2 - y1*x2 + z1*w2], axis=-1)

def qinv(a):
    return a * np.array([1, -1, -1, -1])

def qexp(v):
    th = np.linalg.norm(v, axis=-1, keepdims=True)
    s = np.where(th > 0, np.sin(th) / np.where(th > 0, th, 1), 1.0)
    return np.concatenate([np.cos(th), s * v], axis=-1)

def comm(a, b):
    return qmul(qmul(a, b), qmul(qinv(a), qinv(b)))

PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

def residual(h, z):
    """vector of 6x4 quaternion residuals [h_mu,h_nu] - z_mu,nu."""
    out = []
    for (m, nn) in PAIRS:
        c = comm(h[m], h[nn])
        out.append(c - np.array([z[(m, nn)], 0, 0, 0]))
    return np.concatenate(out)

def normal_rank(h, z, eps=1e-6, tol=1e-5):
    J = []
    for mu in range(4):
        for a in range(3):
            X = np.zeros(3); X[a] = eps
            hp = [q.copy() for q in h]; hm = [q.copy() for q in h]
            hp[mu] = qmul(qexp(X), h[mu]); hm[mu] = qmul(qexp(-X), h[mu])
            J.append((residual(hp, z) - residual(hm, z)) / (2 * eps))
    J = np.array(J)
    sv = np.linalg.svd(J, compute_uv=False)
    return int((sv > tol * sv[0]).sum()) if sv[0] > 1e-12 else 0, sv

def rand_unit_imag():
    v = rng.normal(size=3); return v / np.linalg.norm(v)

ranks = {}
for eta in itertools.product([0, 1], repeat=3):
    z = {p: 1 for p in PAIRS}
    for i in range(3):
        z[(0, i + 1)] = (-1) ** eta[i]
    rs = []
    for trial in range(5):
        if any(eta):
            a = rand_unit_imag(); b = rand_unit_imag(); b -= a * (a @ b); b /= np.linalg.norm(b)
            A = np.concatenate([[0], a]); Bq = np.concatenate([[0], b])
            h = [A]
            for i in range(3):
                sgn = rng.choice([-1, 1])
                h.append(sgn * Bq if eta[i] else np.array([sgn, 0, 0, 0.0]))
        else:
            nvec = rand_unit_imag()
            h = [qexp(rng.uniform(-3, 3) * nvec) for _ in range(4)]
        assert np.abs(residual(h, z)).max() < 1e-12
        rs.append(normal_rank(h, z)[0])
    ranks[eta] = rs
    print(f"F2b mask {eta}: normal ranks at 5 zero-set points {rs}")
hc = [np.array([rng.choice([-1, 1]), 0, 0, 0.0]) for _ in range(4)]
print("F2b central untwisted tuple rank:", normal_rank(hc, {p: 1 for p in PAIRS})[0])

# ---------- F2c: 2D exact power counting ----------
mp.mp.dps = 50
def logZ2d(V, beta, sign):
    beta = mp.mpf(beta)
    tot = mp.mpf(0)
    d = 1
    while True:
        term = (2 * mp.besseli(d, beta) * mp.e ** (-beta) / beta) ** V * (sign ** (d - 1))
        tot += term
        if d > 5 and abs(term) < mp.mpf(10) ** (-45) * abs(tot):
            break
        d += 1
    return float(mp.log(tot))

print("\nF2c 2D torus, V plaquettes: logZ+ + (3V-1)/2 log b ; logZ- + 3V/2 log b ; per-V")
for V in [4, 16, 64]:
    for beta in [1e2, 1e3, 1e4, 1e5]:
        lp = logZ2d(V, beta, 1) + (3 * V - 1) / 2 * np.log(beta)
        lm = logZ2d(V, beta, -1) + 3 * V / 2 * np.log(beta)
        print(f"  V={V:3d} beta={beta:8.0f}  {lp:+.5f} {lm:+.5f}   /V: {lp/V:+.5f} {lm/V:+.5f}")

# ---------- F2d: Monte Carlo of the four-holonomy integrals ----------
def haar(n):
    q = rng.normal(size=(n, 4)); return q / np.linalg.norm(q, axis=1, keepdims=True)

vs = np.array([2, 4, 8, 16, 32, 64], dtype=float)
zt = {p: 1 for p in PAIRS}; zt[(0, 1)] = -1   # one odd spatial index
acc_p = np.zeros(len(vs)); acc_t = np.zeros(len(vs)); acc_p2 = np.zeros(len(vs)); acc_t2 = np.zeros(len(vs))
N = 0
chunk = 400000
for it in range(100):
    h = [haar(chunk) for _ in range(4)]
    Qp = np.zeros(chunk); Qt = np.zeros(chunk)
    for (m, nn) in PAIRS:
        c = comm(h[m], h[nn])
        dp = np.sum((c - np.array([1, 0, 0, 0])) ** 2, axis=1)
        Qp += dp
        if zt[(m, nn)] == -1:
            Qt += np.sum((c + np.array([1, 0, 0, 0])) ** 2, axis=1)
        else:
            Qt += dp
    ep = np.exp(-np.outer(Qp, vs)); et = np.exp(-np.outer(Qt, vs))
    acc_p += ep.sum(0); acc_p2 += (ep ** 2).sum(0)
    acc_t += et.sum(0); acc_t2 += (et ** 2).sum(0)
    N += chunk
Jp = acc_p / N; Jt = acc_t / N
sp = np.sqrt(acc_p2 / N - Jp ** 2) / np.sqrt(N); st = np.sqrt(acc_t2 / N - Jt ** 2) / np.sqrt(N)
print(f"\nF2d Monte Carlo, N={N}")
for i, v in enumerate(vs):
    print(f"  v={v:4.0f}  J+ v^3={Jp[i]*v**3:.4e} (+-{sp[i]*v**3:.1e})  J+ v^3/log(2+v)={Jp[i]*v**3/np.log(2+v):.4e}"
          f"   Jz v^4.5={Jt[i]*v**4.5:.4e} (+-{st[i]*v**4.5:.1e})")
