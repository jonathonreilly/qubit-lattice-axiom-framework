#!/usr/bin/env python3
"""Independent check of Theorem 3.1(2) of library/gap-crux-agy.md (Opus check).

Different path from agy-crux/verify_midband_and_effball.py: no logarithm is computed.
kappa < c  <=>  N < c * log(I1/I_k)  <=>  exp(N / c) < I1/I_k  (N > 0, c > 0),
with exp bounded by a Taylor sum plus a geometric remainder, and Bessel I_n by its
power series plus a geometric tail. All in exact Fractions.

Also proves sup_{0 < s <= 5/2} kappa_{1/2}(s) < 1 by a cover, using the classical
facts (CITED): r_n(s) = I_{n+1}(s)/I_n(s) increases in s and decreases in n, so
log(I1/I2) decreases in s.
"""
from fractions import Fraction as F
from math import factorial


def bessel(n, s, K=60):
    """Return (lo, hi) for I_n(s), s > 0 rational, s <= 6."""
    h = (s / 2) ** 2
    t = (s / 2) ** n / factorial(n)
    tot = F(0)
    for k in range(K):
        tot += t
        t = t * h / ((k + 1) * (k + 1 + n))
    q = h / ((K + 1) * (K + 1 + n))
    assert q < F(1, 2)
    return dn(tot), up(tot + t / (1 - q))


def up(x, D=10**40):
    return F(-((-x.numerator * D) // x.denominator), D)


def dn(x, D=10**40):
    return F((x.numerator * D) // x.denominator, D)


def exp_lo(x, K=120):
    x = dn(x)
    assert x >= 0
    return sum(x ** k / factorial(k) for k in range(K))


def exp_hi(x, K=120):
    x = up(x)
    assert 0 <= x <= 40
    part = sum(x ** k / factorial(k) for k in range(K))
    rem = x ** K / factorial(K)
    q = x / (K + 1)
    assert q < F(1, 2)
    return part + rem / (1 - q)


def ratio_iv(a, b):  # a, b intervals of positives, a/b
    return a[0] / b[1], a[1] / b[0]


def pieces(s, tj):
    """Intervals for N = tj - s (r1 - r_{tj+1}) and Q = I1 / I_{tj+1}; tj = 2j."""
    I1, I2 = bessel(1, s), bessel(2, s)
    Ik, Ikp = bessel(tj + 1, s), bessel(tj + 2, s)
    r1, rk = ratio_iv(I2, I1), ratio_iv(Ikp, Ik)
    N = (tj - s * (r1[1] - rk[0]), tj - s * (r1[0] - rk[1]))
    Q = ratio_iv(I1, Ik)
    return N, Q


def kappa_less(s, tj, c):
    """True if kappa_j(s) < c is proved: exp(N_hi / c) < Q_lo."""
    N, Q = pieces(s, tj)
    assert N[0] > 0
    return exp_hi(N[1] / c) < Q[0]


def kappa_greater(s, tj, c):
    """True if kappa_j(s) > c is proved: exp(N_lo / c) > Q_hi."""
    N, Q = pieces(s, tj)
    return exp_lo(N[0] / c) > Q[1]


out = []
s = F(11, 5)
out.append(("kappa_1/2(11/5) < 19/20", kappa_less(s, 1, F(19, 20))))
out.append(("kappa_1/2(11/5) < 0.93192405", kappa_less(s, 1, F(93192405, 10 ** 8))))
out.append(("kappa_1/2(11/5) > 0.93192404", kappa_greater(s, 1, F(93192404, 10 ** 8))))
out.append(("kappa_1/2(5/2) < 0.97381258", kappa_less(F(5, 2), 1, F(97381258, 10 ** 8))))
out.append(("kappa_1/2(5/2) > 0.97381257", kappa_greater(F(5, 2), 1, F(97381257, 10 ** 8))))
# spin order at the seven points, through separating rationals
for sv in (F(1, 100), F(1, 2), F(1), F(3, 2), F(2), F(11, 5), F(5, 2)):
    # find separating constants by bisection on floats, then prove
    import math
    def kf(tj):
        N, Q = pieces(sv, tj)
        return float((N[0] + N[1]) / 2) / math.log(float((Q[0] + Q[1]) / 2))
    k1, k2, k3 = kf(1), kf(2), kf(3)
    c12 = F(round((k1 + k2) / 2 * 10 ** 9), 10 ** 9)
    c23 = F(round((k2 + k3) / 2 * 10 ** 9), 10 ** 9)
    ok = (kappa_greater(sv, 1, c12) and kappa_less(sv, 2, c12)
          and kappa_greater(sv, 2, c23) and kappa_less(sv, 3, c23))
    out.append((f"spin order kappa_3/2 < kappa_1 < kappa_1/2 at s={sv}", ok))

# cover proof of sup_{(0,5/2]} kappa_1/2 < 1
# (0,1]: N < 1 and log(I1/I2)(s) >= log(I1/I2)(1) > 1  <=>  I1(1)/I2(1) > e
Q1 = ratio_iv(bessel(1, F(1)), bessel(2, F(1)))
cover_ok = exp_hi(F(1)) < Q1[0]
# [1, 5/2] on a grid: kappa(s) <= (1 - a (r1(a) - r2(b))) / log(Q(b)) for s in [a, b]
grid = [F(1) + F(k, 200) for k in range(0, 301)]
worst = 0.0
for a, b in zip(grid[:-1], grid[1:]):
    I1a, I2a, I3a = bessel(1, a), bessel(2, a), bessel(3, a)
    I1b, I2b, I3b = bessel(1, b), bessel(2, b), bessel(3, b)
    r1a = ratio_iv(I2a, I1a)[0]
    r2b = ratio_iv(I3b, I2b)[1]
    Nup = 1 - a * (r1a - r2b) if r1a > r2b else 1 - b * (r1a - r2b)
    Qb = ratio_iv(I1b, I2b)[0]
    ok = exp_hi(Nup) < Qb
    cover_ok = cover_ok and ok
    import math
    worst = max(worst, float(Nup) / math.log(float(Qb)))
out.append(("sup over (0,5/2] of kappa_1/2 < 1 (cover, grid 1/200)", cover_ok))
out.append(("cover worst upper bound (float, guide)", worst))
for k, v in out:
    print(k, ":", v)
