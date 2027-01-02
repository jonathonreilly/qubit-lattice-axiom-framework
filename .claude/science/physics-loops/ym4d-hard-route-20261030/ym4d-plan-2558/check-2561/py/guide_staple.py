#!/usr/bin/env python3
"""
Guide 1 of check Ic (FINISH row 2561).  A GUIDE, never a proof step.

Object: the exact three-link law (25) of run I,
    density  ~  exp( beta * ( s.x + b1.y + b2.z + x.(y+z) ) )  dx dy dz   on (S^3)^3, Haar probability,
and the one-link quantities at the moving staple  w = s + y + z,  kappa = beta |w|,  e = w/|w|:
    ||D F||^2  = variance of F under mu_w(dx) ~ exp(beta w.x) dx,
    ||L F||^2  = squared projection on the transverse linear functions v.x, v perp w  (the angular test),
    ||P1 F||^2 = squared projection on all centred ambient linear functions.
Everything at fixed (y,z) is in closed form through I_1, I_2, I_3 (no quadrature);
(y,z) are drawn from their exact marginal m_0 by:  x from a von Mises-Fisher proposal with an
importance weight equal to the exact remaining factor, then y, z exactly from their
von Mises-Fisher laws given x.  No Markov chain.

DECLARED BEFORE THE FIRST RUN (direction and failure criterion):

 Part A (moving staple, aligned exterior  s = 4 e0, b1 = b2 = 5 e0;  F = (e1.x)^2).
   R(beta) = E_{m0} ||L F||^2 / E_{m0} ||D F||^2.
   At the frozen staple y = z = e0 the response is exactly 0 (printed).
   My Gaussian-limit calculation predicts R(beta) -> 2/19 = 0.105263... as beta -> infinity
   (tilt variance 1/17 in scaled units; ratio 4v/(2+4v)).
   ADVERSE to (26) of I if  R(256) < 0.5 * (2/19)  or  R(256) < R(64)/1.5.
   ADVERSE to my own calculation if |R(1024) - 2/19| > 0.01.

 Part B (nearly missing direction, exterior s = 4 e0, b1 = 5 e1, b2 = -5 e1).
   F1 = (e1.x)^2 (the direction both time staples point along), F2 = (e2.x)^2.
   Direction declared: R_1 is much smaller than R_2 (the tangent matrix B has eigenvalue about 1/13
   along e1 and 2 along e2), and both stay bounded away from 0 as beta grows.
   ADVERSE to my reading of section 2 of I if R_1(256) > R_2(256).

 Part C (small total staple, exterior s = 0, b1 = 5 e0, b2 = -5 e0, where y+z = 0 is possible).
   rho_alpha(F) = int_{|w|<alpha} m0 ||P1 F||^2 / int m0 ||D F||^2   (the ratio bounded in (27) for m = 1).
   F = e0.x and e1.x (linear), and F = exp(gamma (e0.x - 1)) (a bump at e0, where the mass of mu_w is
   exponentially small on the dominant configurations), gamma/beta in {1/8, 1/2, 2}.
   For the bumps (y,z) are drawn from the law weighted by E_w[F^2] (exact inverse-CDF draw of x from
   F^2 times its marginal, then y, z given x), so that the configurations carrying the variance of F
   are sampled; a smoke run with a von Mises-Fisher proposal instead had a collapsed effective sample
   size at gamma = beta/8 and was replaced before the recorded run.
   (27) predicts rho_alpha small for small alpha and large beta, for EVERY F.
   ADVERSE to (27) if for some tested F  rho_{0.05}(256) > 0.5,  or rho_{0.05} increases from
   beta = 64 to beta = 256 by more than a factor 2 while above 0.05.
   The mean of |w| under m0 is printed: my reading is that small |w| is depleted (|w| near 0.4).
"""
import sys, math
import numpy as np
from scipy.special import ive

rng = np.random.default_rng(2561)
E0 = np.array([1.0, 0, 0, 0]); E1 = np.array([0, 1.0, 0, 0]); E2 = np.array([0, 0, 1.0, 0])


def bessel_ratios(k):
    """A = I2/I1, B3 = I3/I2 for k >= 0 (arrays), stable at small and large k."""
    k = np.asarray(k, dtype=float)
    small = k < 1e-4
    ks = np.where(small, 1.0, k)
    i1 = ive(1, ks); i2 = ive(2, ks); i3 = ive(3, ks)
    A = np.where(small, k / 4.0, i2 / i1)
    B3 = np.where(small, k / 6.0, i3 / i2)
    return A, B3


def logZ(k):
    """log of Z(k) = int exp(k e.x) dHaar(x) on S^3 = 2 I_1(k)/k."""
    k = np.asarray(k, dtype=float)
    small = k < 1e-6
    ks = np.where(small, 1.0, k)
    return np.where(small, k * k / 8.0, np.log(2.0 * ive(1, ks) / ks) + ks)


def radial(kappa):
    """radial moments of mu_w: A=E cos, s2=E sin^2, s4=E sin^4, cs12=E cos sin^2."""
    A, B3 = bessel_ratios(kappa)
    small = kappa < 1e-4
    ks = np.where(small, 1.0, kappa)
    s2 = np.where(small, 0.75, 3.0 * A / ks)
    s4 = np.where(small, 0.625, 15.0 * A * B3 / (ks * ks))
    cs12 = s2 * B3
    return A, s2, s4, cs12


def sample_vmf(K):
    """exact samples x on S^3 with density ~ exp(K.x) dHaar; K has shape (N,4)."""
    N = K.shape[0]
    kap = np.linalg.norm(K, axis=1)
    t = np.empty(N)
    todo = np.arange(N)
    while todo.size:
        k = kap[todo]
        big = k >= 1.0
        g = np.empty(todo.size); acc = np.zeros(todo.size, dtype=bool)
        nb = int(big.sum())
        if nb:
            gg = rng.gamma(1.5, 1.0 / k[big])            # density ~ g^{1/2} exp(-k g)
            ok = (gg <= 2.0) & (rng.random(nb) < np.sqrt(np.clip(1.0 - gg / 2.0, 0.0, 1.0)))
            g[big] = gg; acc[big] = ok
        ns = todo.size - nb
        if ns:
            tt = 2.0 * rng.beta(1.5, 1.5, ns) - 1.0     # density ~ sqrt(1-t^2)
            ok = rng.random(ns) < np.exp(k[~big] * (tt - 1.0))
            g[~big] = 1.0 - tt; acc[~big] = ok
        t[todo[acc]] = 1.0 - g[acc]
        todo = todo[~acc]
    pole = np.where(kap[:, None] > 0, K / np.maximum(kap, 1e-300)[:, None], E0[None, :])
    v = rng.standard_normal((N, 4))
    v -= (v * pole).sum(1)[:, None] * pole
    v /= np.linalg.norm(v, axis=1)[:, None]
    return t[:, None] * pole + np.sqrt(np.clip(1.0 - t * t, 0.0, 1.0))[:, None] * v


def draw(beta, s, b1, b2, p, N):
    """(y,z) from the exact marginal m0 with importance weights W; proposal x ~ vMF(beta p)."""
    x = sample_vmf(np.tile(beta * p, (N, 1)))
    lw = beta * (x @ (s - p)) + logZ(beta * np.linalg.norm(b1 + x, axis=1)) \
        + logZ(beta * np.linalg.norm(b2 + x, axis=1))
    W = np.exp(lw - lw.max())
    y = sample_vmf(beta * (b1 + x)); z = sample_vmf(beta * (b2 + x))
    return x, y, z, W


def staple(beta, s, y, z):
    w = s + y + z
    wn = np.linalg.norm(w, axis=1)
    e = w / np.maximum(wn, 1e-300)[:, None]
    return wn, beta * wn, e


def square_stats(kappa, a):
    """F = (u.x)^2, a = u.e:  returns Var_w(F), ||L F||^2."""
    A, s2, s4, cs12 = radial(kappa)
    c2 = 1.0 - s2; c4 = 1.0 - 2.0 * s2 + s4; cs22 = s2 - s4
    a2 = a * a; t2 = 1.0 - a2
    m1 = a2 * c2 + t2 * s2 / 3.0
    m2 = a2 * a2 * c4 + 2.0 * a2 * t2 * cs22 + t2 * t2 * s4 / 5.0
    return m2 - m1 * m1, (4.0 / 3.0) * a2 * t2 * cs12 ** 2 / s2


def ess(W):
    return W.sum() ** 2 / (W * W).sum()


def wmean(W, v):
    return (W * v).sum() / W.sum()


def boot(W, num, den, nb=200):
    """bootstrap standard error of sum(W num)/sum(W den)."""
    n = W.size; out = np.empty(nb)
    for i in range(nb):
        idx = rng.integers(0, n, n)
        out[i] = (W[idx] * num[idx]).sum() / (W[idx] * den[idx]).sum()
    return out.std()


def part_A(N):
    print("== Part A: aligned exterior s=4e0, b1=b2=5e0; F=(e1.x)^2 ==")
    s = 4 * E0; b1 = 5 * E0; b2 = 5 * E0; p = (4 + 10.0 / 6.0) * E0
    v0, l0 = square_stats(np.array([6.0 * 64]), np.array([0.0]))
    print(f"frozen staple y=z=e0 (beta=64): ||L F||^2 = {l0[0]:.3e}, Var = {v0[0]:.6e}")
    print(f"prediction for the limit: 2/19 = {2/19:.6f}")
    res = {}
    for beta in (8, 16, 32, 64, 128, 256, 512, 1024):
        x, y, z, W = draw(beta, s, b1, b2, p, N)
        wn, kappa, e = staple(beta, s, y, z)
        var, lin = square_stats(kappa, e[:, 1])
        R = (W * lin).sum() / (W * var).sum()
        se = boot(W, lin, var)
        res[beta] = R
        print(f"beta={beta:5d}  R={R:.5f} +- {se:.5f}   ESS/N={ess(W)/N:.3f}   mean|w|={wmean(W, wn):.4f}"
              f"   17*kappa*Var(tilt_1)={17*wmean(W, kappa*e[:,1]**2):.4f}")
    print("criterion A1 (adverse to (26) if True):",
          (res[256] < 0.5 * 2 / 19) or (res[256] < res[64] / 1.5))
    print("criterion A2 (adverse to my Gaussian value if True):", abs(res[1024] - 2 / 19) > 0.01)
    return res


def part_B(N):
    print("== Part B: exterior s=4e0, b1=5e1, b2=-5e1; F1=(e1.x)^2, F2=(e2.x)^2 ==")
    s = 4 * E0; b1 = 5 * E1; b2 = -5 * E1; p = 4 * E0
    res = {}
    for beta in (16, 64, 256, 1024):
        x, y, z, W = draw(beta, s, b1, b2, p, N)
        wn, kappa, e = staple(beta, s, y, z)
        v1, l1 = square_stats(kappa, e[:, 1]); v2, l2 = square_stats(kappa, e[:, 2])
        R1 = (W * l1).sum() / (W * v1).sum(); R2 = (W * l2).sum() / (W * v2).sum()
        ey = wmean(W, (e * y).sum(1)); lamin = wmean(W, 2 - (y[:, 1] - (e * y).sum(1) * e[:, 1]) ** 2
                                                  - (z[:, 1] - (e * z).sum(1) * e[:, 1]) ** 2)
        res[beta] = (R1, R2)
        print(f"beta={beta:5d}  R1={R1:.5f} +- {boot(W, l1, v1):.5f}  R2={R2:.5f} +- {boot(W, l2, v2):.5f}"
              f"  ESS/N={ess(W)/N:.3f}  mean|w|={wmean(W, wn):.4f}  mean e.y={ey:.4f}"
              f"  mean <e1,B e1>~{lamin:.4f}")
    print("criterion B (adverse to my reading if True):", res[256][0] > res[256][1])
    return res


def exp_stats(kappa, e, gamma, u):
    """F = exp(gamma (u.x - 1)): returns Var/E[F^2] and ||P1 F||^2/E[F^2], ||L F||^2/E[F^2]."""
    A, s2, s4, cs12 = radial(kappa)
    k1 = kappa[:, None] * e + gamma * u[None, :]; k2 = kappa[:, None] * e + 2 * gamma * u[None, :]
    n1 = np.linalg.norm(k1, axis=1); n2 = np.linalg.norm(k2, axis=1)
    lr = 2 * logZ(n1) - logZ(n2) - logZ(kappa)          # log( E[F]^2 / E[F^2] )
    r = np.exp(np.minimum(lr, 0.0))
    A1, _ = bessel_ratios(n1)
    c = A1[:, None] * k1 / np.maximum(n1, 1e-300)[:, None] - A[:, None] * e   # Cov(F,x)/E[F]
    ce = (c * e).sum(1); ct2 = np.clip((c * c).sum(1) - ce * ce, 0.0, None)
    vr = np.clip(1.0 - s2 - A * A, 1e-300, None)        # Var(cos phi)
    sig2 = s2 / 3.0                                     # transverse variance per direction
    lin = r * ct2 / sig2
    return 1.0 - r, r * ce * ce / vr + lin, lin


def sample_axis(beta, gamma, N, G=800001):
    """exterior C only: x with density ~ exp(2 gamma e0.x) Z(beta|5e0+x|) Z(beta|-5e0+x|) dHaar,
    by inverse CDF in t = e0.x on a fine grid (density in t carries the factor sqrt(1-t^2))."""
    t = np.linspace(-1.0, 1.0, G)
    ld = 0.5 * np.log(np.clip(1.0 - t * t, 1e-300, None)) + 2.0 * gamma * t \
        + logZ(beta * np.sqrt(26.0 + 10.0 * t)) + logZ(beta * np.sqrt(26.0 - 10.0 * t))
    d = np.exp(ld - ld.max())
    cdf = np.concatenate(([0.0], np.cumsum(0.5 * (d[1:] + d[:-1]))))
    cdf /= cdf[-1]
    tt = np.interp(rng.random(N), cdf, t)
    v = rng.standard_normal((N, 4)); v[:, 0] = 0.0
    v /= np.linalg.norm(v, axis=1)[:, None]
    return tt[:, None] * E0[None, :] + np.sqrt(np.clip(1.0 - tt * tt, 0.0, 1.0))[:, None] * v


def part_C(N):
    print("== Part C: small total staple; exterior s=0, b1=5e0, b2=-5e0 ==")
    s = 0 * E0; b1 = 5 * E0; b2 = -5 * E0
    alphas = (0.05, 0.1, 0.2, 0.4)
    out = {}
    for beta in (16, 64, 256):
        # linear F: (y,z) from m0 itself
        x, y, z, W = draw(beta, s, b1, b2, 0 * E0, N)
        wn, kappa, e = staple(beta, s, y, z)
        A, s2, s4, cs12 = radial(kappa)
        vr = np.clip(1.0 - s2 - A * A, 0.0, None); sig2 = s2 / 3.0
        print(f"beta={beta:4d}  m0: ESS/N={ess(W)/N:.3f}  mean|w|={wmean(W, wn):.4f}"
              f"  m0-mass(|w|<0.05,0.1,0.2,0.4)="
              + ", ".join(f"{wmean(W, (wn < al).astype(float)):.2e}" for al in alphas))
        for name, u in (("e0.x", E0), ("e1.x", E1)):
            a = e @ u
            var = a * a * vr + (1 - a * a) * sig2
            rho = [(W * var * (wn < al)).sum() / (W * var).sum() for al in alphas]
            out[(beta, name)] = rho
            print(f"           F={name:5s}: rho_alpha = " + ", ".join(f"{r_:.3e}" for r_ in rho))
        # bump F = exp(gamma (e0.x - 1)): (y,z) from the F^2-tilted law
        for ratio in (0.125, 0.5, 2.0):
            gamma = ratio * beta
            xp = sample_axis(beta, gamma, N)             # exact draw from F^2 x (marginal of x)
            Wb = np.ones(N)
            yb = sample_vmf(beta * (b1 + xp)); zb = sample_vmf(beta * (b2 + xp))
            wnb, kb, eb = staple(beta, s, yb, zb)
            dvar, p1, lin = exp_stats(kb, eb, gamma, E0)
            den = (Wb * dvar).sum()
            rho = [(Wb * p1 * (wnb < al)).sum() / den for al in alphas]
            tot = (Wb * p1).sum() / den
            out[(beta, f"bump{ratio}")] = rho
            print(f"           F=bump gamma={ratio}*beta: ESS/N={ess(Wb)/N:.3f} mean|w|={wmean(Wb, wnb):.4f}"
                  f" mean kappa={wmean(Wb, kb):.2f}  rho_alpha = " + ", ".join(f"{r_:.3e}" for r_ in rho)
                  + f"  (all w: {tot:.3e})")
    bad = False
    for key in [k for k in out if k[0] == 256]:
        r256 = out[key][0]; r64 = out[(64, key[1])][0]
        if r256 > 0.5 or (r256 > 0.05 and r256 > 2 * r64):
            bad = True
    print("criterion C (adverse to (27) if True):", bad)
    return out


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    print(f"guide_staple.py  N={N}  numpy seed 2561")
    part_A(N); part_B(N); part_C(N)
