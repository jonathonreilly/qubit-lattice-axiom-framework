"""Exact finite controls for BW273. No Wilson simulation."""
from fractions import Fraction as F


def mul(a, b):
    return [[sum(x * y for x, y in zip(u, v)) for v in zip(*b)] for u in a]


def power(a, k):
    c = [[1, 0], [0, 1]]
    for _ in range(k):
        c = mul(a, c)
    return c


def trace(a):
    return a[0][0] + a[1][1]


def test(n):
    # Positive half-kernel with counting measure on the two outputs.
    l = [[F(3, 4), F(1, 4)], [F(1, 4), F(3, 4)]]
    r = mul(l, l)
    z = lambda k: trace(power(r, k))
    assert z(n) == 1 + F(1, 4)**n
    # Tilt just the unlike edges. The top eigenvalue changes.
    a = [[F(5, 8), F(3, 16)], [F(3, 16), F(5, 8)]]
    norm = F(13, 16)
    assert trace(power(a, n)) == norm**n + F(7, 16)**n
    cols = mul(power(r, n//2 - 1), l)
    prob = expected = 0
    for col in zip(*cols):
        v = [col]
        value = lambda m: mul(mul(v, m), list(zip(*v)))[0][0]
        den = value(r)
        p = den / z(n)
        prob += p
        charge = sum(x*x for x in col) / den
        expected += p * charge
        assert norm < value(a) / den <= charge * norm
    assert prob == 1
    assert expected == z(n-1) / z(n) > 1
    assert expected**(n//2) <= z(n//2) / z(n)


for period in (8, 16, 24, 64):
    test(period)
p = F(2151298712, 10**10)
d = F(1, 100)
assert 3 - F(18, 10) - 1 - p + d < 0
assert 3 - F(36, 10) + d < 0
assert 3 - F(3, 2) - 1 - p > 0
# exp(pi) < exp(4) < 3^4. The sharper exp(pi)<27 follows
# from exp(3)<(11/4)^3, exp(1/7)<=7/6.
assert F(11, 4)**3 * F(7, 6) < 27
assert (1 - F(1, 27))**6 < F(9, 10)
print("BW273: heat increment, tilted norm, omitted denominator failure, powers and massless threshold passed.")
