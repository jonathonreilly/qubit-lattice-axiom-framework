"""Finite-grid derivative (10) and the annulus lattice sum (row 2318).  Floating point GUIDES.

(a) Direct sum (1/N) sum_{p!=0} sum_q P_q(p) against the closed form from (10):
    (q^2/(2h)) (1/N) [ sum_{p_perp} sum_{X,j: a>0} c_j 2 n^2 alpha(n zeta) - [p_perp=0] sum_{X,j:lam>0} c_j 2/lam_j
                        - c_0^N (n^2-1)/6 ],   a = lam_j + u_perp = 2(cosh zeta - 1), alpha(z)=e^-z/(1-e^-z)^2.
(b) S3(n,h) = (1/N) sum_{p in grid, 1/h <= |p| <= 1} |p|^-3 - log(h)/(2 pi^2).
"""
import sys
import numpy as np
import formula


def P_direct(n, h):
    td = formula.time_data(h)
    P = formula.momenta(n)
    P = P[np.any(np.abs(P) > 1e-12, axis=1)]
    _, Pt, _ = formula.per_momentum(h, P, td=td)
    return 2 * Pt.sum() / n ** 3


def P_closed(n, h, q=2.0):
    td = formula.time_data(h)
    m = np.arange(n)
    p1 = 2 * np.pi * m / n
    pp = np.stack(np.meshgrid(p1, p1, indexing="ij"), -1).reshape(-1, 2)
    uperp = np.sum(4 * np.sin(pp / 2) ** 2, 1)
    tot = 0.0
    for X in ("D", "N"):
        lam, c = td[X]["lam"], td[X]["T2d"]
        a = lam[None, :] + uperp[:, None]
        pos = a > 1e-13
        zeta = np.arccosh(1 + a[pos] / 2)
        al = np.exp(-n * zeta) / (1 - np.exp(-n * zeta)) ** 2
        tot += np.sum((np.broadcast_to(c, a.shape)[pos]) * 2 * n * n * al)
        lp = lam > 1e-13
        tot -= np.sum(c[lp] * 2 / lam[lp])
    tot -= td["N"]["T2d"][np.argmin(td["N"]["lam"])] * (n * n - 1) / 6
    return 2 * q * q / (2 * h) * tot / n ** 3


def S3(n, h):
    P = formula.momenta(n)
    K = np.linalg.norm(P, axis=1)
    sel = (K >= 1 / h) & (K <= 1)
    return np.sum(K[sel] ** -3) / n ** 3 - np.log(h) / (2 * np.pi ** 2)


if __name__ == "__main__":
    for n, h in ((4, 4), (8, 4), (8, 8), (16, 8), (24, 24), (32, 16)):
        a, b = P_direct(n, h), P_closed(n, h)
        print(f"P-sum n={n} h={h}: direct {a:.13f} closed(10) {b:.13f} diff {a-b:.1e}", flush=True)
    for h in (2, 4, 8, 16, 32, 64, 128):
        row = []
        for n in (h, 2 * h, 4 * h, 8 * h):
            if n <= 256:
                row.append(f"n={n}: {S3(n, h):+.5f}")
        print(f"S3 - log h/(2pi^2), h={h}: " + "  ".join(row), flush=True)
