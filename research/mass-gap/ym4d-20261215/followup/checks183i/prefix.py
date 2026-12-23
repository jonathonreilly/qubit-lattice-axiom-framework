"""Finite failure of convexity in SL183i's retained length. Exact rational bounds."""
from fractions import Fraction as Q
import numpy as np

# A search with seed 2328 suggested this example. Round and use exact powers.
t = np.array([[2816530, 16856, 5525],
              [16856, 2814924, 12],
              [5525, 12, 4673774]], dtype=object)
assert (t > 0).all() and (t == t.T).all()
assert all(2*t[i, i] > sum(t[i]) for i in range(3))


def log_unit(x):
    assert 1 <= x <= 2
    y = (x-1)/(x+1)
    # Positive remainder <= 2*(1/3)^41/(1-1/9).
    return 2*sum(y**j/j for j in range(1, 40, 2))


def log_bounds(x):
    k = 0
    while x < 1:
        x *= 2
        k -= 1
    while x > 2:
        x /= 2
        k += 1
    estimate = log_unit(x) + k*log_unit(Q(2))
    error = Q(3*(1+abs(k)), 3**41)
    return estimate-error, estimate+error


def pair(n, l):
    w = np.linalg.matrix_power(t, l)*np.linalg.matrix_power(t, n-l)
    return [Q(int(a), int(w.sum())) for a in w.flat]


def divergence(l):
    rows = [(a, log_bounds(a/b)) for a, b in zip(pair(34, l), pair(32, l))]
    return [sum(a*ends[i] for a, ends in rows) for i in range(2)]


p, q, r = map(divergence, (14, 15, 16))
lower = p[0] - 2*q[1] + r[0]
upper = p[1] - 2*q[0] + r[1]
assert p[1] < q[0] and q[1] < r[0] and upper < 0
print("D(14)-2D(15)+D(16) in units of 1e-15 between integers",
      lower*10**15//1, upper*10**15//1+1)
