"""Certify 2.08 < beta_R < 2.09 where r(beta_R) = I_2/I_1 = 1/sqrt 5.
Exact rationals: partial sums of the positive series I_n(x) = sum_k (x/2)^{2k+n}/(k!(k+n)!),
with the tail after K terms below 2 x (next term), since the term ratio is < 1/2 there."""
from fractions import Fraction as F
from math import factorial
def Ipart(n, x, K=40):
    s, t = F(0), F(x/2)**n / factorial(n)
    for k in range(K):
        s += t
        t = t * F(x/2)**2 / ((k+1)*(k+1+n))
    return s, t
for x in (F(208, 100), F(209, 100)):
    i1, t1 = Ipart(1, x); i2, t2 = Ipart(2, x)
    lo, hi = i2/(i1 + 2*t1), (i2 + 2*t2)/i1
    print(f"x={x}: {float(lo):.12f} <= r(x) <= {float(hi):.12f};  r<1/sqrt5 certified: {5*hi*hi < 1};  r>1/sqrt5 certified: {5*lo*lo > 1}")
