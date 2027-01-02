"""Diagnostics R8 and guide values (row 2318).  Floating point GUIDES only.

(a) remainder of (11): R(p) = B_h(p) + q^2 (K^-3 - k^2/(4 K^5)), ratio to K^-2 + 1/(h K^4) on 1/h <= K <= 1
(b) my sharper split: |B_h - b_inf| * h K^4 (K >= 1/h) and |b_inf - sing| * K (K <= 1)
(c) low region: |B_h| K^2 / h for K < 1/h
(d) F_h(n) + g1 log h on cubes and wider boxes.
"""
import sys
import numpy as np
import formula

g1 = 11 / (3 * np.pi ** 2)


def b_inf(p, q=2.0):
    k = p[:, 0]
    u = np.sum(4 * np.sin(p / 2) ** 2, 1)
    s = np.sqrt(u * (1 + u / 4))
    return (q * q * np.sin(k) ** 2 * (1 + u / 2) / (4 * s ** 5)
            - q * q * np.cos(k / 2) ** 2 / (u ** 1.5 * np.sqrt(1 + u / 4)) - 1 / s)


def sample(h, rng, M=4000):
    dirs = rng.normal(size=(M, 3))
    dirs /= np.linalg.norm(dirs, axis=1)[:, None]
    # add axis and diagonal directions
    extra = np.array([[1, 0, 0], [0, 1, 0], [1, 1, 0], [1, 1, 1], [1, 0, 1]], float)
    dirs = np.vstack([dirs, extra / np.linalg.norm(extra, axis=1)[:, None]])
    K = np.exp(rng.uniform(np.log(0.05 / h), np.log(np.pi), size=len(dirs)))
    return dirs * K[:, None]


def remainder_table(out):
    rng = np.random.default_rng(2318)
    out("h | sup_A ratio (11) | sup |B-b_inf| h K^4 (K>=1/h) | sup |b_inf-sing| K (K<=1) | "
        "sup |B| K^2/h (K<1/h) | sup |B| (K>=1)")
    for h in (2, 3, 4, 8, 16, 32, 64, 128, 256):
        td = formula.time_data(h)
        p = sample(h, rng)
        K = np.linalg.norm(p, axis=1)
        B, _, _ = formula.per_momentum(h, p, td=td)
        k = p[:, 0]
        sing = -4 * (K ** -3 - k ** 2 / (4 * K ** 5))
        bi = b_inf(p)
        ann = (K >= 1 / h) & (K <= 1)
        r_a = np.max(np.abs(B - sing)[ann] / (K[ann] ** -2 + 1 / (h * K[ann] ** 4))) if ann.any() else np.nan
        hi = K >= 1 / h
        r_b = np.max(np.abs(B - bi)[hi] * h * K[hi] ** 4)
        lo1 = K <= 1
        r_c = np.max(np.abs(bi - sing)[lo1] * K[lo1])
        lo = K < 1 / h
        r_d = np.max(np.abs(B[lo]) * K[lo] ** 2 / h) if lo.any() else np.nan
        r_e = np.max(np.abs(B[K >= 1]))
        out(f"{h} | {r_a:.4f} | {r_b:.4f} | {r_c:.4f} | {r_d:.4f} | {r_e:.4f}")


def F_table(out, boxes):
    out("n h | F_h(n) | F + g1 log h | parts: neutral, p0, P(grid derivative), B")
    for n, h in boxes:
        d = formula.F_formula(n, h, parts=True)
        out(f"{n} {h} | {d['F']:.10f} | {d['F'] + g1 * np.log(h):.6f} | "
            f"{d['neutral']:.6f} {d['p0']:.6f} {d['P']:.6f} {d['B']:.6f}")


if __name__ == "__main__":
    lines = []

    def out(s):
        print(s, flush=True)
        lines.append(s)
    if sys.argv[1] == "rem":
        remainder_table(out)
    else:
        boxes = [tuple(map(int, a.split(","))) for a in sys.argv[2:]]
        F_table(out, boxes)
