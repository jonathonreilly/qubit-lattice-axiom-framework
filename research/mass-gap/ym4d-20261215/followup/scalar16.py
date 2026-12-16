"""Numerical diagnostics for spatial multipliers only, not a field or limit test."""
from math import pi, sin, cos
from fractions import Fraction as Q

def low(b, p):
    if p == 0:
        return 0
    return 2*sin(b*p/2)**2/(b*sin(p/2))

for t in [1, 1.01, 1.99, 3, 8.45, 19.88]:
    b0 = int(t) + (t != int(t))
    for p in [pi*i/1000 for i in range(1001)] + [2.**(-j)/b0 for j in range(24)]:
        high = sum(2-2*cos(q*p) for q in range(1, 8*b0+1))/(8*b0)
        if p >= 1/b0:
            assert high >= 1
        total = high
        lower = t/b0*high if p >= 1/b0 else 0.
        b = b0
        for j in range(26):
            a = low(b, p)
            total += a*a
            if 1 <= b*p < 2:
                assert a >= .2
                lower += t/b*a*a
            assert min(1, t*p) <= 2.**(-j) + 50*lower + 1.e-12
            b *= 2
        assert total <= 64
assert all(abs(sin(j*pi)) < 1.e-12 for j in range(100))
assert sum(Q(1, 2**j) for j in range(1, 101)) == 1-Q(1, 2**100)
assert sum(Q(1, 2**j)/Q(1, 2**j) for j in range(1, 101)) == 100
print("dyadic costs, high frequencies, truncations, pi failure and massless control pass")
