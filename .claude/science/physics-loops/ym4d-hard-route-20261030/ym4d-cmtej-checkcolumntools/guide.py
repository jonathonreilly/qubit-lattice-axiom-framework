"""Row 2285 numerical GUIDE (counterexample search only; never a proof step).

G1  Birkhoff contraction of the Wilson column kernel exp(beta x.R y) on random
    finite subsets of S^3 with random one-site fields: worst observed ratio of
    log-ratio oscillation after/before one step, against tanh(beta).
G2  t-step four-point log cross ratio against 4 beta tanh(beta)^(t-1).
G3  Transverse vMF variance on S^3, I_2(k)/(k I_1(k)), times (1+k): look for
    a vanishing lower constant in (2) of row 2261.
G4  Secant/AM-GM TV bound: random likelihood ratios with max/min = R; TV
    against (sqrt R - 1)/(sqrt R + 1).
G5  Localization (row 2272, single-sheet analogue): conditional mean of a
    bounded central score with actual outside chain versus free Haar ends,
    against osc(j) * tanh(Delta_l / 2) (two messages; the two-sheet case has
    four messages and tanh(Delta_l)).
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.special import ive

rng = np.random.default_rng(2285)


def sphere(n, d=4):
    x = rng.standard_normal((n, d))
    return x / np.linalg.norm(x, axis=1, keepdims=True)


def rand_orth(d=4):
    q, r = np.linalg.qr(rng.standard_normal((d, d)))
    return q * np.sign(np.diag(r))


def osc(v):
    return v.max() - v.min()


def g1(beta, n=300, trials=40):
    worst = 0.0
    for _ in range(trials):
        X = sphere(n)
        Y = sphere(n)
        R = rand_orth()
        K = np.exp(beta * (X @ R @ Y.T))  # K[x, y]
        field = np.exp(rng.standard_normal(n) * 3 * beta)  # one-site tilt on x
        f = np.exp(rng.standard_normal(n) * rng.uniform(0.1, 5))
        g = np.exp(rng.standard_normal(n) * rng.uniform(0.1, 5))
        before = osc(np.log(f / g))
        Kf = (field * f) @ K
        Kg = (field * g) @ K
        after = osc(np.log(Kf / Kg))
        worst = max(worst, after / before)
    return worst


def g2(beta, t, n=200, trials=10):
    worst = 0.0
    for _ in range(trials):
        pts = [sphere(n) for _ in range(t + 1)]
        M = None
        for j in range(t):
            K = np.exp(beta * (pts[j] @ rand_orth() @ pts[j + 1].T))
            K *= np.exp(rng.standard_normal(n) * beta)[None, :]
            M = K if M is None else M @ K
            M /= M.max()
        L = np.log(M)
        # max over x,x',y,y' of L[x,y]+L[x',y']-L[x,y']-L[x',y]
        A = L[:, :, None] - L[:, None, :]  # A[x,y,y'] = L[x,y]-L[x,y']
        cr = (A.max(axis=0) - A.min(axis=0)).max()
        worst = max(worst, cr / (4 * beta * np.tanh(beta) ** (t - 1)))
    return worst


def g3():
    ks = np.concatenate([np.linspace(1e-6, 10, 200), np.logspace(1, 5, 200)])
    vals = ive(2, ks) / (ks * ive(1, ks)) * (1 + ks)
    return ks[np.argmin(vals)], vals.min(), vals[-1]


def g4(trials=20000):
    worst = 0.0
    for _ in range(trials):
        m = rng.integers(2, 8)
        R = np.exp(rng.uniform(0.01, 6))
        lam = np.exp(rng.uniform(0, np.log(R), m))
        lam[0], lam[1] = 1.0, R
        w = rng.dirichlet(np.ones(m))
        lam = lam / (w @ lam)  # mean one under Q
        tv = w @ np.maximum(lam - 1, 0)
        worst = max(worst, tv / ((np.sqrt(R) - 1) / (np.sqrt(R) + 1)))
    return worst


def g5(beta, ell, n=120, outside=6, trials=20):
    """Single sheet chain on discretized S^1 (unit vectors in R^2)."""
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False)
    P = np.stack([np.cos(ang), np.sin(ang)], 1)
    K = np.exp(beta * (P @ P.T))
    worst = 0.0
    q = np.tanh(beta)
    Dl = 4 * beta * q ** (ell - 1)
    for _ in range(trials):
        T = 2 * outside + 2 * ell + 2
        fields = np.exp(rng.standard_normal((T, n)) * 2 * beta)
        u = outside + ell  # central pair (u, u+1)
        j = rng.uniform(-1, 1, (n, n)) * beta  # bounded central score
        # actual: chain over all T sites, open ends
        fwd = np.ones(n)
        for s in range(u):
            fwd = (fwd * fields[s]) @ K
            fwd /= fwd.sum()
        bwd = np.ones(n)
        for s in range(T - 1, u + 1, -1):
            bwd = K @ (bwd * fields[s])
            bwd /= bwd.sum()
        joint = (fwd * fields[u])[:, None] * K * (fields[u + 1] * bwd)[None, :]
        m = (joint * j).sum() / joint.sum()
        # free ends at u-ell and u+1+ell (Haar, no field at the end site)
        fwd = np.ones(n)
        for s in range(u - ell, u):
            fwd = (fwd * (fields[s] if s > u - ell else 1.0)) @ K
            fwd /= fwd.sum()
        bwd = np.ones(n)
        for s in range(u + 1 + ell, u + 1, -1):
            bwd = K @ (bwd * (fields[s] if s < u + 1 + ell else 1.0))
            bwd /= bwd.sum()
        joint = (fwd * fields[u])[:, None] * K * (fields[u + 1] * bwd)[None, :]
        mh = (joint * j).sum() / joint.sum()
        bound = osc(j) * np.tanh(Dl / 2)
        worst = max(worst, abs(m - mh) / bound)
    return worst


if __name__ == "__main__":
    print("G1 one-step contraction / tanh(beta):")
    for b in [0.1, 0.5, 1.0, 2.0, 4.0]:
        w = g1(b); print(f"  beta={b}: worst ratio {w:.5f}  tanh {np.tanh(b):.5f}  ok={w <= np.tanh(b) + 1e-12}")
    print("G2 t-step cross ratio / (4 beta tanh^(t-1)):")
    for b, t in [(0.5, 1), (0.5, 3), (1.0, 2), (1.0, 4), (2.0, 3)]:
        print(f"  beta={b} t={t}: worst {g2(b, t):.5f} (<=1 expected)")
    k, v, vlast = g3()
    print(f"G3 min over k of (1+k) I2/(k I1) = {v:.5f} at k={k:.4g}; at k=1e5: {vlast:.5f}")
    print(f"G4 worst TV / secant-AMGM bound = {g4():.6f} (<=1 expected)")
    print("G5 |m - m_hat| / (osc j * tanh(Delta_l/2)):")
    for b, l in [(0.5, 1), (0.5, 2), (1.0, 2), (1.0, 4), (2.0, 3)]:
        print(f"  beta={b} ell={l}: worst {g5(b, l):.5f} (<=1 expected)")
