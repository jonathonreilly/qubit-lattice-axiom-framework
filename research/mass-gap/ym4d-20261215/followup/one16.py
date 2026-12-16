"""Exact power accounting for one16, plus a scalar cancellation check."""
from fractions import Fraction as F
from math import ceil


def budget(e):
    l = F(9, 7) + e
    r = F(9, 7) + e / 2
    d = r-l
    t, g, p = F(6, 7), -F(3, 7), F(4, 7)
    n = ceil(10/e) if e else 20
    assert max(t+r-2, 3*t-2, 1+g) == p
    assert max(t-r, t+r-2*l, t-2, p-l, t-l, r/2-l, d-t/2) <= g
    assert max(-F(1, 2), F(1, 2)-l, -F(3, 2), p-l) <= g
    stops = (3+g-2*r, 3+g-r-l, 3+g-2*l, 3-3*l,
             3-l+(n-1)*d, d, 2-2*l, r-2*l)
    if e:
        assert t+n*d <= g and max(stops) == -e / 2
        # k=0 potential has decay exponent three. Its weighted outer mass
        # estimate and the corresponding residual bound both lose a power.
        assert 2+r+g-2*l > 0 and 2+g-r > 0
        assert 1-l > g  # unrefined point frame estimate in the odd test
    else:
        assert d == stops[0] == 0
    print("slack", e, "depth", n, "outer residual", stops[0], "ratio", d)


def profile(m):
    # One-dimensional section with endpoints zero, zero-extended.
    b = [i*(m-i) for i in range(m+1)]
    k = [F(1, (m+i)**3) for i in range(m)]
    left = sum((b[i+1]-b[i])*k[i] for i in range(m))
    right = sum(b[i]*(k[i-1]-k[i]) for i in range(1, m))
    assert left == right and 0 < left <= F(3, m**4)*sum(b)


for e in (F(1, 100), F(1, 317), F(1, 10000), F(0)):
    budget(e)
for m in (2, 4, 32, 128):
    profile(m)
print("summation by parts passed")
