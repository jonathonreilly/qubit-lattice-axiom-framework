"""JC50. Exact deflation and recurrence controls on rational test spectra."""
from fractions import Fraction as F
from math import isqrt


def plus(u, v):
    w = [F(0)] * max(len(u), len(v))
    for p in (u, v):
        for i, c in enumerate(p):
            w[i] += c
    return w


def mul(u, v):
    w = [F(0)] * (len(u)+len(v)-1)
    for i, c in enumerate(u):
        for j, d in enumerate(v):
            w[i+j] += c*d
    return w


def ev(u, x):
    a = F(0)
    for c in u[::-1]:
        a = a*x+c
    return a


def cheb(n, b):
    p, q = [1], [-1, b]
    for _ in range(n):
        p, q = q, plus(mul([-2, 2*b], q), [-c for c in p])
    assert sum(map(abs, p)) <= 11**n
    return p


for den in (2, 5, 9, 16):
    delta, a, degree = F(1, den), isqrt(den), 25
    zs = [1-delta/i for i in (2, 3, 5)]
    c = cheb(a, 2)
    raw = cheb(degree, 2/(1-delta))
    p = [F(x, ev(raw, 1)) for x in raw]
    cost = F(1, ev(raw, 1))
    for z in zs:
        r = ev(c, z)
        assert 1-r >= (1-z)/(6*delta)
        assert ev(p, z) != 0  # skipping this root would leave a signal
        p = mul(p, [F(x, 1-r) for x in plus(c, [-r])])
        cost *= 2/(1-r)
    assert ev(p, 1) == 1 and all(ev(p, z) == 0 for z in zs)
    assert len(p) == 1+degree+a*len(zs)
    assert all(abs(ev(p, i*(1-delta)/50)) <= cost for i in range(51))
    assert cost < 1
    print("delta, deflating order, full degree, tested grid size", delta, a, len(p)-1, 51)
