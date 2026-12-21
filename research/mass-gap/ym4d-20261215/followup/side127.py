"""Finite rational tests of HS127. Run with python3 -B side127.py."""
from fractions import Fraction as F
from itertools import product
from math import prod


def run(n):
    p = [[F(1, 2*n) + F(i == h, 2) for i in range(n)] for h in range(n)]
    mu = [F(1, n)]*n
    nu = [sum(mu[h]*p[h][i] for h in range(n)) for i in range(n)]
    q = [[sum(mu[h]*p[h][i]*p[h][j] for h in range(n))
          for j in range(n)] for i in range(n)]
    cost = max(q[i][j]/nu[i]/nu[j] for i, j in product(range(n), repeat=2))
    second = sum(mu[h]*p[h][i]**2/nu[i] for h, i in product(range(n), repeat=2))
    assert second == sum(q[i][i]/nu[i] for i in range(n)) <= cost
    for k in (2, 3):
        error = F(0)
        for x in product(range(n), repeat=k):
            for y in product(range(n), repeat=k):
                def weight(shift):
                    return prod(mu[y[j]]*p[y[(j+shift) % k]][x[j]] for j in range(k))
                error += min(weight(0), weight(1))
        assert 2*error*cost**(2*k) >= 1
    # Replace the reflected copy by an independent marginal. Its joint
    # density has unit cost although the true posterior still has excess.
    assert second > sum(nu[i]**2/nu[i] for i in range(n))


for size in (2, 3, 4):
    run(size)
# A one-time independence control with a joint bit at the two times.
paths = [(u, u ^ k, v, v ^ k) for u, v, k in product(range(2), repeat=3)]
assert len({(u, v, b) for u, a, v, b in paths}) == 8
assert len({(u, a, v) for u, a, v, b in paths}) == 8
assert all(u ^ a == v ^ b for u, a, v, b in paths)
print("Three conditional joins, six cycle bounds and both adverse controls passed.")
