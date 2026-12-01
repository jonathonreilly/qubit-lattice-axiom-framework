"""Row 2034 GUIDE (floats; not a proof input).

(a) kappa_4 from row 2032 (4), evaluated by the theta integral
    sum_z P(z)/|z|^10 = (1/24) int_pi^inf (t^4 + pi^4) S(t) dt,
    S(t) = 2 theta^2 (theta u4 - 3 u2^2)   (d = 4; functional equation derived by hand).
(b) kappa_4 fitted from direct sums log P_4(n) = sum_{m != 0} log lambda(2 pi m/n).
    This is a different data path: no Fourier or heat-kernel step.
(c) The fixed-box 4D step D(log P_4) - 2(Q-1) log L against A_4/N^2 for small q, L.
(d) The 5D finite example N = 3, q = L = 2: 66 log P5(6) - 155 log 2 - 64 log P5(3) - 2 log P5(12) > 0.
"""
import math
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import factorial, prod


def logP(d, n):
    terms = []
    for r in combinations_with_replacement(range(n // 2 + 1), d):
        if not any(r):
            continue
        w = factorial(d) // prod(factorial(v) for v in Counter(r).values())
        w *= 2 ** sum(k != 0 and 2 * k != n for k in r)
        lam = sum(2 - 2 * math.cos(2 * math.pi * k / n) for k in r)
        terms.append(w * math.log(lam))
    return math.fsum(terms)


def theta_parts(t, kmax=60):
    th = 1 + 2 * math.fsum(math.exp(-t * k * k) for k in range(1, kmax))
    u2 = 2 * math.fsum(k ** 2 * math.exp(-t * k * k) for k in range(1, kmax))
    u4 = 2 * math.fsum(k ** 4 * math.exp(-t * k * k) for k in range(1, kmax))
    return th, u2, u4


def kappa4_theta():
    # Simpson on [pi, 80]; the integrand decays like t^4 e^{-t}.
    a, b, m = math.pi, 80.0, 40000
    h = (b - a) / m
    def f(t):
        th, u2, u4 = theta_parts(t)
        return (t ** 4 + math.pi ** 4) * 2 * th ** 2 * (th * u4 - 3 * u2 ** 2)
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, m))
    total = s * h / 3 / 24
    return 8 / math.pi ** 2 * total, total


def solve(rows, rhs):
    a = [[Fraction(x) for x in row] + [Fraction(y)] for row, y in zip(rows, rhs)]
    k = len(a)
    for j in range(k):
        p = next(i for i in range(j, k) if a[i][j])
        a[j], a[p] = a[p], a[j]
        for i in range(k):
            if i != j and a[i][j]:
                s = a[i][j] / a[j][j]
                a[i] = [x - s * y for x, y in zip(a[i], a[j])]
    return [float(a[i][-1] / a[i][i]) for i in range(k)]


if __name__ == "__main__":
    k_th, sum_th = kappa4_theta()
    print(f"(a) sum_z P(z)/|z|^10 = {sum_th:.12g}; kappa_4 = {k_th:.12g} (theta integral)")
    lp = {n: logP(4, n) for n in range(4, 49)}
    for ns in ((12, 16, 20, 24, 28), (20, 26, 32, 38, 44), (28, 34, 40, 44, 48)):
        rows = [[n ** 4, 1, -1 / n ** 2, 1 / n ** 4, 1 / n ** 6] for n in ns]
        rhs = [lp[n] - 2 * math.log(n) for n in ns]
        h, c, kap, e4, e6 = solve(rows, rhs)
        print(f"(b) fit on n = {ns}: h_4 = {h:.12f}, c_4 = {c:.8f}, kappa_4 = {kap:.8f}")
    # (c) fixed-box 4D Gaussian step at small q, L (formula (3) does not use q >= 256)
    for q, L in ((2, 2), (2, 3), (3, 2)):
        Q = q ** 4
        for N in (4, 5, 6, 8, 12):
            if q * L * N > 48:
                continue
            DlogP = Q * (lp[L * N] - lp[N]) - (lp[q * L * N] - lp[q * N])
            A4 = (Q - q ** -2) * (1 - L ** -2) * k_th
            print(f"(c) q={q} L={L} N={N}: D log P_4 - 2(Q-1)log L = "
                  f"{DlogP - 2 * (Q - 1) * math.log(L):.6g}; A_4/N^2 = {A4 / N ** 2:.6g}")
    m5 = 66 * logP(5, 6) - 155 * math.log(2) - 64 * logP(5, 3) - 2 * logP(5, 12)
    print(f"(d) 5D example margin 66 logP5(6) - 155 log2 - 64 logP5(3) - 2 logP5(12) = {m5:.6g}")
