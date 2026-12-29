"""FS270. Exact finite algebra and adverse controls, with no simulation."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial


def clipping():
    # Every nonnegative even Taylor term after removal of the quadratic.
    cases = 0
    for power in (4, 6, 8, 10):
        for a in (Q(1, 3), Q(1), Q(5, 4)):
            def term(x):
                return (a * x) ** power / factorial(power)

            for t in range(1, 6):
                for i, j in product(range(-17, 18), range(-t, t + 1)):
                    b, z = Q(i, 2), Q(j, 2)
                    lhs = sum(min(term(b + s * z), term(t)) for s in (-1, 1))
                    assert lhs >= 2 * term(z)
                    cases += 1
    # Without the central restriction, clipping can reverse the bound.
    assert (min(2**4, 1) + min(0**4, 1)) < 2 * 1**4
    # If the shift may use the same noise, choosing B=-G destroys it.
    assert sum((z - z)**4 for z in (-1, 1)) < sum(z**4 for z in (-1, 1))
    return cases


def cube():
    for n in (2, 3, 5):
        w = {}
        for x in product(range(n), repeat=4):
            for axes in combinations(range(4), 2):
                i, j = sorted(set(range(4)) - set(axes))
                for a, b in product(range(2), repeat=2):
                    y = list(x)
                    y[i] += a
                    y[j] += b
                    key = (tuple(y), axes)
                    w[key] = w.get(key, Q(0)) + Q(1, 4*n*n)
        assert max(w.values()) == Q(1, n*n)
        assert sum(w.values()) == 6*n*n
        assert sum(t*t for t in w.values()) == 6 * (1 - Q(1, 2*n))**2
        # A shared, centered sign at amplitude n^-2 contributes one.
        assert (n**4 * Q(1, n*n) / n**2)**2 == 1
        # Compare seam faces counted directly with the tiling bound.
        changed = sum(x[i] == n-1 or x[j] == n-1
                      for x in product(range(n), repeat=4)
                      for i, j in combinations(range(4), 2))
        assert changed == 6*n*n*(2*n-1) <= 12*n**3


def pressure():
    c = Q(9, 2)
    for n in (2, 8, 16, 64):
        v = Q(1, n*n)
        for slope, excess in ((v/n, Q(2, n)), (v, Q(2))):
            def p(x):
                return c*x*x/2 + slope*abs(x)

            assert (p(v) + p(-v) - 2*p(0))/v**2 == c + excess
            assert (p(v/2) + p(-v/2) - 2*p(0))/(v/2)**2 == c + 2*excess
    # Geometric interpolation of raw weights gives the affinity exactly.
    lo, hi = (1, 4, 9), (16, 1, 4)
    mid = (4, 2, 6)
    assert all(x*y == z*z for x, y, z in zip(lo, hi, mid))
    affinity2 = Q(sum(mid)**2, sum(lo)*sum(hi))
    assert 0 < affinity2 < 1
    assert affinity2**2 < affinity2
    # Distinct Perron divisors change the ratio.
    assert Q(2*5, 3**2)*affinity2 != affinity2


def waits():
    for m in (3, 9, 27):
        slow, fast = Q(m*m, m*m+1), Q(m, m+1)
        assert slow**(2*m) >= 1 - Q(2, m)
        assert fast**(2*m) <= Q(1, 4)
        for r in (slow, fast, Q(1)):
            for wait in (0, m, m*m):
                assert r**(2*(wait+m)) / r**(2*wait) == r**(2*m)


if __name__ == "__main__":
    count = clipping()
    cube()
    pressure()
    waits()
    print("FS270 rational checks passed", count, "clipped-term cases")
