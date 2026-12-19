"""Row 2209, second derivation of the junction matrix element by integration
over unit quaternions, with no character expansion.

U = cos(th) + sin(th) n.sigma, Haar class density (2/pi) sin^2 th on [0, pi],
Re tr U/2 = cos th, plaquette weight g = exp(s cos th).
E_g[cos^k] = sum_m s^m/m! W(k+m) / sum_m s^m/m! W(m),
W(2r) = (1/pi) int_0^pi sin^2 cos^{2r} = (2r-1)!!/((2r)!! (2r+2)), W(odd) = 0.
(Wallis: int cos^{2r} = pi (2r-1)!!/(2r)!!.)
Quantities: t = E_g[cos] (= <P> of one free plaquette, = a_{1/2}),
K = E_g[chi_{1/2}^2] = 4 E_g[cos^2] (junction matrix element, = 1 + 3 a_1 by characters).
Exact rationals, tail bounded by a geometric series (0 <= W <= 1/2).
Run: python3 -I quat.py
"""
from fractions import Fraction as F
from math import factorial
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from chain import I, besselI  # interval class and the Bessel route, for the comparison only


def dfact(n):
    r = 1
    while n > 1:
        r *= n
        n -= 2
    return r


def W(k):
    if k % 2:
        return F(0)
    r = k // 2
    return F(dfact(2 * r - 1), dfact(2 * r) * (2 * r + 2))


def moment(s, k, M=80):
    tot = F(0)
    for m in range(M):
        tot += F(s) ** m / factorial(m) * W(k + m)
    # tail: sum_{m>=M} s^m/m! * 1/2 <= s^M/M! /2 /(1 - s/(M+1))
    tail = F(s) ** M / factorial(M) / 2 / (1 - F(s) / (M + 1))
    return I(tot, tot + tail)


for s in [F(1, 5), F(2, 5), F(3, 5), F(4, 5), F(6, 5), F(2), F(12, 5)]:
    m0, m1, m2 = moment(s, 0), moment(s, 1), moment(s, 2)
    t_q = m1 / m0
    K_q = 4 * m2 / m0
    I1 = besselI(1, s)
    t_b = besselI(2, s) / I1
    K_b = 1 + 3 * (besselI(3, s) / I1)
    print("s=%s  quaternion: t=%r K=%r | Bessel: t=%r K=%r" % (s, t_q, K_q, t_b, K_b))
    # certified agreement: intervals overlap
    assert t_q.lo <= t_b.hi and t_b.lo <= t_q.hi and K_q.lo <= K_b.hi and K_b.lo <= K_q.hi
    # commutator diagnostic, isolated pair: E[h] = (4/3) E[sin^2]^2, E[sin^2] = 1 - E[cos^2]
    es = I(1) - m2 / m0
    print("      E[h] isolated pair = (4/3)E[sin^2]^2 = %r ; (3/4)(1-a_1)^2 = %r" % (
        F(4, 3) * es * es, F(3, 4) * (I(1) - besselI(3, s) / I1) * (I(1) - besselI(3, s) / I1)))
print("all overlaps certified")
