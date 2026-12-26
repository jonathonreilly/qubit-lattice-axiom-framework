"""Row 2034 GUIDE: large-n trend of the exact k_n of fixed_cube.py (no proof weight).

Reads k_values.txt. Fits k_n = c4 n^4 + a2 n^2 + a log n + c0 + sum_j d_j n^(-2j)
on windows of n, in 60-digit Decimal arithmetic. Prediction from row 1827 (13):
a = -11/(8 pi^2) = -0.139320..., and a2 = 0 (the n^2 cancellation).
Also prints the exact four-box combination Dk for small q, L.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from pathlib import Path
import math

getcontext().prec = 60
HERE = Path(__file__).resolve().parent
k = {}
for line in (HERE / "k_values.txt").read_text().split("\n"):
    if line.strip():
        n, a, b = line.split()
        k[int(n)] = F(int(a), int(b))


def dec(x):
    return D(x.numerator) / D(x.denominator)


def solve(rows, rhs):
    a = [list(r) + [y] for r, y in zip(rows, rhs)]
    m = len(a)
    for j in range(m):
        p = max(range(j, m), key=lambda i: abs(a[i][j]))
        a[j], a[p] = a[p], a[j]
        for i in range(m):
            if i != j:
                s = a[i][j] / a[j][j]
                a[i] = [x - s * y for x, y in zip(a[i], a[j])]
    return [a[i][-1] / a[i][i] for i in range(m)]


pred = -11 / (8 * math.pi ** 2)
print(f"prediction a = {pred:.6f}, a2 = 0")
ns_all = sorted(k)
for extra in (1, 2, 3):
    for free_a2 in (True, False):
        cols = 3 + extra + (1 if free_a2 else 0)
        for top in range(max(ns_all), min(ns_all) + cols - 1, -1):
            window = [n for n in ns_all if n <= top][-cols:]
            if len(window) < cols or window[0] < 4:
                break
            rows, rhs = [], []
            for n in window:
                r = [D(n) ** 4]
                if free_a2:
                    r.append(D(n) ** 2)
                r += [D(n).ln(), D(1)] + [D(n) ** (-2 * j) for j in range(1, extra + 1)]
                rows.append(r)
                rhs.append(dec(k[n]))
            sol = solve(rows, rhs)
            a2 = f"{float(sol[1]):+.5f}" if free_a2 else "fixed 0"
            a = sol[2] if free_a2 else sol[1]
            print(f"n={window[0]}..{window[-1]} inverse powers {extra} a2 {a2}: a = {float(a):+.5f}")
            break
for q, L in ((2, 2), (2, 3), (3, 2), (2, 4), (4, 2)):
    Q = q ** 4
    for N in range(2, 10):
        need = (N, L * N, q * N, q * L * N)
        if all(x in k for x in need):
            Dk = Q * (k[L * N] - k[N]) - (k[q * L * N] - k[q * N])
            limit = -11 * (Q - 1) * math.log(L) / (8 * math.pi ** 2)
            print(f"Dk(q={q}, L={L}, N={N}) = {float(Dk):+.6f}; iterated-limit value {limit:+.6f}")
