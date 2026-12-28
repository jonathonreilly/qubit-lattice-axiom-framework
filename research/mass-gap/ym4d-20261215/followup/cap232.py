"""Exact controls for CP232. No imports beyond the Python standard library."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def two_spin():
    # Also models the first Hermite moments of the Gaussian comparison.
    for d in (Q(1, 4), Q(4, 5), Q(100, 119)):
        states = list(product((-1, 1), repeat=2))
        law = {(x, y): (1 + d*x*y)/4 for x, y in states}
        for a, b, c in product((-2, 1, 3), repeat=3):
            f = {(x, y): a*x + b*y + c*(x*y-d) for x, y in states}

            def cond(z, k, arg):
                return 2*sum(p*z[t] for t, p in law.items() if t[k] == arg)

            gx = {t: f[t]-cond(f, 1, t[1]) for t in states}
            gy = {t: f[t]-cond(f, 0, t[0]) for t in states}
            x1, y1 = cond(gx, 0, 1), cond(gy, 1, 1)
            actual = sum(p*gx[t]*gy[t] for t, p in law.items())
            assert actual == c*c*(1-d*d)-d*x1*y1/(1-d*d)
            assert actual != c*c*(1-d*d)-d*x1*y1


def skew_sign():
    # x,y are orthonormal. K_i x = K_j y = e_2.
    x, y = [1, 0, 0, 0], [0, 1, 0, 0]
    i = [[0]*4 for _ in x]
    j = [[0]*4 for _ in x]
    i[2][0], i[0][2], j[2][1], j[1][2] = 1, -1, 1, -1
    term = sum(x[b]*j[a][c]*y[c]*i[a][b]
               for a, b, c in product(range(4), repeat=3))
    # Mixed derivative of -sin(s) sin(t).
    assert term == 1 and -term == -1


def rank_and_margins():
    for k in range(1, 12):
        powers = [a for a in product(range(k+1), repeat=4)
                  if sum(a) <= k and a[-1] <= 1]
        assert len(powers) == comb(k+3, 3) + comb(k+2, 3)
    b, radius = Q(119, 100), Q(1, 25)
    assert b-radius > 1
    assert 18 < b**17 and b**16 < 18
    a = Q(1, 2000)
    assert a < Q(3, 610) and 200*a*a < Q(1, 100)**2


if __name__ == "__main__":
    two_spin()
    skew_sign()
    rank_and_margins()
    print("CP232 inverse, mixed sign, rank and cap margins passed")
