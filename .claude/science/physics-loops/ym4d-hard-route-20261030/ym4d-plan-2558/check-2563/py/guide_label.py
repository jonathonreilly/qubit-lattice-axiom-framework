#!/usr/bin/env python3
"""Guide 1b of check 2563 (a guide, never a proof step).

Object. A discrete analogue of J's first challenge (J:18-24, outside Wilson):
a hidden sign with prior p of plus; given the sign, n independent three-state
sites x_i in {-1,0,1} with law proportional to exp(+-tau x); the input is the
indicator of plus; f = P(plus | x) = sigmoid(2 tau (s - s0)), s = sum x_i,
p/(1-p) = exp(-2 tau s0), s0 = the rounded mean of s under plus.
L_i projects, at fixed sign and other sites, onto the centred coordinate x_i.
(This is the model with the sign in the complement of the colour.)

Quantities: I = sum_i ||L_i f||^2, J = sum_{i != l} ||L_i L_l f||^2 (ordered),
U = sum_{k>=1} q_k <= ||f||^2 <= p.

Direction and failure criterion, fixed before the first run.
 J claims I >= c p sqrt(n), hence I/U -> infinity, J/I >= I/U - 1 -> infinity,
 and the share of I carried by degrees <= K tends to 0 for each fixed K.
 ADVERSE to that claim (in this analogue) if I/||f||^2 at n=4096 is less than
 4 times its value at n=64 (sqrt growth would give 8), or if J/I at n=4096 is
 below 4 times its value at n=64.
 Cross-check of the code: for n <= 7 brute-force enumeration of all
 components must reproduce I, J and the inequality I^2 <= U (I + J);
 mismatch > 1e-9 relative means the code is wrong and the run is void.
"""
import itertools
import numpy as np


def site_law(tau, sign):
    x = np.array([-1.0, 0.0, 1.0])
    w = np.exp(sign * tau * x)
    return x, w / w.sum()


def dist_sum(phi, m):
    """law of the sum of m iid sites, index s+m in 0..2m"""
    d = np.array([1.0])
    for _ in range(m):
        d = np.convolve(d, phi)
    return d


def fast(n, tau):
    """Returns I/p, J/p and ||f||^2/p. Everything is written as an expectation
    under plus, so that p itself (which underflows for large n) never appears:
    (1-p)/p * law_minus(s) = law_plus(s) * exp(-2 tau (s - s0)) for the sum of
    the sites that are integrated, and ||f||^2 = p E_plus[f].
    (Run 1 of this guide used p directly; it underflowed at n=4096 and its
    criterion line compared NaN. That run is void; see guide_label_run1_void.log.)
    """
    x, php = site_law(tau, +1)
    _, phm = site_law(tau, -1)
    s0 = round(n * float((x * php).sum()))

    def f(s):
        return np.where(s - s0 >= 0, 1 / (1 + np.exp(-2 * tau * np.abs(s - s0))),
                        np.exp(-2 * tau * np.abs(s - s0)) / (1 + np.exp(-2 * tau * np.abs(s - s0))))

    def stats(phi):
        mu = float((x * phi).sum())
        sd = np.sqrt(float(((x - mu) ** 2 * phi).sum()))
        return (x - mu) / sd

    ellp, ellm = stats(php), stats(phm)
    # one site: s1 = sum of the other n-1 sites
    d1 = dist_sum(php, n - 1)
    s1 = np.arange(-(n - 1), n).astype(float)
    cp = sum(php[a] * ellp[a] * f(s1 + x[a]) for a in range(3))
    Ip = float((d1 * cp * cp).sum())
    # minus sign: (1-p)/p * law_minus^{(n-1)}(s1) = d1 * exp(-2 tau (s1 - s0));
    # write f(s1+x) = exp(2 tau (s1-s0)) * g for s1 < s0 to keep everything bounded
    dlt = s1 - s0
    neg = dlt < 0
    cm = sum(phm[a] * ellm[a] * f(s1 + x[a]) for a in range(3))
    gm = sum(phm[a] * ellm[a] * np.exp(2 * tau * x[a]) / (1 + np.exp(2 * tau * (np.minimum(dlt, 0) + x[a]))) for a in range(3))
    wm = np.where(neg, np.exp(2 * tau * np.minimum(dlt, 0)) * gm * gm, np.exp(-2 * tau * np.maximum(dlt, 0)) * cm * cm)
    Im = float((d1 * wm).sum())
    I_over_p = n * (Ip + Im)
    # two sites
    d2 = dist_sum(php, n - 2)
    s2 = np.arange(-(n - 2), n - 1).astype(float)
    cp2 = sum(php[a] * ellp[a] * php[b] * ellp[b] * f(s2 + x[a] + x[b]) for a in range(3) for b in range(3))
    Jp = float((d2 * cp2 * cp2).sum())
    dlt2 = s2 - s0
    neg2 = dlt2 < 0
    cm2 = sum(phm[a] * ellm[a] * phm[b] * ellm[b] * f(s2 + x[a] + x[b]) for a in range(3) for b in range(3))
    gm2 = sum(phm[a] * ellm[a] * phm[b] * ellm[b] * np.exp(2 * tau * (x[a] + x[b])) / (1 + np.exp(2 * tau * (np.minimum(dlt2, 0) + x[a] + x[b])))
              for a in range(3) for b in range(3))
    wm2 = np.where(neg2, np.exp(2 * tau * np.minimum(dlt2, 0)) * gm2 * gm2, np.exp(-2 * tau * np.maximum(dlt2, 0)) * cm2 * cm2)
    Jm = float((d2 * wm2).sum())
    J_over_p = n * (n - 1) * (Jp + Jm)
    d0 = dist_sum(php, n)
    s = np.arange(-n, n + 1).astype(float)
    f2_over_p = float((d0 * f(s)).sum())
    log10p = -np.log10(1 + np.exp(min(2 * tau * s0, 700.0))) if 2 * tau * s0 < 700 else -2 * tau * s0 / np.log(10)
    return dict(n=n, log10p=log10p, I=I_over_p, J=J_over_p, f2=f2_over_p)


def brute(n, tau):
    x, php = site_law(tau, +1)
    _, phm = site_law(tau, -1)
    s0 = round(n * float((x * php).sum()))
    p = 1 / (1 + np.exp(2 * tau * s0))
    shape = (2,) + (3,) * n
    P = np.ones(shape)
    S = np.zeros(shape)
    ells = []
    for i in range(n):
        shp = [1] * (n + 1)
        shp[i + 1] = 3
        S = S + x.reshape(shp)
    for sign_idx, (phi, pt) in enumerate(((php, p), (phm, 1 - p))):
        sl = [slice(None)] * (n + 1)
        sl[0] = sign_idx
        w = pt * np.ones((3,) * n)
        for i in range(n):
            shp = [1] * n
            shp[i] = 3
            w = w * phi.reshape(shp)
        P[tuple(sl)] = w
    for i in range(n):
        e = np.zeros(shape)
        for sign_idx, phi in enumerate((php, phm)):
            mu = float((x * phi).sum())
            sd = np.sqrt(float(((x - mu) ** 2 * phi).sum()))
            shp = [1] * n
            shp[i] = 3
            sl = [slice(None)] * (n + 1)
            sl[0] = sign_idx
            e[tuple(sl)] = ((x - mu) / sd).reshape(shp) * np.ones((3,) * n)
        ells.append(e)
    f = 1 / (1 + np.exp(-2 * tau * (S - s0)))

    def cexp(F, ax):
        return (F * P).sum(axis=ax, keepdims=True) / P.sum(axis=ax, keepdims=True) * np.ones(shape)

    def L(i, F):
        return ells[i] * cexp(ells[i] * F, i + 1)

    q = np.zeros(n + 1)
    for k in range(n + 1):
        for A in itertools.combinations(range(n), k):
            out = f.copy()
            for i in range(n):
                LF = L(i, out)
                out = LF if i in A else out - LF
            q[k] += float((P * out * out).sum())
    I = sum(k * q[k] for k in range(n + 1))
    J = sum(k * (k - 1) * q[k] for k in range(n + 1))
    U = q[1:].sum()
    return dict(I=I, J=J, U=U, q=q, f2=float((P * f * f).sum()), p=p)


def main():
    tau = 0.4
    print(f"tau = {tau}")
    print("cross-check against brute force:")
    ok = True
    for n in (3, 5, 7):
        a, b = fast(n, tau), brute(n, tau)
        eI = abs(a["I"] * b["p"] - b["I"]) / b["I"]
        eJ = abs(a["J"] * b["p"] - b["J"]) / b["J"]
        ef = abs(a["f2"] * b["p"] - b["f2"]) / b["f2"]
        cs = b["I"] ** 2 - b["U"] * (b["I"] + b["J"])
        ok &= eI < 1e-9 and eJ < 1e-9 and ef < 1e-9 and cs <= 1e-12
        share = [sum(k * b["q"][k] for k in range(1, K + 1)) / b["I"] for K in (1, 2)]
        print(f"  n={n}: rel err I {eI:.1e}, J {eJ:.1e}, ||f||^2 {ef:.1e}; I^2-U(I+J) = {cs:.2e}; "
              f"I/U = {b['I']/b['U']:.4f}; sum q_k - ||f||^2 = {b['q'].sum()-b['f2']:.1e}; share of I through K=1,2: {share[0]:.4f}, {share[1]:.4f}")
    print("  code " + ("agrees with brute force" if ok else "DISAGREES: run void"))
    print("growth (I/||f||^2 is a lower bound for I/U; K ||f||^2/I bounds the share of I through degree K):")
    print("      n     log10 p      I/p   I/||f||^2      J/I   bound on share K=4")
    rows = {}
    for n in (4, 16, 64, 256, 1024, 4096):
        r = fast(n, tau)
        rows[n] = r
        print(f"  {n:5d}  {r['log10p']:10.2f}  {r['I']:7.4f}  {r['I']/r['f2']:10.4f}  {r['J']/r['I']:9.4f}  {min(1.0, 4*r['f2']/r['I']):.4f}")
    g1 = (rows[4096]["I"] / rows[4096]["f2"]) / (rows[64]["I"] / rows[64]["f2"])
    g2 = (rows[4096]["J"] / rows[4096]["I"]) / (rows[64]["J"] / rows[64]["I"])
    print(f"ratio n=4096 / n=64: I/||f||^2 grows by {g1:.3f}, J/I by {g2:.3f} (sqrt growth = 8)")
    if not (np.isfinite(g1) and np.isfinite(g2)):
        print("criterion: VOID (non-finite value)")
    else:
        print("criterion: " + ("ADVERSE to the challenge claim in this analogue" if (g1 < 4 or g2 < 4) else "not adverse"))


if __name__ == "__main__":
    main()
