# Fallback ball for Theorem 3.3 by the plain single-link W1 Dobrushin condition:
# 18 * beta * kappa_vMF(omega_0) + rho_1 < 1   (exact Fractions, exp upper bound by Taylor + remainder)
from fractions import Fraction as F
from math import factorial
def exp_hi(x, K=40):
    s = sum(x**k / factorial(k) for k in range(K)); return s + 2 * x**K / factorial(K)
def sqrt3_lo():  # 1.7320508 < sqrt 3
    r = F(17320508, 10**7); assert r * r < 3; return r
def kappa_hi(w):
    e2 = exp_hi(2 * w); return (e2 + 1) / 8 + e2 * (e2 - 1) / (4 * sqrt3_lo())
for beta, w, rho in [(F(1,5), F(1,50), F(1,20)), (F(21,100), F(1,100), F(1,50)), (F(0), F(1,2), F(1,25))]:
    val = 18 * beta * kappa_hi(w) + rho
    print(beta, w, rho, float(val), val < 1)
