"""Exact controls for VE314. No Wilson spectral input."""
from fractions import Fraction as F


def score(weights):
    total = 1 + sum(weights)
    return max((x * (total - x)**7 for x in weights), default=0)


x = F(4, 5)
assert score([x]) == x < 1 < x * (1 + x)**7
assert score([1]) == 1
assert score([x, x]) > 1
tiny = F(1, 4096)
assert score([tiny] * 8192) < 3**7 * tiny < 1
assert (1 + 8192 * tiny**2) / 9 < F(12, 100)
for k in (2, 10, 100, 10000):
    p = F(1, k**3)
    r = 1 - F(1, k)
    a, b = (1 - r) * p, (1 - r) * (1 - p)
    assert (1 - p) * a == p * b
    assert (1 - a) * (1 - b) - a * b == r == score([r])
    assert score([x**k]) == x**k
    h = 1 + F(1, k)
    y = h**-7
    assert score([y, h - 1]) >= y * h**7 == 1
print("VE314 exact controls passed")

# Finite cyclic group. A nonnegative vector on three adjacent sites.
for size in (4, 5, 7, 9, 17):
    v = [1, 2, 3] + [0] * (size - 3)
    normsquared = sum(t*t for t in v)
    corr = [F(sum(a*b for a, b in zip(v, v[i:] + v[:i])), normsquared)
            for i in range(size)]
    avg = F(sum(v)**2, size*normsquared)
    assert avg == sum(corr) / size
    assert avg >= sum(c*c for c in corr) / size >= F(1, size)
    # Endpoint fallback, including a forced weight below 1.
    x = F(1, size)
    z = (1 + x)**-7
    total = 2 + x
    assert z * (total - z)**7 >= 1
print("VE314 scalar controls passed")

# First two score reduction. Verify the convex endpoints by seventh powers.
from itertools import combinations_with_replacement
Dmax = F(147,100)
for v in (F(1,6),F(1,4)):
    assert v*(Dmax-v)**7 > 1
assert F(1,4)*F(5,4)**7>1
assert F(41,400)*F(547,400)**7 < F(92,100)
for a,b,c in combinations_with_replacement([F(i,24) for i in range(25)],3):
    for extra in (0,F(1,11),F(2)):
        D=1+a+b+c+extra
        g=lambda t: t*(D-t)**7
        if g(b)<1:
            assert g(a)<=max(g(b),F(92,100))
assert F(2,5)*F(11,10)**7 < 1 < F(1,10)*F(14,10)**7
print("VE314 first two scores and one-score failure verified")
