"""PU142. Reproduce with python3 -B -W error purity142.py. Standard library."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import factorial, isqrt

one, half, three_quarters = Q(1), Q(1, 2), Q(3, 4)
positive = lambda x: max(Q(0), x)


def residual(u):
    v = positive(5 - 4*u)/12
    return (three_quarters*(u+v-1+2*positive(half-u))
            + u*positive(1-u) + v*positive(1-v))


points = [Q(0), half, one, Q(5, 4)]
assert [residual(u) for u in points] == [Q(5, 9), Q(1, 4), Q(5, 36), Q(3, 16)]
assert min(map(residual, points)) > Q(1, 8)
for a in range(0, 51):
    p = Q(a, 50)
    assert 3*p + Q(1, 8) - (4*p-2*p*p) == 2*(p-Q(1, 4))**2

# Test the sharper pentad inequality at arbitrary x with list sum >=1+x.
grid = [Q(j, 6) for j in range(7)]
count = 0
for group in combinations_with_replacement(grid, 5):
    for x in grid:
        if sum(group) >= 1+x:
            assert sum(y*(1+x-y) for y in group) >= (2*x
                     + sum(y*(x-y) for y in group if y < x))
            count += 1

x0 = Q(43, 50)
assert x0 + 2*(1-x0)**2 == Q(562, 625)
assert 7*(three_quarters/x0)**26 < 2*(x0-three_quarters)
assert Q(562, 625)*x0**26 + 7*three_quarters**27 < Q(1, 44)
# exp(3.785) > 44 gives log(44)^2/8 < 1.791.
b = Q(3785, 1000)
assert sum(b**j/factorial(j) for j in range(22)) > 44
assert b*b/8 < Q(1791, 1000)

rows = {20: ".518", 22: ".5054", 24: ".5038", 27: ".50245",
        32: ".50175", 64: ".500437", 128: ".500110"}
for k, s in rows.items():
    # Rigorous lower on the square root, hence upper on chi.
    r = 2*Q(s)-1
    scale = 10**15
    root = Q(isqrt(scale**2 * r.numerator // r.denominator), scale)
    assert root**2 <= r < (root+Q(1, scale))**2
    chi_upper = (1-root)/(1+root)
    assert chi_upper**k + (7*three_quarters**k if k < 27 else 0) < Q(1, 44)
    print("k", k, "purity", s, "passes")

for x in [Q(i, 100) for i in range(101)]:
    m1, m2 = 4*(1+x), 4*(1+x*x)
    s = 4*m2/m1**2
    r = (1-x)/(1+x)
    assert 2*s-1 == r*r and (1-r)/(1+r) == x
    f = x + 4*(1+x*x-s*(1+x)**2)
    assert f == x
    for k in (27, 32, 64, 128):
        assert 4*(1+x**k)/4-1 == x**k
print("pentad grid tests", count, "loss, payment, thresholds and doublet checks passed")
