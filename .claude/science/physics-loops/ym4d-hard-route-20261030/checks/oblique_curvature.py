"""Exact checks on a critical sequence and on periodic two-state transfers.

Read one spin on the wall. The periodic tests use matrix powers, with
an image term from the opposite arc. The algebraic control uses full
curvature at every step, the largest permitted reading.
"""
from fractions import Fraction as F
from math import prod
from resource import RUSAGE_SELF, getrusage


def audit(m, value, test=None):
    n = 2**m
    w = lambda i: prod(range(i-4, i+5))
    signal = direct = measured = 0
    for i in range(5, n+1):
        d = value(i-1)-2*value(i)+value(i+1)
        q = d if test is None else (test(i-1)-test(i+1))**2
        assert 0 <= q <= d
        measured += w(i)*q
        direct += w(i)*d
        signal += prod(range(i-3, i+4))*value(i)
    edge = w(n+1)*value(n)-w(n)*value(n+1)
    assert edge >= 0 and direct-72*signal == w(5)*value(4)-edge
    cost = sum(256**k*value(2**k) for k in range(m+1))
    assert cost <= 65793*value(1)+32768*signal
    print(m, float(cost), float(measured/signal), float(m*(measured/signal-72)))
    assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000
    return m*(measured/signal-72)


def ring(m, r):
    length = 4*(2**m+1)
    # Powers of the unnormalized transition matrix [[b,a],[a,b]].
    b, a = r.denominator+r.numerator, r.denominator-r.numerator
    same, flip = [1], [0]
    for _ in range(length):
        x, y = same[-1], flip[-1]
        same.append(b*x+a*y)
        flip.append(a*x+b*y)

    def spin(j):
        t = length-j
        return F(same[j]*same[t]-flip[j]*flip[t], same[length])

    return audit(m, lambda i: spin(2*i), spin)


if __name__ == "__main__":
    for level in range(3, 10):
        assert audit(level, lambda i: F(1, i**8)) < 0
    for rate in (F(1, 2), F(2, 3), F(4, 5)):
        surplus = [ring(k, rate) for k in range(3, 9)]
        assert surplus[-1] > 0 and surplus[-1] > surplus[0]
