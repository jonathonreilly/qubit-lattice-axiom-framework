"""Finite checks for WP144. Exact arithmetic only, no Wilson limit replay."""
from fractions import Fraction as Q
from math import factorial


def exp_lower(x, n=42):
    assert x >= 0
    return sum(x**j / factorial(j) for j in range(n + 1))


def exp_upper(x, n=42):
    assert 0 <= x < n + 2
    return exp_lower(x, n) + x**(n+1) / factorial(n+1) / (1 - x / (n + 2))


# Frequency shell volume. pi < 22/7 by the positive integral
# of x^4(1-x)^4/(1+x^2) on [0,1].
a, b = Q(2,5), Q(6,5)
root2 = Q(99,70)
assert root2**2 > 2
assert (b**3 - a**3) / (6 * Q(22,7)**2 * root2) > Q(19,1000)
# Log concavity criterion for lower envelope.
z = b / 2
cosh_upper = (exp_upper(z) + 1 / exp_lower(z)) / 2
assert cosh_upper**2 < 2
for x in (a, b):
    r_lo, r_hi = 1 / exp_upper(x), 1 / exp_lower(x)
    assert r_lo * (1 - r_hi)**2 / (4*x) > Q(3,100)

# K >= 100*(2c0+5) gives v/(kr) >= 1.98 despite the integer rounding.
assert 2 / (1 + Q(1,100)) >= Q(198,100)
h = Q(2,100)
gave = 3 * Q(28,1000) * h
t = (Q(11,10) * h / Q(99,100))**2
# -log(1-t) <= t/(1-t).
paid = Q(5,100000) + Q(3,2)*t/(1-t)
assert gave - paid > Q(8,10000)
rate = Q(8,10000)*Q(18,1000)*Q(198,100)**3/2
assert rate > Q(558892,10**10) > Q(558,10**7)
assert 8 / exp_lower(Q(63**3,20000)) < Q(3,100000)
assert 8 / exp_lower(Q(39**3,20000)) < Q(1,2)
assert exp_lower(Q(12,1000)*1024) > 20000

# A hidden neutral level, invisible to a chosen mark, forces purity
# at most (1+x^2)/(1+x)^2 for the four identical abstract blocks.
for m in (16, 64, 4096):
    x = 1-Q(1,m)
    purity = (1+x*x)/(1+x)**2
    assert purity - Q(1,2) == (1-x)**2 / (2*(1+x)**2)
    assert (1+x*x)/(1+x)**2 < Q(50175,100000)
print("WP144 shell, time gaps, entropy constants, purity bounds and hidden mode OK")
