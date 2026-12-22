#!/usr/bin/env python3
"""Guide 3 of check 2563 (a guide, never a proof step).

Objects (J = plan-2558-J-astra63.md).

 A. p(kappa) = (E sin phi)^2 / E sin^2 phi for the one-link law with density
    sin^2(phi) exp(kappa cos phi) on [0, pi]  (J:433-443).
    J claims sup p < 1 and p_inf = 8/(3 pi).  My hand values: p(0+) = 256/(27 pi^2).

 B. (J4) for one site and a linear function F = v.x  (J:81-130).  Joint law of
    the link x and its opposite copy z:  exp{beta [a.x + (b+x).z]} dz dx,
    |a|,|b| <= 5.  For F = v.x:
        ||L F||^2 at fixed z  = sigma^2(kappa) |T_w v|^2,
        E|grad F|^2 at fixed z = (1 - sigma^2)|T_w v|^2 + 3 sigma^2 (v.w^)^2,
    w = a + z, kappa = beta |w|, sigma^2 = I_2(kappa)/(kappa I_1(kappa)),
    z-marginal  exp(beta b.z) * 2 I_1(kappa)/kappa.
        R_lin = beta * E_z[||L F||^2] / E_z[E|grad F|^2].
    (J4) says R_lin <= C for an absolute C, all beta >= 1.

 C. The same one-site inequality on two infinite-dimensional classes, by a
    Galerkin (piecewise linear) computation, for a = -alpha e0, b = gamma e0:
        zonal:  F = G(phi0),          x0 = cos(phi0);
        l = 1:  F = G(phi0) (c.xvec), c a unit vector of R^3, averaged.
    The largest generalised eigenvalue of (M, N), M = E_z L_z, N = Dirichlet
    form, times beta, is a LOWER bound for the best constant in (J4), |A| = 1.

 D. The control F_m of J:502-506 with exact binomial arithmetic (large degree
    at small total weight), and (J24) on it.

Direction and failure criteria, fixed before the first run.
 A: ADVERSE to (J23)-(J25) if max p >= 1 - 1e-9, or if the two limits differ
    from 256/(27 pi^2) and 8/(3 pi) by more than 1e-5.
 B: ADVERSE to (J4) (one site, linear class) if the largest R_lin over the
    listed exteriors at beta = 1024 is more than twice its value at beta = 64
    AND exceeds 50.  (The pointwise route would give growth like sqrt(beta)
    or beta at the exterior a = -e0, b = 5 e0 if z sat where w = 0.)
 C: same rule for the Galerkin values.  Code check: the Rayleigh quotient of
    the interpolated linear function must agree with part B to 2 percent,
    otherwise that row is VOID.
 D: ADVERSE to J's reading of F_m if J/I at m = 1e8 over J/I at m = 1e4 is not
    within 10 percent of 100, or the share of I through K = 8 at m = 1e8 is
    not below 1e-3, or (J24) fails on it.
"""
import numpy as np
from scipy.special import ive
from scipy.linalg import eigh
from scipy.stats import binom


def gl(n, lo, hi):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (hi - lo) * x + 0.5 * (hi + lo), 0.5 * (hi - lo) * w


def cgl(panels, n, lo, hi):
    edges = np.linspace(lo, hi, panels + 1)
    xs, ws = [], []
    for k in range(panels):
        x, w = gl(n, edges[k], edges[k + 1])
        xs.append(x)
        ws.append(w)
    return np.concatenate(xs), np.concatenate(ws)


def logZ(kappa):
    """log of 2 I_1(kappa)/kappa = integral of exp(kappa u.x) over Haar probability on S^3."""
    k = np.atleast_1d(np.asarray(kappa, float))
    out = np.empty_like(k)
    small = k < 1e-6
    out[small] = k[small] ** 2 / 8
    ks = k[~small]
    out[~small] = np.log(2 * ive(1, ks) / ks) + ks
    return out


def sigma2(kappa):
    """variance of one transverse coordinate: I_2(kappa)/(kappa I_1(kappa)); 1/4 at 0."""
    k = np.atleast_1d(np.asarray(kappa, float))
    out = np.empty_like(k)
    small = k < 1e-6
    out[small] = 0.25
    ks = k[~small]
    out[~small] = ive(2, ks) / (ks * ive(1, ks))
    return out


def polar_nodes(kappa, n=96):
    """nodes and normalised weights for density sin^2(phi) exp(kappa(cos phi - 1)) on [0, pi]."""
    pmax = np.pi if kappa < 25 else min(np.pi, 16 / np.sqrt(kappa))
    ph, w = gl(n, 0.0, pmax)
    d = np.sin(ph) ** 2 * np.exp(kappa * (np.cos(ph) - 1))
    w = w * d
    return ph, w / w.sum()


# ----------------------------------------------------------------- part A
def part_a():
    print("A. p(kappa) = (E sin)^2 / E sin^2")
    ks = np.concatenate([[1e-4, 1e-2, 0.1, 0.3], np.logspace(0, 5, 26)])
    vals = []
    for k in ks:
        ph, w = polar_nodes(k, 400)
        s = np.sin(ph)
        vals.append((w @ s) ** 2 / (w @ s ** 2))
    vals = np.array(vals)
    p0, pinf = 256 / (27 * np.pi ** 2), 8 / (3 * np.pi)
    for k, v in zip(ks[::3], vals[::3]):
        print(f"   kappa={k:10.4g}  p={v:.8f}")
    mono = bool(np.all(np.diff(vals) < 1e-12))
    print(f"   max p = {vals.max():.8f}; p(1e-4) - 256/(27 pi^2) = {vals[0]-p0:+.2e}; "
          f"p(1e5) - 8/(3 pi) = {vals[-1]-pinf:+.2e}; decreasing on the grid: {mono}")
    # cross-check of sigma2 against quadrature: E sin^2 = 3 sigma^2
    err = 0.0
    for k in (0.5, 7.0, 300.0):
        ph, w = polar_nodes(k, 400)
        err = max(err, abs((w @ np.sin(ph) ** 2) - 3 * sigma2(k)[0]))
    print(f"   code check E sin^2 = 3 I_2/(kappa I_1): max error {err:.2e}")
    # sharpness for a real scalar bounded f: sup ||L f||^2 / sup|f|^2 = (3/4) p(kappa)
    adverse = vals.max() >= 1 - 1e-9 or abs(vals[0] - p0) > 1e-5 or abs(vals[-1] - pinf) > 1e-5
    print("   criterion A: " + ("ADVERSE" if adverse else "not adverse"))
    return adverse


# ----------------------------------------------------------------- part B
def rlin(a, b, beta, panels=64, n=12):
    """a, b in the (e0, e1) plane.  Returns R_lin for v = e0, e1, e2 and the mean of |w|."""
    r, wr = cgl(panels, n, 0.0, np.pi)
    th, wt = cgl(panels, n, 0.0, np.pi)
    R, T = np.meshgrid(r, th, indexing="ij")
    z0, z1 = np.cos(R), np.sin(R) * np.cos(T)
    z2sq = (np.sin(R) * np.sin(T)) ** 2 / 2  # average over the last angle of z_2^2
    w0, w1 = a[0] + z0, a[1] + z1
    wn2 = np.maximum(w0 ** 2 + w1 ** 2 + 2 * z2sq, 1e-300)  # |w|^2 = |a|^2 + 1 + 2 a.z
    wn = np.sqrt(wn2)
    kap = beta * wn
    logd = beta * (b[0] * z0 + b[1] * z1) + logZ(kap.ravel()).reshape(kap.shape) \
        + 2 * np.log(np.sin(R)) + np.log(np.sin(T))
    logd -= logd.max()
    wgt = np.exp(logd) * wr[:, None] * wt[None, :]
    wgt /= wgt.sum()
    s2 = sigma2(kap.ravel()).reshape(kap.shape)
    out = []
    for c2 in (w0 ** 2 / wn2, w1 ** 2 / wn2, z2sq / wn2):
        num = (wgt * s2 * (1 - c2)).sum()
        den = (wgt * ((1 - s2) * (1 - c2) + 3 * s2 * c2)).sum()
        out.append(beta * num / den)
    return out, float((wgt * wn).sum())


def part_b():
    print("B. (J4), one site, F = v.x:  R_lin = beta E||L F||^2 / E|grad F|^2  (max over v = e0, e1, e2)")
    cfgs = [((-1, 0), (5, 0)), ((-1, 0), (2, 0)), ((-1, 0), (0.5, 0)), ((-0.8, 0), (5, 0)),
            ((-1.2, 0), (5, 0)), ((-1, 0), (3, 4)), ((-1, 0), (0, 5)), ((0, 0), (5, 0)),
            ((-5, 0), (5, 0)), ((-1, 0), (0, 0)), ((-0.6, -0.8), (5, 0)), ((0.6, 0.8), (-3, -4)),
            ((-1, 0), (-5, 0)), ((0, 0), (0, 0)), ((-3, 0), (1, 2))]
    betas = (1, 4, 16, 64, 256, 1024)
    table = {}
    print("   a          b          " + "".join(f"beta={bt:<7d}" for bt in betas) + " mean|w| at 1024")
    for a, b in cfgs:
        row = []
        for bt in betas:
            vals, mw = rlin(np.array(a, float), np.array(b, float), bt)
            row.append(max(vals))
        table[(a, b)] = row
        print(f"   {str(a):10s} {str(b):10s} " + "".join(f"{v:<12.4f}" for v in row) + f" {mw:.4f}")
    m64 = max(r[3] for r in table.values())
    m1024 = max(r[5] for r in table.values())
    # coarse scan for a worse exterior, a = -alpha e0 rotated by angle t against b = gamma e0
    worst = (0, None)
    for bt in (64, 1024):
        best = (0, None)
        for alpha in (0.6, 0.8, 0.9, 1.0, 1.1, 1.3, 2.0):
            for gamma in (1.0, 2.5, 4.0, 5.0):
                for t in (0.0, 0.1, 0.3, 1.0):
                    a = np.array([-alpha * np.cos(t), -alpha * np.sin(t)])
                    vals, _ = rlin(a, np.array([gamma, 0.0]), bt, panels=48, n=10)
                    if max(vals) > best[0]:
                        best = (max(vals), (alpha, gamma, t))
        print(f"   scan at beta={bt}: largest R_lin = {best[0]:.4f} at (|a|, |b|, angle) = {best[1]}")
        if bt == 1024:
            worst = best
    m1024 = max(m1024, worst[0])
    adverse = (m1024 > 2 * m64) and (m1024 > 50)
    print(f"   largest R_lin: beta=64: {m64:.4f}; beta=1024: {m1024:.4f}")
    print("   criterion B: " + ("ADVERSE" if adverse else "not adverse"))
    return adverse, table


# ----------------------------------------------------------------- part C
def galerkin(alpha, gamma, beta, ng=220, nr_panels=10, nr_n=24, nphi=72, nc=40):
    # x-marginal in phi0 (x0 = cos phi0): sin^2 * exp(-beta alpha x0) * Z(beta |b + x|)
    fine = np.linspace(1e-9, np.pi - 1e-9, 40001)
    def logrx(ph):
        x0 = np.cos(ph)
        return 2 * np.log(np.sin(ph)) - beta * alpha * x0 \
            + logZ(beta * np.sqrt(np.maximum(gamma ** 2 + 1 + 2 * gamma * x0, 0)))
    lf = logrx(fine)
    mx = lf.max()
    keep = np.where(lf - mx > np.log(1e-8))[0]
    lo, hi = fine[keep[0]], fine[keep[-1]]
    normx = np.trapezoid(np.exp(lf - mx), fine)
    grid = np.linspace(lo, hi, ng)
    h = grid[1] - grid[0]
    # N matrices
    Nz = np.zeros((ng, ng))
    N1 = np.zeros((ng, ng))
    tq, wq = gl(4, 0.0, 1.0)
    for k in range(ng - 1):
        ph = grid[k] + h * tq
        rho = np.exp(logrx(ph) - mx) / normx * wq * h
        e = rho.sum() / h ** 2
        Nz[k, k] += e
        Nz[k + 1, k + 1] += e
        Nz[k, k + 1] -= e
        Nz[k + 1, k] -= e
        # l = 1: (1/3) int rho [ (G' sin + G cos)^2 + 2 G^2 ]
        hk = np.vstack([1 - tq, tq])          # values of the two hats
        dk = np.array([-1.0 / h, 1.0 / h])[:, None] * np.ones_like(tq)
        u = dk * np.sin(ph) + hk * np.cos(ph)
        for i in range(2):
            for j in range(2):
                N1[k + i, k + j] += (rho * (u[i] * u[j] + 2 * hk[i] * hk[j])).sum() / 3
    # constant extension outside [lo, hi] for l = 1
    for ends, idx in (((1e-9, lo), 0), ((hi, np.pi - 1e-9), ng - 1)):
        ph, w = gl(40, *ends)
        N1[idx, idx] += (np.exp(logrx(ph) - mx) / normx * w * (np.cos(ph) ** 2 + 2)).sum() / 3
    # z-marginal in r: sin^2 r * exp(beta gamma cos r) * Z(beta |a + z|)
    def logrz(r):
        return 2 * np.log(np.sin(r)) + beta * gamma * np.cos(r) \
            + logZ(beta * np.sqrt(np.maximum(alpha ** 2 + 1 - 2 * alpha * np.cos(r), 0)))
    lz = logrz(fine)
    mz = lz.max()
    keepz = np.where(lz - mz > np.log(1e-13))[0]
    rlo, rhi = fine[keepz[0]], fine[keepz[-1]]
    normz = np.trapezoid(np.exp(lz - mz), fine)
    rr, wr = cgl(nr_panels, nr_n, rlo, rhi)
    Wr = np.exp(logrz(rr) - mz) / normz * wr
    cc, wc = gl(nc, -1.0, 1.0)
    wc = wc / 2
    Vz = np.zeros((len(rr), ng))
    VA = np.zeros((len(rr), ng))
    VB = np.zeros((len(rr), ng))
    s2 = np.zeros(len(rr))
    for q, r in enumerate(rr):
        w0, w3 = np.cos(r) - alpha, np.sin(r)
        wn = np.hypot(w0, w3)
        kap = beta * wn
        s2[q] = sigma2(kap)[0]
        h0, h3 = w0 / wn, w3 / wn
        ph, wp = polar_nodes(kap, nphi)
        P, C = np.meshgrid(ph, cc, indexing="ij")
        W = wp[:, None] * wc[None, :]
        x0 = np.clip(h0 * np.cos(P) - h3 * np.sin(P) * C, -1, 1)
        phi0 = np.arccos(x0)
        t = (phi0 - lo) / h
        idx = np.clip(np.floor(t).astype(int), 0, ng - 2)
        fr = np.clip(t - idx, 0.0, 1.0)
        for store, wt in ((Vz, np.sin(P) * C),
                          (VA, np.sin(P) ** 2 * (1 - C ** 2) / 2),
                          (VB, np.sin(P) * C * (h3 * np.cos(P) + h0 * np.sin(P) * C))):
            ww = (W * wt).ravel()
            store[q] = np.bincount(idx.ravel(), weights=ww * (1 - fr.ravel()), minlength=ng) \
                + np.bincount(idx.ravel() + 1, weights=ww * fr.ravel(), minlength=ng)
    Mz = (Vz.T * (Wr / s2)) @ Vz
    M1 = ((VA.T * (2 * Wr / (3 * s2))) @ VA) + ((VB.T * (Wr / (3 * s2))) @ VB)
    # Rayleigh quotients of the interpolated linear functions (code check against part B)
    gz = np.cos(grid)
    lin_z = beta * (gz @ Mz @ gz) / (gz @ Nz @ gz)
    g1 = np.ones(ng)
    lin_1 = beta * (g1 @ M1 @ g1) / (g1 @ N1 @ g1)
    # largest generalised eigenvalues; zonal class modulo constants (drop the last hat)
    ez = eigh(Mz[:-1, :-1], Nz[:-1, :-1], eigvals_only=True)[-1] * beta
    e1 = eigh(M1, N1, eigvals_only=True)[-1] * beta
    return lin_z, lin_1, ez, e1


def part_c():
    print("C. (J4), one site, Galerkin lower bounds for the best constant (zonal class and l = 1 class)")
    print("   alpha gamma beta   linear(zonal) partB(e0)  linear(l=1) partB(e1)   sup zonal   sup l=1   check")
    cfgs = [(1.0, 5.0), (1.0, 2.0), (0.8, 5.0), (1.2, 5.0), (0.0, 5.0), (1.0, 0.5), (2.0, 5.0)]
    best = {64: 0.0, 1024: 0.0}
    void = False
    for alpha, gamma in cfgs:
        for beta in (16, 64, 256, 1024):
            lz, l1, ez, e1 = galerkin(alpha, gamma, beta)
            vals, _ = rlin(np.array([-alpha, 0.0]), np.array([gamma, 0.0]), beta)
            ok = abs(lz - vals[0]) <= 0.02 * max(vals[0], 1e-12) and abs(l1 - vals[1]) <= 0.02 * max(vals[1], 1e-12)
            void |= not ok
            if ok and beta in best:
                best[beta] = max(best[beta], ez, e1)
            print(f"   {alpha:5.2f} {gamma:5.2f} {beta:5d}   {lz:10.4f} {vals[0]:10.4f}   {l1:10.4f} {vals[1]:10.4f}"
                  f"   {ez:9.4f} {e1:9.4f}   {'ok' if ok else 'VOID'}")
    adverse = (best[1024] > 2 * best[64]) and (best[1024] > 50)
    print(f"   largest Galerkin value: beta=64: {best[64]:.4f}; beta=1024: {best[1024]:.4f}")
    print("   criterion C: " + ("ADVERSE" if adverse else "not adverse") + ("; some rows VOID" if void else ""))
    return adverse, void


# ----------------------------------------------------------------- part D
def part_d():
    print("D. Control F_m of J:502-506, exact binomial arithmetic (tilt kappa = 3)")
    kap = 3.0
    ph, wp = polar_nodes(kap, 400)
    cc, wc = gl(200, -1.0, 1.0)
    wc = wc / 2
    P, C = np.meshgrid(ph, cc, indexing="ij")
    W = wp[:, None] * wc[None, :]
    z = np.sin(P) * C
    v = (W * z ** 2).sum()
    pk = (wp @ np.sin(ph)) ** 2 / (wp @ np.sin(ph) ** 2)
    print(f"   Var z = sigma^2 = {v:.6f} (formula {sigma2(kap)[0]:.6f}); p(kappa) = {pk:.6f}")
    print("        m        p_m     p_m sqrt(m)/v   total weight c_m^2      J/I      share of I through K=8   (J24) ok")
    rows = {}
    ok24 = True
    for m in (10 ** 2, 10 ** 4, 10 ** 6, 10 ** 8):
        eps = m ** -0.25
        pm = (W * z * np.sin(eps * z)).sum() ** 2 / v
        c2 = 1 / (m * pm)
        ji = (m - 1) * pm
        share = binom.cdf(7, m - 1, pm)
        # (J24) on T = whole colour: c2 (1+(e^s-1)pm)^m <= sup|F|^2 (1+(e^s-1)p(kappa))^m, sup|F|^2 = c2
        good = all(m * np.log1p((np.exp(s) - 1) * pm) <= m * np.log1p((np.exp(s) - 1) * pk) for s in (0.1, 1.0, 3.0))
        ok24 &= good
        rows[m] = (ji, share)
        print(f"   {m:9d}  {pm:.6e}   {pm*np.sqrt(m)/v:.5f}        {c2:.6e}     {ji:12.4f}   {share:.6e}            {good}")
    ratio = rows[10 ** 8][0] / rows[10 ** 4][0]
    adverse = abs(ratio / 100 - 1) > 0.1 or rows[10 ** 8][1] >= 1e-3 or not ok24
    print(f"   J/I at 1e8 over J/I at 1e4 = {ratio:.3f} (sqrt growth = 100)")
    print("   criterion D: " + ("ADVERSE" if adverse else "not adverse"))
    return adverse


if __name__ == "__main__":
    a = part_a()
    b, _ = part_b()
    c, void = part_c()
    d = part_d()
    word = lambda x: "ADVERSE" if x else "not adverse"
    print(f"summary: A {word(a)}, B {word(b)}, C {word(c)}{' (with VOID rows)' if void else ''}, D {word(d)}")
