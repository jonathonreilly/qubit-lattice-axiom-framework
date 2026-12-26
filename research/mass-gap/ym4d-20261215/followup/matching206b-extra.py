"""Exact finite checks for the supplement, OpenAI/gpt-6.3-astra/max gap-20261226-206b.
These checks do not simulate a Wilson law or certify a limiting estimate.
"""

from fractions import Fraction as F
from itertools import product


def mul(z, w):
    x, y = z
    a, b = w
    return x*a-y*b, x*b+y*a


def clover():
    unit = [(F(1), F(0)), (F(0), F(-1)), (F(3, 5), F(4, 5)),
            (F(-5, 13), F(12, 13))]
    for x, y, z in product(unit, repeat=3):
        # Sum the eight translated coefficients first, then square.
        terms = []
        for a, b, c in product((1, -1), repeat=3):
            xx = x if a < 0 else (1, 0)
            yy = y if b < 0 else (1, 0)
            zz = (z[0], c*z[1])
            terms.append(tuple(c*t/4 for t in mul(mul(xx, yy), zz)))
        square = sum(sum(row)**2 for row in zip(*terms))
        expected = 4*z[1]**2 * (1+x[0])/2 * (1+y[0])/2
        assert square == expected
    # At zero momentum replacing subtraction by addition gives 4, not zero.
    assert sum(F(1, 4) for _ in range(8))**2 == 4


def curvature():
    # Coefficient of z^2 in pi^2 K_0(e_i + z e_3), by binomial expansion.
    second = []
    for i in range(4):
        a = 2*(i == 3)
        value = lambda k: -k + k*(k+1)*a*a//2
        second.append(2*(value(2) - 2*(i in (1, 2))*value(3)))
    assert second == [-4, 8, 8, 20]
    assert F(second[0]**2, max(x*x for x in second)) == F(1, 25)
    f = lambda x: x**7 - 7*x**2 + 3*x + 5
    for d in range(1, 13):
        b = 2*d
        for x in range(-10, 11):
            a = sum((b-abs(j))*(2*f(x+j)-f(x+j-1)-f(x+j+1))
                    for j in range(1-b, b))
            assert a == 2*f(x)-f(x+b)-f(x-b)
    # beta=m^r, d=m^a. Negative exponents pay the two logs.
    cost = lambda r, a: 12-3*a-F(r, 2)
    assert cost(25, 0) < 0 and cost(24, 0) == 0
    assert cost(19, F(9, 10)) < 0 and cost(18, F(9, 10)) > 0


def good_indices(increments, H):
    S = [0]
    for v in increments:
        S.append(S[-1]+v)
    good = [j for j, v in enumerate(S)
            if all(abs(v-z) <= H*abs(j-k) for k, z in enumerate(S))]
    assert H*(len(S)-len(good)) <= 2*S[-1]
    return good


def scales():
    for jumps in product((0, 1, 3, 8), repeat=6):
        good_indices(jumps, 4)
    K = 128
    seq = [0]*K
    seq[60], seq[61] = 127, 129
    good = set(good_indices(seq, 32))
    assert 61 not in good
    assert len(good.intersection(range(32, 97))) >= 48
    # Floors for the two directions of comparison, including non-dyadic starts.
    for m in range(97, 173):
        for j in range(1, 6):
            for k in range(1, j+1):
                b = m//2**j
                assert b//2**k == m//2**(j+k)
                assert (2**k)*b <= m//2**(j-k)
    # Unit changes. A given lattice edge gives smaller physical rates at m'.
    m, b, period = 2**30, 2**20, 3*2**32
    assert F(period, m) == F(b, m)*F(period, b)
    assert F(period, m) != F(period, b)


if __name__ == "__main__":
    clover()
    curvature()
    scales()
    print("matching206b-extra: clover, curvature, powers, scale selection and units passed")
