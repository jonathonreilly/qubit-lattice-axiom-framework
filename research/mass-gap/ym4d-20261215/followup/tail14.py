"""Exact finite checks for tail14.md."""

from fractions import Fraction as Q
from math import factorial

for r in [Q(1, 2), Q(2, 3), Q(3, 4)]:
    # r = exp(-gamma), one-dimensional inverse of massive Laplacian.
    def kernel(n):
        return r ** abs(n) / (1 / r - r)

    for n in range(-20, 21):
        assert (r + 1 / r) * kernel(n) - kernel(n + 1) - kernel(n - 1) == (n == 0)
    bump = {-1: Q(1, 6), 0: Q(1, 2), 1: Q(1, 3)}
    for D in (4, 8, 16):
        direct = sum(x * y * kernel(D + u + v)
                     for u, x in bump.items() for v, y in bump.items())
        assert direct == kernel(D) * sum(x * r**u for u, x in bump.items()) ** 2

# In three spatial dimensions, six derivatives plus two from the
# projection numerator, minus one from the temporal transform.
power = 3 + 6 + 2 - 1
assert power == 2 * (2 + 3)
for h in range(1, 11):
    rate = 4 * h
    moment = Q(1, rate)
    for k in range(1, 2 * power):
        moment *= Q(k, rate)
    assert moment / (6 * factorial(19)) == Q(1, 6 * rate**20)
assert 6 * 20 * factorial(19) == 6 * factorial(20)
assert Q(20, 21) - 1 < 0
print("finite kernel, reflection and moment checks passed")
