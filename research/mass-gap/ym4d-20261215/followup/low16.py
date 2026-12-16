"""Exact exponent and finite shell checks for low16, no Wilson sampling."""
from fractions import Fraction as F
from math import ceil


def powers(e):
    l = F(3, 2) + e
    r = F(3, 2) + e / 2
    d = r - l
    g = -F(1, 2)
    n = ceil(10 / e) if e else 1
    u = F(2, 3)
    centered = [-g + 1 + x for x in (-r, r - 2*l, n*d, -2)]
    centered += [1-l-g, d, r/2-l-g]
    cubic = [-u, u-l, u-2, 1-l]
    final = [2+g-r, 2+n*d, 2+g+r-2*l, 2+r-3*l, d, 1-l, r-1-l]
    if e:
        assert max(centered) <= 0
        assert max(cubic) <= g
        assert max(final) == -e / 2
        assert r < 2
        # Failure without a signed gain and without the frame convolution.
        assert 2+r-2*l > 0 and 2-l > 0
    else:
        assert d == final[0] == 0
    print("slack", e, "depth", n, "residual", final[0], "ratio", d)


def shells(m):
    # Maximum norm in four dimensions. Unit site and exact dyadic-free shells.
    mass = 1 + sum(F((2*b+1)**4-(2*b-1)**4, (1+b)**3)
                   for b in range(1, m+1))
    assert m <= mass <= 65*m
    # Matches a box test after normalization by m^-2.
    assert 1 <= mass / m <= 65


for e in (F(1, 100), F(3, 1000), F(1, 10000), F(0)):
    powers(e)
for m in (2, 4, 16, 64, 128):
    shells(m)
print("finite kernel shells passed")
