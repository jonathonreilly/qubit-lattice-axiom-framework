#!/usr/bin/env python3
"""Check 2548, guide G3: the Hilbert-space consumers (V1), (V2), (V8), (V9), (V19), its reverse form and (V22)
of the source on random finite-dimensional instances.  Not a proof step.

Model: R^d with the standard inner product; energy E = sum_i E_i with E_i positive semidefinite ("links");
orthogonal projections H_l, each attached to a set I_l of links, with a price q_l such that
    |H_l g|^2 <= q_l * sum_{i in I_l} <g, E_i g>      for all g            (the role of (V3)/(V12)).
R = <f, E (E + c)^{-1} f>.  Checked on every instance:
  (V1)  R = min_g |f-g|^2 + <g,E g>/c     (random competitors)
  (V8)  R >= |f|^2 - |f-b|^2 - c sum_l q_l |b_l|^2 / w_l   for random b_l in ran H_l, weights sum_{l: i in I_l} w_l <= 1
  (V9)  R >= <f,b>^2 / (|b|^2 + c sum_l q_l |b_l|^2 / w_l)
  (V19) R >= (1 - cW) L_f,  and R >= L_f / (4 cW) when cW >= 1/2      (list recursion, W = max_i sum_{l: i in I_l} q_l)
  (V22) R >= |f - g_end|^2 / (1 + sqrt(max(1, cW)))^2
  mine  R >= <f, T (T + cW)^{-1} f> >= the right sides of (V19), its improvement and (V22), T = sum_l H_l
        (section 12 of check.md; an argument of the checker, unchecked).
"""
import numpy as np

rng = np.random.default_rng(25480)


def rand_psd(d, rank):
    a = rng.normal(size=(d, rank))
    return a @ a.T


def instance(d, nlinks, nlist):
    Es = [rand_psd(d, rng.integers(1, d + 1)) for _ in range(nlinks)]
    E = sum(Es)
    Hs, Is, qs = [], [], []
    for _ in range(nlist):
        k = rng.integers(1, min(3, nlinks) + 1)
        I = sorted(rng.choice(nlinks, size=k, replace=False).tolist())
        EI = sum(Es[i] for i in I)
        w, v = np.linalg.eigh(EI)
        keep = w > 1e-9 * w.max()
        rangeEI = v[:, keep]
        # a random subspace inside the range of E_I
        r = rng.integers(1, rangeEI.shape[1] + 1)
        basis = rangeEI @ rng.normal(size=(rangeEI.shape[1], r))
        qmat, _ = np.linalg.qr(basis)
        H = qmat @ qmat.T
        # price: sup |H g|^2 / <g, E_I g> over g in range(E_I)
        pinv_half = rangeEI @ np.diag(w[keep] ** -0.5) @ rangeEI.T
        q = np.linalg.eigvalsh(pinv_half @ H @ pinv_half)[-1] * (1 + 1e-9)
        scale = rng.choice([1.0, 1.0, 3.0, 30.0])       # sometimes overpay, as a deterministic upper price may
        Hs.append(H); Is.append(I); qs.append(q * scale)
    return Es, E, Hs, Is, qs


def run(trials=4000):
    worst = {k: np.inf for k in ["V1", "V8", "V9", "V19", "V19imp", "V22", "res>=V19", "res>=V19imp", "res>=V22", "R>=res"]}
    for trial in range(trials):
        d = int(rng.integers(2, 9)); nlinks = int(rng.integers(1, 6)); nlist = int(rng.integers(1, 12))
        Es, E, Hs, Is, qs = instance(d, nlinks, nlist)
        f = rng.normal(size=d)
        c = float(np.exp(rng.uniform(np.log(1e-3), np.log(1e2)))) * np.trace(E) / d
        S = f @ f
        R = f @ (E @ np.linalg.solve(E + c * np.eye(d), f))
        # (V1) random competitors and the minimiser
        gmin = c * np.linalg.solve(E + c * np.eye(d), f)
        val = (f - gmin) @ (f - gmin) + gmin @ E @ gmin / c
        worst["V1"] = min(worst["V1"], -abs(val - R) / S)
        for _ in range(3):
            g = gmin + rng.normal(size=d) * rng.choice([1e-3, 1e-1, 1.0])
            worst["V1"] = min(worst["V1"], ((f - g) @ (f - g) + g @ E @ g / c - R) / S)
        # weights
        load = np.zeros(nlinks)
        for I, q in zip(Is, qs):
            load[I] += q
        W = load.max()
        # (V8)/(V9): random b_l with random admissible weights
        cnt = np.zeros(nlinks)
        for I in Is:
            cnt[I] += 1
        om = [1.0 / max(cnt[i] for i in I) for I in Is]
        bl = [H @ rng.normal(size=d) * rng.choice([0.0, 0.1, 1.0]) for H in Hs]
        b = sum(bl)
        pay = c * sum(q * (x @ x) / o for q, x, o in zip(qs, bl, om))
        worst["V8"] = min(worst["V8"], (R - (S - (f - b) @ (f - b) - pay)) / S)
        if b @ b + pay > 0:
            worst["V9"] = min(worst["V9"], (R - (f @ b) ** 2 / (b @ b + pay)) / S)
        # list recursion
        g = f.copy()
        for H in Hs:
            g = g - H @ g
        Lf = S - g @ g
        dd = c * W
        worst["V19"] = min(worst["V19"], (R - (1 - dd) * Lf) / S)
        if dd >= 0.5:
            worst["V19imp"] = min(worst["V19imp"], (R - Lf / (4 * dd)) / S)
        v22 = (f - g) @ (f - g) / (1 + np.sqrt(max(1.0, dd))) ** 2
        worst["V22"] = min(worst["V22"], (R - v22) / S)
        T = sum(Hs)
        res = f @ (T @ np.linalg.solve(T + dd * np.eye(d), f))
        worst["R>=res"] = min(worst["R>=res"], (R - res) / S)
        worst["res>=V19"] = min(worst["res>=V19"], (res - (1 - dd) * Lf) / S)
        if dd >= 0.5:
            worst["res>=V19imp"] = min(worst["res>=V19imp"], (res - Lf / (4 * dd)) / S)
        worst["res>=V22"] = min(worst["res>=V22"], (res - v22) / S)
    print(f"{trials} random instances; smallest value of (left side - right side)/|f|^2 for each inequality")
    print("(a value >= -1e-9 is consistent with the inequality; V1 first line is minus the equality defect)")
    for k, v in worst.items():
        print(f"   {k:12s} {v:+.3e}   {'ok' if v >= -1e-8 else 'VIOLATION'}")


if __name__ == "__main__":
    run()
