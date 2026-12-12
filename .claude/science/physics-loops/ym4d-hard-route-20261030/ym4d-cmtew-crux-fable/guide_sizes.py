#!/usr/bin/env python3
"""GUIDE only (never a proof step). The one-particle model of library/gap-seed-shape.md
Section 5: one free scalar of mass m in the periodic box b^3, continuum dispersion,
g(a; b^3) = - sum_{k in Z^3} log(1 - exp(-a sqrt(m^2 + (2 pi k / b)^2))),  S = exp(g) - 1.
Question: at the shape b = 2a, which m a makes (i) S = t for the thresholds on file and
(ii) the fold Phi_B(a) = 2 g(a) - g(2a) equal to 1/100 (the entrance of Theorem OF)?
No flux states (the source says they change no entry by more than 0.1)."""
import math
from scipy.optimize import brentq

def g(ma, r, kmax=14):
    # units a = 1, m = ma, b = r
    s = 0.0
    for kx in range(-kmax, kmax + 1):
        for ky in range(-kmax, kmax + 1):
            for kz in range(-kmax, kmax + 1):
                w = math.sqrt(ma * ma + (2 * math.pi / r) ** 2 * (kx * kx + ky * ky + kz * kz))
                if w < 60:
                    s -= math.log1p(-math.exp(-w))
    return s

def S(ma, r):
    return math.expm1(g(ma, r))

def fold(ma, r):
    return 2 * g(ma, r) - g(2 * ma, r / 2.0)  # time 2a in the same box: a -> 2a means ma -> 2ma, b/a -> r/2

r = 2.0
for name, t in [("1/5041 (Theorem S)", 1 / 5041), ("1/1650 (rows 705/707)", 1 / 1650), ("1/200 (sufficient for Theorem OF)", 1 / 200)]:
    x = brentq(lambda ma: S(ma, r) - t, 1.0, 30.0, xtol=1e-6)
    print("S = %-34s m a = %.2f, m b = %.2f, rate filter m a = %.2f" % (name, x, r * x, math.log(1 / t)))
x = brentq(lambda ma: fold(ma, r) - 0.01, 1.0, 30.0, xtol=1e-6)
print("fold Phi_B(a) = 1/100 (Theorem OF)     m a = %.2f, m b = %.2f, S there = %.5f" % (x, r * x, S(x, r)))
