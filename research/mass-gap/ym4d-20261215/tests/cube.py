"""Exact finite checks for parts/cube.md. No Yang--Mills data."""
from fractions import Fraction as F
from itertools import combinations_with_replacement


def power(roots, j):
    return sum((v**j for v in roots), F(0))


def check():
    # A late-time test can hide a large first moment at time one.
    for n in (4, 32, 128, 512):
        weight, count = F(1, 2**n), 2**n
        assert count * weight**2 == F(1, 2**n)
        assert n * count * weight / (1 + count * weight) == F(n, 2)
        assert n * count * weight / (1 + count * weight) > count * weight**2
    # At rank two, elementary coordinates a=sum, b=product yield
    # p3=a^3-3ab and p4=a^4-4a^2 b+2b^2. Check at a repeated root.
    for t in (F(1), F(1, 3), F(2, 5)):
        roots = [t, t]
        a, b = sum(roots), t**2
        jac = (3*a*a-3*b)*(-4*a*a+4*b) + 3*a*(4*a**3-8*a*b)
        assert jac == -12*b**2 and jac != 0
        assert power(roots, 4)*power(roots, 6) - power(roots, 5)**2 == 0
    for r in (1, 2, 3, 4):
        seen = set()
        for roots in combinations_with_replacement([F(i, 5) for i in range(6)], r):
            row = tuple(power(roots, j) for j in range(3, 3+2*r))
            assert row not in seen
            seen.add(row)
            # Midpoint is order 3 between 2 and 4. Reversing the inequality
            # fails for a list of two distinct positive weights.
            assert power(roots, 3)**2 <= power(roots, 2)*power(roots, 4)
    pair = [F(1), F(1, 3)]
    assert not power(pair, 3)**2 >= power(pair, 2)*power(pair, 4)
    print("cube: exact list checks and negative controls passed")


if __name__ == "__main__":
    check()
