#!/usr/bin/env python3
"""Check 2548, guide G2: limit tests of the cap contrast (V12) of the source.  Not a proof step.

Flat scaling limit (unit 1/sqrt(beta)) of one link, one dimensional section.
  density  rho(y) = sum_k alpha_k N(y; c_k, 1/H)          (H = tilt length / beta, 0 < H <= 6)
  l'  = d/dy log rho,   l'' = -H + H^2 Var_post(c | y)   >= -6      (the analogue of PLAN (10)-(11))
  D   = 6 + l''   (in units of beta; the "1" of D is dropped, which only lowers the energy)
  G   = { |y| <= M, |l'(y)| <= M }                        (cap and score restriction, scaled)
  K*  = sup_g  int_G (g - mean_G g)^2 rho  /  int g'^2 / D  rho.
Claim under test: K* <= C_M = 128 M^2 exp(26 M^2), uniformly in H, centres and weights.
Control where the inference should fail: drop the score restriction (G' = whole cap).  Then K* is
unbounded as the centres move out (the deep valley inside the cap), although l'' >= -6 still holds.

Second part: the same quotient on S^3 at finite beta for zonal mixtures of tilts, radial test functions.
"""
import math, sys
import numpy as np
from scipy import special

np.seterr(all="ignore")


def flat_case(H, centers, alphas, M, N=1601, score=True):
    y = np.linspace(-M, M, N)
    ym = 0.5 * (y[1:] + y[:-1])
    dy = y[1] - y[0]
    c = np.asarray(centers, float)
    al = np.asarray(alphas, float)

    def stats(pts):
        logs = np.log(al)[None, :] - 0.5 * H * (pts[:, None] - c[None, :]) ** 2 + 0.5 * math.log(H / (2 * math.pi))
        top = logs.max(axis=1)
        w = np.exp(logs - top[:, None])
        rho = np.exp(top) * w.sum(axis=1)
        post = w / w.sum(axis=1)[:, None]
        mean_c = post @ c
        var_c = post @ (c ** 2) - mean_c ** 2
        lp = -H * (pts - mean_c)
        lpp = -H + H * H * var_c
        return rho, lp, lpp

    rho, lp, lpp = stats(y)
    rhom, _, lppm = stats(ym)
    assert lpp.min() >= -6 - 1e-9
    Dm = 6.0 + lppm
    inG = np.ones(N, bool) if not score else (np.abs(lp) <= M)
    if inG.sum() < 2:
        return 0.0, 0.0
    wq = np.full(N, dy)
    wq[0] = wq[-1] = dy / 2
    mass = rho * wq * inG
    muG = mass.sum()
    # increments basis: g_k = sum_{j<k} delta_j ; energy is diagonal in delta
    e = rhom / (Dm * dy)
    C = np.tril(np.ones((N, N - 1)), -1)[:, :]          # C[k, j] = 1 if j < k
    A = (C * np.sqrt(mass)[:, None])
    mvec = C.T @ mass
    Q = A.T @ A - np.outer(mvec, mvec) / muG
    S = Q / np.sqrt(e)[:, None] / np.sqrt(e)[None, :]
    lam = np.linalg.eigvalsh(S)[-1]
    return float(lam), float(muG)


def part_flat():
    print("flat limit: K* = sup Q_G/E against C_M = 128 M^2 exp(26 M^2)")
    for M in [1.0, 2.0, 3.0]:
        CM = 128 * M * M * math.exp(26 * M * M)
        best = (0.0, None)
        for H in [0.25, 0.5, 1.0, 2.0, 4.0, 5.5, 6.0]:
            for m in np.linspace(0.0, 1.5 * M, 31):
                for al in [(0.5, 0.5), (0.9, 0.1), (0.99, 0.01)]:
                    k, mu = flat_case(H, (-m, m), al, M)
                    if k > best[0]:
                        best = (k, (H, float(m), al, mu))
            for m in np.linspace(0.0, 1.5 * M, 16):       # three centres
                k, mu = flat_case(H, (-m, 0.0, m), (0.3, 0.4, 0.3), M)
                if k > best[0]:
                    best = (k, (H, float(m), "three", mu))
        print(f"   M={M:.0f}: largest K* found = {best[0]:.4e} at (H, m, weights, mu(G)) = {best[1]};  C_M = {CM:.3e};"
              f"  K*/M^2 = {best[0] / M ** 2:.4f}")
    print("control (score restriction dropped, G' = whole cap), two centres at +-m, H = 4, M = 1:")
    for m in [0.5, 1.0, 2.0, 3.0, 4.0, 6.0, 8.0]:
        k_with, _ = flat_case(4.0, (-m, m), (0.5, 0.5), 1.0, score=True)
        k_wo, _ = flat_case(4.0, (-m, m), (0.5, 0.5), 1.0, score=False)
        print(f"   m={m:4.1f}:  with score restriction K* = {k_with:.4e};  without K* = {k_wo:.4e};"
              f"  log(K*_without)/(H m M) = {math.log(max(k_wo, 1e-300)) / (4 * m):+.3f}")


def Fnp(m):
    m = abs(m)
    if m < 1e-6:
        return m * m / 8
    return math.log(2 * special.ive(1, m) / m) + m


def sphere_case(beta, H, etas, alphas, M, N=4001):
    """zonal mixture of tilts on S^3 about e0, radial test functions, cap about e0 (H > 0)."""
    thmax = min(math.pi, M / math.sqrt(beta))
    th = np.linspace(0.0, thmax, N)
    thm = 0.5 * (th[1:] + th[:-1])
    dth = th[1] - th[0]
    taus = np.array([beta * H + e for e in etas])
    al = np.asarray(alphas, float)
    Fs = np.array([Fnp(t) for t in taus])

    def stats(pts):
        cth = np.cos(pts)
        logs = np.log(al)[None, :] + taus[None, :] * cth[:, None] - Fs[None, :]
        top = logs.max(axis=1)
        w = np.exp(logs - top[:, None])
        post = w / w.sum(axis=1)[:, None]
        mt = post @ taus
        vt = post @ (taus ** 2) - mt ** 2
        rho = np.exp(top) * w.sum(axis=1)
        lp = -np.sin(pts) * mt                      # d/dtheta of log density
        lpp = -np.cos(pts) * mt + np.sin(pts) ** 2 * vt
        return rho, lp, lpp

    rho, lp, lpp = stats(th)
    rhom, _, lppm = stats(thm)
    assert lpp.min() >= -6 * beta - 1e-6
    Dm = 1 + 6 * beta + lppm
    inG = np.abs(lp) <= M * math.sqrt(beta)
    wq = np.full(N, dth)
    wq[0] = wq[-1] = dth / 2
    mass = rho * np.sin(th) ** 2 * wq * inG
    muG = mass.sum()
    e = rhom * np.sin(thm) ** 2 / (Dm * dth)
    C = np.tril(np.ones((N, N - 1)), -1)
    A = C * np.sqrt(mass)[:, None]
    mvec = C.T @ mass
    Q = A.T @ A - np.outer(mvec, mvec) / muG
    S = Q / np.sqrt(e)[:, None] / np.sqrt(e)[None, :]
    return float(np.linalg.eigvalsh(S)[-1])


def part_sphere():
    print("S^3, zonal mixtures tau_k = beta*H + eta_k about e0, radial functions: K* against beta (claim: bounded in beta)")
    for M in [1.0, 2.0]:
        for H, etas_rel, al in [(4.0, (0.0,), (1.0,)), (4.0, (-2.0, 2.0), (0.5, 0.5)), (2.5, (-2.0, 2.0), (0.5, 0.5)),
                                (3.0, (-2.0, 0.0, 2.0), (0.2, 0.3, 0.5))]:
            row = []
            for beta in [16.0, 64.0, 256.0, 1024.0, 4096.0]:
                if 2 * M / math.sqrt(beta) >= math.pi / 2:
                    row.append("  n/a   ")
                    continue
                k = sphere_case(beta, H, [r * beta for r in etas_rel], al, M, N=1201)
                row.append(f"{k:8.4f}")
            print(f"   M={M:.0f} H={H} eta/beta={etas_rel} alpha={al}:  K*(beta=16,64,256,1024,4096) = {'  '.join(row)}")


if __name__ == "__main__":
    which = sys.argv[1:] or ["flat", "sphere"]
    if "flat" in which:
        part_flat()
    if "sphere" in which:
        part_sphere()
