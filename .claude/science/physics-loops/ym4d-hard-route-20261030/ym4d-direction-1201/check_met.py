#!/usr/bin/env python3
"""Exact checks for library/gap-direction-1201-fable.md (FINISH row 2033).

Run: python3 -I check_met.py     (one process, no numpy, exact Fractions only)

What it checks (algebra only; it does not touch the Wilson kernel):
  C1  purity arithmetic of Corollary PUR: (1 + 1/6)^2 <= 625/457.
  C2  Example CHART: bridge of the stationary Gaussian AR(1) chain,
      c = r/(1+r^2), s^2 = (1-r^2)/(1+r^2); at r = 1/2 the flat constant is
      c^2 = 4/25 < 1/4 and the constant in the metric (1+y^2) dy^2 at the
      pair (y, z) = (0, 5) is 112/125 > 1/4.
  C3  scalar recursion of Theorem MET, Step 4: k -> F(k) = af/(1 - an k);
      fixed points; kappa_- < 1 exactly when af + an < 1 or an > 1/2, and
      kappa_- <= 2 af (on samples);
      monotone convergence from 0 and from below kappa_+.
"""
from fractions import Fraction as Fr
import sys

fails = 0
tests = 0


def check(name, cond):
    global fails, tests
    tests += 1
    if not cond:
        fails += 1
        print("FAIL", name)


# C1
check("C1 purity", Fr(7, 6) ** 2 <= Fr(625, 457))
check("C1 integers", 49 * 457 <= 36 * 625)

# C2
for r in [Fr(1, 2), Fr(1, 3), Fr(9, 10), Fr(99, 100)]:
    c = r / (1 + r * r)
    # regression of Y1 on (Y0, Y2), unit variance, lag covariances 1, r, r^2
    check("C2 normal eq", c * (1 + r * r) == r)
    s2 = 1 - 2 * c * r
    check("C2 variance", s2 == (1 - r * r) / (1 + r * r))
    check("C2 below half", c < Fr(1, 2))
r = Fr(1, 2)
c = r / (1 + r * r)
s2 = (1 - r * r) / (1 + r * r)
check("C2 c", c == Fr(2, 5))
check("C2 flat", c * c == Fr(4, 25) and c * c < Fr(1, 4))
y, z = Fr(0), Fr(5)
EW = 1 + s2 + (c * (y + z)) ** 2          # E[1 + Y1^2 | y, z]
aW2 = c * c * EW / (1 + y * y)
check("C2 weighted", aW2 == Fr(112, 125) and aW2 > Fr(1, 4))

# C3
def F(k, af, an):
    return af / (1 - an * k)

samples = [(Fr(2, 5), Fr(2, 5), Fr(1, 2), Fr(2)),      # (af, an, kappa_-, kappa_+)
           (Fr(3, 8), Fr(1, 2), Fr(1, 2), Fr(3, 2)),
           (Fr(3, 16), Fr(1, 1), Fr(1, 4), Fr(3, 4))]
for af, an, km, kp in samples:
    check("C3 product", af * an < Fr(1, 4))
    check("C3 roots", an * km * km - km + af == 0 and an * kp * kp - kp + af == 0)
    check("C3 fixed", F(km, af, an) == km and F(kp, af, an) == kp)
    check("C3 kappa_- < 1 criterion", (km < 1) == (af + an < 1 or an > Fr(1, 2)))
    check("C3 kappa_- <= 2 af", km <= 2 * af)
    k = Fr(0)
    for _ in range(40):
        k2 = F(k, af, an)
        check("C3 up", k <= k2 <= km)
        k = k2
    check("C3 up close", km - k < Fr(1, 10 ** 6))
    k = kp - Fr(1, 100)
    for _ in range(400):
        check("C3 pole", an * k < 1)
        k2 = F(k, af, an)
        check("C3 down", km <= k2 <= k)
        k = k2
    check("C3 down close", k - km < Fr(1, 10 ** 6))
# a sample with af + an > 1 and af*an < 1/4: kappa_- >= 1 (no contraction)
af, an = Fr(3, 2), Fr(1, 8)          # roots of k^2/8 - k + 3/2: k = 2, 6
check("C3 no contraction", an * 4 - 2 + af == 0 and af + an > 1 and an <= Fr(1, 2)
      and af * an < Fr(1, 4))

print("tests", tests, "failures", fails, "PASS" if fails == 0 else "FAIL")
sys.exit(1 if fails else 0)
