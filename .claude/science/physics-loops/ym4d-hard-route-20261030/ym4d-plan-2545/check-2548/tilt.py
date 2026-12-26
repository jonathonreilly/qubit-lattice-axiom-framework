#!/usr/bin/env python3
"""Check 2548, guide G1: the one-link ingredients of (V3) of the source, by a different data path.

Nothing here is a proof step.  Float and 40-digit arithmetic only.

(a) F(m) = log int_{S^3} exp(m x_0) dx = log(2 I_1(m)/m).  Compare with the Hadamard product over the
    zeros of J_1 (the route used in check.md for concavity in m^2), and test concavity in m^2 on a grid.
(b) Random and adversarial scan of the interpolation defect
        J = (1-u) F(|t|) + u F(|s|) - F(|(1-u)t+us|),  t = w+eta, s = w+eta',
    against beta*min(2, 2/H), |w| = beta*H, |eta|,|eta'| <= 2 beta, vectors in R^4.
(c) Spectral gap of one tilt exp(d cos(theta)) on S^3 (sectors l = 0 and l = 1), against 1/pi^2.
(d) Poincare constants of zonal mixtures of tilts (exact for the discretized problem), against the
    bound (V6) and the closed form used in (V3), in the plain round metric.
"""
import math, sys
import numpy as np
import mpmath as mp
from scipy import special, optimize

rng = np.random.default_rng(2548)
mp.mp.dps = 40


def F(m):
    m = np.atleast_1d(np.asarray(m, float))
    out = np.empty_like(m)
    small = m < 1e-4
    out[small] = m[small] ** 2 / 8 - m[small] ** 4 / 192
    mm = m[~small]
    out[~small] = np.log(2 * special.ive(1, mm) / mm) + mm
    return out


def part_a():
    print("(a) F(m) = log(2 I1(m)/m); Hadamard product over zeros of J1; concavity in m^2")
    zeros = special.jn_zeros(1, 4000)
    worst = 0.0
    for m in [0.3, 1.0, 3.0, 10.0, 30.0]:
        prod = np.sum(np.log1p(m * m / zeros ** 2))
        tail = m * m / (math.pi ** 2 * 4000)  # sum_{k>K} 1/j_k^2 ~ 1/(pi^2 K)
        direct = F(m)[0]
        print(f"   m={m:5.1f}  F={direct:.10f}  product(4000 zeros)+tail={prod + tail:.10f}  diff={direct - prod - tail:+.2e}")
        worst = max(worst, abs(direct - prod - tail))
    b = np.linspace(1e-6, 4000.0, 400001)
    m = np.sqrt(b)
    gprime = special.ive(2, m) / (2 * m * special.ive(1, m))  # dF/d(m^2) = I2/(2 m I1)
    print(f"   dF/d(m^2) on [1e-6,4000]: max forward difference = {np.max(np.diff(gprime)):+.3e} (must be <= 0);"
          f" value at 0+ = {gprime[0]:.6f} (exact 1/8)")
    slope = special.ive(2, m) / special.ive(1, m)
    print(f"   F'(m) = I2/I1 in [{slope.min():.6f}, {slope.max():.6f}] (must lie in [0,1))")


def Jdefect(t, s, u):
    v = (1 - u)[:, None] * t + u[:, None] * s
    return (1 - u) * F(np.linalg.norm(t, axis=1)) + u * F(np.linalg.norm(s, axis=1)) - F(np.linalg.norm(v, axis=1))


def rand_unit(n, dim=4):
    x = rng.normal(size=(n, dim))
    return x / np.linalg.norm(x, axis=1)[:, None]


def part_b():
    print("(b) defect J against beta*min(2,2/H)")
    n = 400000
    worst = 0.0
    arg = None
    for mode in ["ball", "sphere", "antipodal", "perp"]:
        beta = np.exp(rng.uniform(math.log(0.01), math.log(200.0), n))
        H = rng.uniform(0, 4, n)
        if mode == "antipodal":
            H = np.where(rng.random(n) < 0.5, 0.0, H)
        e = rand_unit(n)
        w = (beta * H)[:, None] * e
        if mode == "ball":
            eta = rand_unit(n) * (2 * beta * rng.random(n) ** 0.25)[:, None]
            etp = rand_unit(n) * (2 * beta * rng.random(n) ** 0.25)[:, None]
        elif mode == "sphere":
            eta = rand_unit(n) * (2 * beta)[:, None]
            etp = rand_unit(n) * (2 * beta)[:, None]
        elif mode == "antipodal":
            d = rand_unit(n)
            eta = d * (2 * beta)[:, None]
            etp = -eta
        else:  # perpendicular to w, opposite
            d = rand_unit(n)
            d = d - np.sum(d * e, axis=1)[:, None] * e
            d /= np.linalg.norm(d, axis=1)[:, None]
            eta = d * (2 * beta)[:, None]
            etp = -eta
        u = rng.random(n)
        if mode in ("antipodal", "perp"):
            u = np.where(rng.random(n) < 0.5, 0.5, u)
        J = Jdefect(w + eta, w + etp, u)
        bound = beta * np.minimum(2.0, 2.0 / np.maximum(H, 1e-300))
        ratio = J / bound
        k = int(np.argmax(ratio))
        print(f"   {mode:9s}: min J = {J.min():+.2e} (must be >= 0 up to rounding), max J/bound = {ratio[k]:.6f}"
              f" at beta={beta[k]:.3f}, H={H[k]:.3f}, u={u[k]:.3f}")
        if ratio[k] > worst:
            worst, arg = ratio[k], (mode, beta[k], H[k], u[k])

    # adversarial: maximise over (H, angles, u) at fixed beta by Nelder-Mead restarts
    def neg(par, beta):
        sig = lambda z: float(special.expit(z))
        H = 4 * sig(par[0])
        u = sig(par[1])
        e = np.array([1.0, 0, 0, 0])
        def vec(a, b, r):
            rr = 2 * beta * float(special.expit(r))
            return rr * np.array([math.cos(a), math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), 0.0])
        t = beta * H * e + vec(par[2], par[3], par[4])
        s = beta * H * e + vec(par[5], par[6], par[7])
        J = Jdefect(t[None, :], s[None, :], np.array([u]))[0]
        return -J / (beta * min(2.0, 2.0 / max(H, 1e-300)))

    best = 0.0
    for beta in [0.1, 1.0, 5.0, 20.0, 100.0, 1000.0]:
        loc = 0.0
        for _ in range(60):
            x0 = rng.normal(size=8) * 2
            res = optimize.minimize(neg, x0, args=(beta,), method="Nelder-Mead",
                                    options={"maxiter": 4000, "xatol": 1e-9, "fatol": 1e-12})
            loc = max(loc, -res.fun)
        print(f"   adversarial, beta={beta:7.1f}: sup J/bound found = {loc:.6f}")
        best = max(best, loc)
    print(f"   overall largest J/bound = {max(worst, best):.6f} (the claim is <= 1)")


def gen_count(a, b, m, lam):
    """number of eigenvalues below lam of K g = lam M g, K tridiagonal (diag a, off b), M = diag(m); mp."""
    cnt = 0
    d = a[0] - lam * m[0]
    if d < 0:
        cnt += 1
    for k in range(1, len(a)):
        if d == 0:
            d = mp.mpf(10) ** (-mp.mp.dps + 5)
        d = a[k] - lam * m[k] - b[k - 1] ** 2 / d
        if d < 0:
            cnt += 1
    return cnt


def kth_eig(a, b, m, k, hi):
    """k-th smallest generalized eigenvalue (k = 1,2,...) by bisection in mp."""
    lo = mp.mpf(0)
    hi = mp.mpf(hi)
    while gen_count(a, b, m, hi) < k:
        hi *= 4
    lo = hi * mp.mpf(10) ** (-36)
    # geometric bisection so that tiny eigenvalues are found to relative accuracy
    for _ in range(140):
        mid = mp.sqrt(lo * hi)
        if gen_count(a, b, m, mid) >= k:
            hi = mid
        else:
            lo = mid
        if hi / lo < 1 + mp.mpf(10) ** (-10):
            break
    return mp.sqrt(lo * hi)


def sector_matrices(logrho, N, ell):
    """finite-volume discretisation on theta in (0,pi) of the form
       int (g'^2 + ell(ell+1) g^2/sin^2) rho sin^2 dtheta, mass int g^2 rho sin^2 dtheta."""
    h = mp.pi / N
    th_c = [(k + mp.mpf(1) / 2) * h for k in range(N)]
    th_i = [(k + 1) * h for k in range(N - 1)]
    lc = [logrho(t) for t in th_c]
    li = [logrho(t) for t in th_i]
    top = max(max(lc), max(li))
    rc = [mp.e ** (x - top) for x in lc]
    ri = [mp.e ** (x - top) for x in li]
    wi = [ri[k] * mp.sin(th_i[k]) ** 2 / h for k in range(N - 1)]
    a = []
    for k in range(N):
        v = (wi[k] if k < N - 1 else 0) + (wi[k - 1] if k > 0 else 0)
        v += ell * (ell + 1) * rc[k] * h
        a.append(v)
    b = [-wi[k] for k in range(N - 1)]
    m = [rc[k] * mp.sin(th_c[k]) ** 2 * h for k in range(N)]
    return a, b, m


def poincare_constant(logrho, N=900):
    a, b, m = sector_matrices(logrho, N, 0)
    lam0 = kth_eig(a, b, m, 2, 10)      # first nonzero zonal eigenvalue
    a, b, m = sector_matrices(logrho, N, 1)
    lam1 = kth_eig(a, b, m, 1, 10)      # lowest l = 1 eigenvalue
    return lam0, lam1


def part_c():
    print("(c) one tilt exp(d cos theta) on S^3: lowest nonzero eigenvalues (l=0 second, l=1 first); claim: gap >= 1/pi^2 = 0.1013")
    for d in [0, 0.5, 1, 2, 3, 5, 10, 30, 100]:
        lam0, lam1 = poincare_constant(lambda t, d=d: d * mp.cos(t), N=700)
        print(f"   d={d:6.1f}  l=0: {float(lam0):9.4f}   l=1: {float(lam1):9.4f}   gap={float(min(lam0, lam1)):9.4f}")


def Fmp(m):
    m = mp.mpf(m)
    if m < mp.mpf(10) ** (-6):
        return m * m / 8
    return mp.log(2 * mp.besseli(1, m) / m)


def part_d():
    print("(d) zonal mixtures p = sum_k alpha_k mu_{tau_k e0}, tau_k = beta*H + eta_k, |eta_k| <= 2 beta")
    print("    C_true = 1/gap (plain metric, discretised); B6 = pi^2 * sup_t (1 + int |s-t|^2 int_0^1 (1-u) e^J du dalpha(s));")
    print("    B3 = 8 pi^2 (1+beta^2) exp(beta*min(2,2/H)).  Claim: C_true <= B6 <= B3.")
    cases = []
    for beta in [1.0, 3.0, 6.0, 10.0, 15.0]:
        cases.append((beta, 0.0, [-2 * beta, 2 * beta], [0.5, 0.5]))            # worst case of (V3): cosh(2 beta x0)
        cases.append((beta, 1.0, [-2 * beta, 2 * beta], [0.5, 0.5]))
        cases.append((beta, 4.0, [-2 * beta, 2 * beta], [0.5, 0.5]))
        cases.append((beta, 2.0, [-2 * beta, 0.0, 2 * beta], [0.3, 0.4, 0.3]))
        cases.append((beta, 0.5, [-2 * beta, -beta, 1.5 * beta], [0.6, 0.3, 0.1]))
    ok = True
    for beta, H, etas, alphas in cases:
        taus = [beta * H + e for e in etas]

        def logrho(t, taus=taus, alphas=alphas):
            c = mp.cos(t)
            # normalised tilts: exp(tau c - F(|tau|)), mixture weights alpha
            terms = [mp.log(al) + tau * c - Fmp(abs(tau)) for tau, al in zip(taus, alphas)]
            top = max(terms)
            return top + mp.log(sum(mp.e ** (x - top) for x in terms))

        lam0, lam1 = poincare_constant(logrho, N=900)
        ctrue = 1 / min(lam0, lam1)

        # (V6) bound in the plain metric with C1 = pi^2
        def inner(ti, si):
            if ti == si:
                return mp.mpf(0)
            f = lambda u: (1 - u) * mp.e ** ((1 - u) * Fmp(abs(ti)) + u * Fmp(abs(si)) - Fmp(abs((1 - u) * ti + u * si)))
            return (si - ti) ** 2 * mp.quad(f, [0, 0.25, 0.5, 0.75, 1])
        sup = max(1 + sum(al * inner(ti, si) for si, al in zip(taus, alphas)) for ti in taus)
        b6 = mp.pi ** 2 * sup
        b3 = 8 * mp.pi ** 2 * (1 + beta ** 2) * mp.e ** (beta * min(2.0, 2.0 / H if H > 0 else 2.0))
        flag = "ok" if (ctrue <= b6 * (1 + mp.mpf(10) ** (-6)) and b6 <= b3 * (1 + mp.mpf(10) ** (-6))) else "VIOLATION"
        if flag != "ok":
            ok = False
        print(f"   beta={beta:5.1f} H={H:3.1f} etas/beta={[round(e / beta, 2) for e in etas]} alpha={alphas}: "
              f"C_true={mp.nstr(ctrue, 6):>12s}  B6={mp.nstr(b6, 6):>12s}  B3={mp.nstr(b3, 6):>12s}  "
              f"log(C_true)/beta={float(mp.log(ctrue)) / beta:+.3f}  {flag}")
    print("   all cases consistent with the claim" if ok else "   SOME CASE VIOLATES THE CLAIM")


if __name__ == "__main__":
    which = sys.argv[1:] or ["a", "b", "c", "d"]
    if "a" in which:
        part_a()
    if "b" in which:
        part_b()
    if "c" in which:
        part_c()
    if "d" in which:
        part_d()
