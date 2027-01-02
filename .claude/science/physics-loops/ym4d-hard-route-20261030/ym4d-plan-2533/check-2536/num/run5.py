"""Guide only.  Second look at G5 of run4.py, which missed its preset allowance (20) by 0.023.
That allowance was a guess.  The written proof gives, by the tangent line of a concave function at x = 2,
   log c_{n+1} - log c_1 <= n f(2) + 11.25 s2(n),  f(2) = -28 + 4 log 8 + 2 log 28 + 16 log 2 = -1.927.
CRITERION (fixed before this run): the inequality holds for every n < 400, computed from the exact L_n = 14(1+r(n))
(no grid), with u from the K3 integral.  FAIL if violated by more than 1e-6.
Also G6: log(y_n/y_0) >= n(4 log 14 + 32 log 2 - 28) = 4.74 n with the exact L_n.
"""
import math, os
from spectral import logkappa
assert os.environ.get("OMP_NUM_THREADS") == "1"
def r(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k
def lu(z): return logkappa(z) + 6 * math.log(z) - math.log(8.0)
f2 = -28 + 4 * math.log(8) + 2 * math.log(28) + 16 * math.log(2)
g = 4 * math.log(14) + 32 * math.log(2) - 28
c = y = 0.0; w5 = -1e9; w6 = 1e9; U = {}
for n in range(1, 400):
    L = 14 * (1 + r(n))
    if L not in U: U[L] = lu(L)
    c += U[L] + 2 * math.log(256 * L); y += U[L] + 4 * math.log(256 * L)
    w5 = max(w5, c - n * f2 - 11.25 * bin(n).count("1")); w6 = min(w6, y - g * n)
# the two bounds on u that the proof uses: z - 4 log(1+z/4) <= -log u(z) <= z
bad = max(max(z - 4 * math.log(1 + z / 4) + lu(z), -lu(z) - z) for z in [0.05 * 1.07 ** k for k in range(120)])
print("f(2) = %.4f, growth constant = %.4f" % (f2, g))
print("G5' max of lhs - rhs = %.4f need <= 0: %s" % (w5, "ok" if w5 <= 1e-6 else "FAIL"))
print("G6  min of lhs - rhs = %.4f need >= 0: %s" % (w6, "ok" if w6 >= -1e-6 else "FAIL"))
print("bounds on u, max violation = %.2e: %s ; log c after 399 steps %.1f, log y %.1f" % (bad, "ok" if bad <= 1e-9 else "FAIL", c, y))
