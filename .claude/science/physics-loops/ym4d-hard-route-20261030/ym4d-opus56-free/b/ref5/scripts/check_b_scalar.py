#!/usr/bin/env python3
"""Referee 5, check B.  Scalar formulas used in sections 641, 655 and 659.

1. (2349): inf over random twists and very different sides of det Delta_theta / (lambda_theta det' Delta_0).
2. (2396): exact lattice combination 2 Phi^mag(R s; K s) - Phi^mag(2R s; K s) against
   the sum of 2 log((1+u)/(1-u)), u = exp(-R omega), and its limit s -> infinity.
3. size of the sum of (2396): ratio to sqrt(R) exp(-pi R/n), for n = 2..5.
4. (2399) and the induction of Theorem 1130 on families Z(t;L) that are traces in both readings.
"""
import numpy as np

rng = np.random.default_rng(5)


def spec1(l, th):
    return 2 - 2 * np.cos((2 * np.pi * np.arange(l) + th) / l)


def spec(l, th):
    e = [spec1(a, t) for a, t in zip(l, th)]
    return (e[0][:, None, None, None] + e[1][None, :, None, None]
            + e[2][None, None, :, None] + e[3][None, None, None, :]).ravel()


def part1():
    worst = 1e9; arg = None
    for k in range(4000):
        l = rng.choice([4, 5, 6, 8, 12, 16, 24], size=4)
        if rng.random() < .3:
            l[rng.integers(4)] = rng.choice([48, 96])
        if np.prod(l.astype(float)) > 4e5:
            continue
        th = rng.uniform(-np.pi, np.pi, 4) * 10 ** rng.uniform(-3, 0, 4) * (rng.random(4) < .7)
        if not np.any(th):
            continue
        lam = np.sum(4 * np.sin(th / (2 * l)) ** 2)
        a = np.log(spec(l, th)).sum()
        s0 = np.sort(spec(l, np.zeros(4)))[1:]
        r = a - np.log(s0).sum() - np.log(lam)
        if r < worst:
            worst = r; arg = (tuple(int(x) for x in l), th)
    print(f"(2349): min over samples of det_theta/(lambda det'_0) = {np.exp(worst):.4f} at sides {arg[0]}")


def logdet_theta(T, sides, th):
    """log det of Delta_theta on T x sides, trivial twist in time, by the dispersion"""
    e = (spec1(sides[0], th[0])[:, None, None] + spec1(sides[1], th[1])[None, :, None]
         + spec1(sides[2], 0.0)[None, None, :]).ravel()
    E = 2 * np.arcsinh(np.sqrt(e) / 2)
    return (T * E + 2 * np.log1p(-np.exp(-T * E))).sum()


def direct(T, sides, th):
    return np.log(spec((T,) + tuple(sides), (0.0, th[0], th[1], 0.0))).sum()


def cont(n, R, K, jm=6):
    j = np.arange(-jm, jm + 1); j3 = np.arange(-40 * max(1, int(K)), 40 * max(1, int(K)) + 1)
    tot = 0.0
    for a in range(n):
        for b in range(n):
            if (a, b) == (0, 0):
                continue
            w = np.sqrt((((2 * np.pi * j + 2 * np.pi * a / n) / 2) ** 2)[:, None, None]
                        + (((2 * np.pi * j + 2 * np.pi * b / n) / 2) ** 2)[None, :, None]
                        + ((2 * np.pi * j3 / K) ** 2)[None, None, :])
            u = np.exp(-R * w)
            tot += (2 * (np.log1p(u) - np.log1p(-u))).sum()
    return tot


def part2():
    # consistency of the dispersion formula with the determinant itself
    d = 0
    for th in [(np.pi, 0.0), (np.pi, np.pi), (2 * np.pi / 3, 4 * np.pi / 3)]:
        d = max(d, abs(direct(6, (4, 4, 5), th) - logdet_theta(6, (4, 4, 5), th)))
    print(f"dispersion formula for det Delta_theta: max diff {d:.1e}")
    for n, R, K in [(2, 1, 2), (2, 2, 4), (3, 2, 4)]:
        c = cont(n, R, K)
        out = []
        for s in (4, 8, 16, 32):
            tot = 0.0
            for a in range(n):
                for b in range(n):
                    if (a, b) == (0, 0):
                        continue
                    th = (2 * np.pi * a / n, 2 * np.pi * b / n)
                    sides = (2 * s, 2 * s, K * s)
                    # -2 log det(R) + log det(2R); terms linear in time cancel
                    tot += -2 * logdet_theta(R * s, sides, th) + logdet_theta(2 * R * s, sides, th)
            out.append(tot)
        print(f"(2396) n={n} R={R} K={K}: lattice s=4,8,16,32: " + " ".join(f"{x:.6f}" for x in out) + f"   continuum sum {c:.6f}")


def part3():
    for n in (2, 3, 4, 5):
        m = np.pi / n
        row = []
        for R in (8, 16, 32, 64, 128):
            row.append(cont(n, R, 2 * R, jm=2) / (np.sqrt(R) * np.exp(-m * R)))
        print(f"n={n}: sum/(sqrt(R) e^(-pi R/n)) at K=2R, R=8..128: " + " ".join(f"{x:.4f}" for x in row))


def part4():
    # free 1+1 dimensional lattice fields of random masses and small multiplicities: Z(t;L)=prod det^(-1/2)
    # is a trace of positive transfers in both directions.  g(t;L) = sum_p L(t E_p).
    def g(t, L, ms):
        k = 2 * np.pi * np.arange(L) / L; tot = 0
        for m2 in ms:
            E = 2 * np.arcsinh(np.sqrt(m2 + 2 - 2 * np.cos(k)) / 2)
            tot -= np.log1p(-np.exp(-t * E)).sum()
        return tot
    worst = 1e9
    for _ in range(4000):
        ms = 10 ** rng.uniform(-6, 1, rng.integers(1, 4))
        t = int(rng.integers(1, 40)); a = t + int(rng.integers(1, 40)); b = a + int(rng.integers(0, 60))
        ga, gb = g(t, a, ms), g(t, b, ms)
        worst = min(worst, (b - t) / (a - t) * ga / gb if gb > 0 else 1e9)
    print(f"(2399) on free fields: min of [(L'-t)/(L-t)] g(t;L)/g(t;L') = {worst:.6f} (must be >= 1)")
    # the induction of Theorem 1130: H_t/t along L = 2t
    m2 = 0.05 ** 2; t0 = 80
    H = lambda t, L: -np.log(np.expm1(g(t, L, [m2])))
    ok = True; prev = H(t0, 2 * t0) / t0
    for t in range(t0, 600):
        cur = H(t + 1, 2 * t + 2) / (t + 1)
        ok &= cur >= prev - 4 / t ** 2 - 1e-12; prev = cur
    print(f"recursion H_(t+1)/(t+1) >= H_t/t - 4/t^2 on a free field: {ok}; H_t/t from {H(t0,2*t0)/t0:.4f} to {prev:.4f}")


if __name__ == "__main__":
    part1(); part2(); part3(); part4()
