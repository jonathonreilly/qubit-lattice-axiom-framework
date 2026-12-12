"""Per-sector checks R4, R5, R6 (row 2318). GUIDE (floating point).

Projects the brute-force full-link Hessian (brute.Slab) onto sector (p, q=+2) and compares with
my analytic background-Feynman-gauge block (note section 2):
  y_s : K_D(E) + 2(cos E - 1),  y_j (j != s): K_D(E),  z (midpoints): K_N(E) + 2(cos E - 1),
  mixed row on y_s(t): i(d_{t+1}-d_t) z_{t+1/2} + i(d_t-d_{t-1}) z_{t-1/2},
  K_X(E) = L_X + u_perp + diag(d_{t_X}^2), d_t = 2 sin((k + q t E)/2), E = theta/h.
"""
import sys
import numpy as np
import brute
import formula

eps = np.array([1.0, 1j, 0.0]) / np.sqrt(2)  # q = +2 eigenvector of ad H in the T basis


def analytic_block(h, p, theta, q=2.0):
    E = theta / h
    k = p[0]
    uperp = sum(4 * np.sin(p[i] / 2) ** 2 for i in (1, 2))
    d = lambda t: 2 * np.sin((k + q * t * E) / 2)
    m = h - 1
    LD = 2 * np.eye(m) - np.eye(m, k=1) - np.eye(m, k=-1)
    LN = 2 * np.eye(h) - np.eye(h, k=1) - np.eye(h, k=-1)
    LN[0, 0] = LN[-1, -1] = 1.0
    KD = LD + uperp * np.eye(m) + np.diag([d(t) ** 2 for t in range(1, h)])
    KN = LN + uperp * np.eye(h) + np.diag([d(t + 0.5) ** 2 for t in range(h)])
    c = 2 * (np.cos(E) - 1)
    dim = 3 * m + h
    A = np.zeros((dim, dim), complex)
    A[:m, :m] = KD + c * np.eye(m)
    A[m:2 * m, m:2 * m] = KD
    A[2 * m:3 * m, 2 * m:3 * m] = KD
    A[3 * m:, 3 * m:] = KN + c * np.eye(h)
    for a, t in enumerate(range(1, h)):
        A[a, 3 * m + t] += 1j * (d(t + 1) - d(t))       # z_{t+1/2} has index t
        A[a, 3 * m + t - 1] += 1j * (d(t) - d(t - 1))   # z_{t-1/2} has index t-1
    A[3 * m:, :m] = A[:m, 3 * m:].conj().T
    return A, KD


def sector_basis(sl, p, families):
    V = np.zeros((sl.dim, len(families)), complex)
    for col, fam in enumerate(families):
        for link, L in sl.idx.items():
            if fam[0] == "S" and link[0] == "S" and link[1] == fam[1] and link[3] == fam[2]:
                x = link[2]
            elif fam[0] == "T" and link[0] == "T" and link[1] == fam[1]:
                x = link[2]
            else:
                continue
            V[3 * L:3 * L + 3, col] = np.exp(1j * np.dot(p, x)) * eps / np.sqrt(sl.N)
    return V


def ghost_basis(sites_int, p, N):
    W = np.zeros((3 * len(sites_int), 0), complex)
    ts = sorted(set(t for t, _ in sites_int))
    cols = []
    for t in ts:
        v = np.zeros(3 * len(sites_int), complex)
        for a, (tt, x) in enumerate(sites_int):
            if tt == t:
                v[3 * a:3 * a + 3] = np.exp(1j * np.dot(p, x)) * eps / np.sqrt(N)
        cols.append(v)
    return np.array(cols).T


def logdet(A):
    s, l = np.linalg.slogdet(A)
    return l


def run(n, h, out):
    sl = brute.Slab(n, h)
    fam_full = [("S", t, i) for t in range(1, h) for i in range(3)] + [("T", t) for t in range(h)]
    fam_temp = [("S", t, i) for t in range(1, h) for i in range(3)] + [("T", 0)]
    thetas = [j * 0.02 for j in range(-3, 4)] + [0.37]
    Hs = {th: sl.hessian(th)[1] for th in thetas}
    Ds = {th: sl.gauge_generator(th) for th in thetas}
    td = formula.time_data(h)
    ps = [np.array(m) * 2 * np.pi / n for m in np.ndindex(n, n, n) if any(m)]
    worst_eig = worst_fp = worst_F = worst_fpc = 0.0
    for p in ps:
        Vf = sector_basis(sl, p, fam_full)
        Vt = sector_basis(sl, p, fam_temp)
        D, sites_int = Ds[0.37]
        W = ghost_basis(sites_int, p, sl.N)
        # R4 at theta = 0.37: spectrum of projected Q + D D^T vs analytic block
        Agf = Vf.conj().T @ (Hs[0.37] + D @ D.T) @ Vf
        Ablk, KD = analytic_block(h, p, 0.37)
        e1 = np.sort(np.linalg.eigvalsh((Agf + Agf.conj().T) / 2))
        e2 = np.sort(np.linalg.eigvalsh(Ablk))
        worst_eig = max(worst_eig, np.max(np.abs(e1 - e2)))
        KDb = W.conj().T @ D.T @ D @ W
        worst_eig = max(worst_eig, np.max(np.abs(np.sort(np.linalg.eigvalsh(KDb)) -
                                                  np.sort(np.linalg.eigvalsh(KD)))))
        # R5: log det A_temp - log det A_gf + 2 log det K_D, as a function of theta
        fvals = []
        lt = []
        for th in thetas:
            Dt, _ = Ds[th]
            At = Vt.conj().T @ Hs[th] @ Vt
            Ag = Vf.conj().T @ (Hs[th] + Dt @ Dt.T) @ Vf
            Kd = W.conj().T @ Dt.T @ Dt @ W
            lt.append(logdet(At))
            fvals.append(logdet(At) - logdet(Ag) + 2 * logdet(Kd))
        fvals = np.array(fvals)
        worst_fpc = max(worst_fpc, np.max(np.abs(fvals - fvals[3])))
        d2 = np.dot(brute.ST2, fvals[:7]) / 0.02 ** 2
        worst_fp = max(worst_fp, abs(d2))
        # per-sector F: (h/N) (1/2) d^2/dtheta^2 log det A_temp  vs  (1/N)(P + B)
        d2t = np.dot(brute.ST2, np.array(lt[:7])) / 0.02 ** 2
        B, Pt, _ = formula.per_momentum(h, p[None, :], td=td)
        worst_F = max(worst_F, abs(h * 0.5 * d2t - (B[0] + Pt[0])))
    out(f"n={n} h={h}: {len(ps)} sectors (q=+2). R4 max spectral diff (A_gf and K_D) = {worst_eig:.2e}; "
        f"R5 max |FP combination - its theta=0 value| over theta in [-0.06,0.37] = {worst_fpc:.2e}, "
        f"max |d2/dtheta2| = {worst_fp:.2e}; per-sector F: max |h/2 d2 logdet A_temp - (P+B)| = {worst_F:.2e}")


def images(h, u, X, L=60):
    om = 2 * np.arcsinh(np.sqrt(u) / 2)
    g = lambda r: np.exp(-om * np.abs(r)) / (2 * np.sinh(om))
    if X == "D":
        pts = np.arange(1, h)
        sgn = -1
    else:
        pts = np.arange(h) + 0.5
        sgn = 1
    G = np.zeros((len(pts), len(pts)))
    for a, t in enumerate(pts):
        for b, v in enumerate(pts):
            G[a, b] = sum(g(t - v + 2 * l * h) + sgn * g(t + v + 2 * l * h) for l in range(-L, L + 1))
    return G


def check_images(out):
    worst = 0.0
    for h in (2, 3, 4, 7):
        td = formula.time_data(h)
        for u in (0.003, 0.1, 1.0, 5.0, 12.0):
            for X in ("D", "N"):
                lam, E = td[X]["lam"], td[X]["E"]
                Gm = E @ np.diag(1 / (lam + u)) @ E.T
                worst = max(worst, np.max(np.abs(Gm - images(h, u, X, L=4000 if u < 0.01 else 60))))
    out(f"R6 image-sum kernels vs matrix inverse, h in (2,3,4,7), u in (0.003..12): max diff = {worst:.2e}")


if __name__ == "__main__":
    lines = []

    def out(s):
        print(s, flush=True)
        lines.append(s)
    if sys.argv[1] == "images":
        check_images(out)
    else:
        run(int(sys.argv[1]), int(sys.argv[2]), out)
