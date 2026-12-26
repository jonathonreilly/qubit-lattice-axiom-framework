#!/usr/bin/env python3
"""Guide 4 of check 2563 (a guide, never a proof step).

Object. (J1)-(J2) (J:43-69) on the actual SU(2) pair law of one link x and its
copy y toward the mark,
        exp{beta [a.x + b.y + x.y]} dx dy,   a = -alpha e0, b = gamma e0,
for product inputs g = prod_i h(y_i) on m independent pairs.  Per site, with
K h = E[h | x] and L the transverse linear projection at field a + y:
        n0 = ||h||^2,  s = ||K h||^2,  t1 = ||L K h||^2.
(J2) says  s + t1 <= n0  (so t1 <= n0 - s, the one-step loss of that site).
For the product on m sites the degree law of G = prod K h is binomial(m, pi),
pi = t1/s, times s^m, and (J1) reads
        [(s + t1)^m - s^m] / [n0^m - s^m] <= 1.
Two inputs: h = c.y with c orthogonal to e0 ("transverse"), and
h = y_0 - E y_0 ("zonal").  For both, E[y | x] = beta sigma^2(beta|b+x|) (b+x).

Direction and failure criterion, fixed before the first run.
 ADVERSE to (J2), hence to (J1), if s + t1 > n0 (1 + 1e-6) at any tested
 exterior, coupling or input.
 VOID for a row if the two marginal quadratures disagree: the value of
 E[h^2] computed from the y-marginal and from the x-marginal (through the
 conditional second moment) must agree to 1e-6 relative.
 Printed for the reading "large degree at small total weight": for m sites,
 J/I of the direct part, and I and J in units of the loss ||g - G||^2.
 (J1) implies J/loss <= 2 for every m, while J/I = (m-1) pi is unbounded.
"""
import numpy as np
from guide_angular import gl, cgl, logZ, sigma2, polar_nodes


def marginals(alpha, gamma, beta):
    ph, wp = cgl(600, 6, 1e-12, np.pi - 1e-12)
    lx = 2 * np.log(np.sin(ph)) - beta * alpha * np.cos(ph) \
        + logZ(beta * np.sqrt(np.maximum(gamma ** 2 + 1 + 2 * gamma * np.cos(ph), 0)))
    wx = np.exp(lx - lx.max()) * wp
    wx /= wx.sum()
    ly = 2 * np.log(np.sin(ph)) + beta * gamma * np.cos(ph) \
        + logZ(beta * np.sqrt(np.maximum(alpha ** 2 + 1 - 2 * alpha * np.cos(ph), 0)))
    wy = np.exp(ly - ly.max()) * wp
    wy /= wy.sum()
    return ph, wx, wy


def one_site(alpha, gamma, beta, kind):
    ph, wx, wy = marginals(alpha, gamma, beta)
    x0 = np.cos(ph)
    bx = np.sqrt(np.maximum(gamma ** 2 + 1 + 2 * gamma * x0, 1e-300))   # |b + x|
    s2x = sigma2(beta * bx)
    if kind == "transverse":
        Gx = beta * s2x                                   # F = G(phi0) (c.x)
        n0 = (wy * np.sin(ph) ** 2).sum() / 3
        s = (wx * Gx ** 2 * np.sin(ph) ** 2).sum() / 3
        cm2 = np.sin(ph) ** 2 / (3 * bx ** 2)             # average of (c.m)^2
        n0_x = (wx * (cm2 * (1 - 3 * s2x) + (1 - cm2) * s2x)).sum()
        mean = 0.0
    else:
        Fx = beta * s2x * (gamma + x0)                     # E[y_0 | x]
        mean = (wx * Fx).sum()
        ey0 = (wy * np.cos(ph)).sum()
        n0 = (wy * np.cos(ph) ** 2).sum() - ey0 ** 2
        s = (wx * Fx ** 2).sum() - mean ** 2
        m02 = (gamma + x0) ** 2 / bx ** 2
        n0_x = (wx * (m02 * (1 - 3 * s2x) + (1 - m02) * s2x)).sum() - mean ** 2
        # note: mean equals E y_0 by the tower rule
    void = abs(n0 - n0_x) > 1e-6 * max(n0, 1e-300)
    # t1 = E_y ||L F||^2, by quadrature over y (angle r), then over x given y
    keep = wy > 1e-16 * wy.max()
    rr, wr = ph[keep], wy[keep]
    # thin the r nodes for speed: integrate with a coarser composite rule on the kept range
    rlo, rhi = rr[0], rr[-1]
    rq, wq = cgl(24, 10, rlo, rhi)
    ly = 2 * np.log(np.sin(rq)) + beta * gamma * np.cos(rq) \
        + logZ(beta * np.sqrt(np.maximum(alpha ** 2 + 1 - 2 * alpha * np.cos(rq), 0)))
    wq = np.exp(ly - ly.max()) * wq
    wq /= wq.sum()
    cc, wc = gl(48, -1.0, 1.0)
    wc = wc / 2
    t1 = 0.0
    for r, wgt in zip(rq, wq):
        w0, w3 = np.cos(r) - alpha, np.sin(r)
        wn = np.hypot(w0, w3)
        kap = beta * wn
        h0, h3 = w0 / wn, w3 / wn
        p, wpn = polar_nodes(kap, 96)
        P, C = np.meshgrid(p, cc, indexing="ij")
        W = wpn[:, None] * wc[None, :]
        xx0 = np.clip(h0 * np.cos(P) - h3 * np.sin(P) * C, -1, 1)
        bxx = np.sqrt(np.maximum(gamma ** 2 + 1 + 2 * gamma * xx0, 1e-300))
        s2 = sigma2((beta * bxx).ravel()).reshape(bxx.shape)
        sig = sigma2(kap)[0]
        if kind == "transverse":
            G = beta * s2
            A = (W * np.sin(P) ** 2 * (1 - C ** 2) / 2 * G).sum()
            B = (W * np.sin(P) * C * (h3 * np.cos(P) + h0 * np.sin(P) * C) * G).sum()
            t1 += wgt * (2 * A * A + B * B) / (3 * sig)
        else:
            F = beta * s2 * (gamma + xx0) - mean
            V = (W * np.sin(P) * C * F).sum()
            t1 += wgt * V * V / sig
    return n0, s, t1, void


def main():
    cfgs = [(1.0, 5.0), (0.9, 5.0), (5 / 6, 5.0), (1.0, 1.0), (0.0, 0.0), (3.0, 2.0), (5.0, 5.0), (0.5, 0.2), (0.0, 5.0)]
    worst = -np.inf
    anyvoid = False
    best = None
    print("kind        alpha gamma  beta      n0          s=||Kh||^2    t1=||LKh||^2   (s+t1)/n0   t1/n0     check")
    for kind in ("transverse", "zonal"):
        for alpha, gamma in cfgs:
            for beta in (1, 4, 16, 64, 256):
                n0, s, t1, void = one_site(alpha, gamma, beta, kind)
                anyvoid |= void
                ratio = (s + t1) / n0
                if not void:
                    worst = max(worst, ratio)
                    if best is None or t1 / n0 > best[0]:
                        best = (t1 / n0, kind, alpha, gamma, beta, n0, s, t1)
                print(f"{kind:11s} {alpha:5.3f} {gamma:5.2f} {beta:5d}  {n0:.6e}  {s:.6e}  {t1:.6e}   {ratio:.6f}   {t1/n0:.6f}  {'VOID' if void else 'ok'}")
    print(f"largest (s + t1)/n0 over all rows: {worst:.6f} (must be <= 1); largest t1/n0: {best[0]:.6f} (hand bound 1/4)")
    _, kind, alpha, gamma, beta, n0, s, t1 = best
    pi = t1 / s
    print(f"product input on m sites at the row with the largest t1/n0 ({kind}, alpha={alpha:.3f}, gamma={gamma}, beta={beta}): pi = t1/s = {pi:.6f}, n0/s = {n0/s:.6f}")
    print("        m      J/I=(m-1)pi     (J1) ratio      I/loss        J/loss      share of ||g||^2 kept, s^m/n0^m")
    for m in (1, 2, 5, 10, 30, 100, 1000, 10000):
        den = np.expm1(m * np.log(n0 / s))
        j1 = np.expm1(m * np.log1p(pi)) / den if np.isfinite(den) else np.exp(m * (np.log1p(pi) - np.log(n0 / s)))
        iloss = m * pi / den if np.isfinite(den) else 0.0
        jloss = m * (m - 1) * pi ** 2 / den if np.isfinite(den) else 0.0
        print(f"   {m:6d}   {(m-1)*pi:12.4f}   {j1:.6e}   {iloss:.6e}   {jloss:.6e}   {np.exp(-m*np.log(n0/s)):.3e}")
    adverse = worst > 1 + 1e-6
    print("criterion: " + ("ADVERSE" if adverse else "not adverse") + ("; some rows VOID" if anyvoid else ""))


if __name__ == "__main__":
    main()
