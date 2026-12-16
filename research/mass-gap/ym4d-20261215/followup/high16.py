"""Exact rational budgets for high16.md. No simulation or Wilson data."""
from fractions import Fraction as F
from itertools import product
from math import ceil


def powers(e, r):
    t = F(7, 6)
    M, lam = t + e / 2, t + e
    G = t / 2                       # m^(-G)
    D = G + e / 4
    A = min(G + M, 2 * r)           # m^(-A)
    g = A - M                       # m^(-g)
    assert 0 <= r <= M <= lam
    assert G < D and D + G <= lam
    assert D + A + g <= 4 * r
    assert t + A + g <= 4 * r
    assert t + e / 2 <= M
    assert G <= 1                   # positive depth interpolation
    assert lam + r >= A
    assert lam + 3 * r - M >= A
    assert g + 2 * lam - M >= A
    assert ceil(10 / e) * e / 2 >= A
    if r >= F(9, 10):
        assert A >= F(7, 4) + e / 2
    return t - r - e / 2            # old MT/(lambda R) exponent


def shell(R, a, b, p):
    # Relative to p h, without absolute geometric constants.
    assert 1 <= a <= R
    if b < a:
        charge = (1 + F(min(p, R), a))**2 * F(min(a, p+b), b)
    else:
        charge = min(p, R+b)**2 * F(min(b, R), a)**4 * F(a, b**3)
    charge *= F(a, R)**2 / p
    assert charge <= 8


if __name__ == "__main__":
    old = []
    for e in (F(1, 100), F(1, 500)):
        for r in [F(i, 100) for i in range(117)] + [F(7, 6) + e / 2]:
            old.append(powers(e, r))
        assert powers(e, F(9, 10)) > 0
    sizes = [2**i for i in range(13)]
    count = 0
    for R, a, b, p in product(sizes, repeat=4):
        if a <= R:
            shell(R, a, b, p)
            count += 1
    print("passed", len(old), "power checks and", count, "shell checks")
