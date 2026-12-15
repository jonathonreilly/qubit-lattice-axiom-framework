"""Finite algebra checks for band14.md, no Wilson estimates certified."""

from fractions import Fraction as Q
from itertools import product
from math import exp, factorial, log, log1p


def phi(x):
    return x * (1 - x) ** 2


for k in range(101):
    x = Q(k, 100)
    assert 0 <= phi(x) <= Q(4, 27)
    assert abs((1 - x) * (1 - 3 * x)) <= 1
    for t in (1, 2, 5, 11, 39):
        u, v = x ** (4 * t), x ** (4 * (t + 1))
        assert abs(phi(u) - phi(v)) <= u - v <= Q(1, t)

# Atomic Laplace model, x = exp(-4E). Convolution multiplies x.
base = {Q(2, 3): Q(1, 7), Q(1, 2): Q(2, 9)}
convolution = {Q(1): Q(1)}
mu = {}
for k in range(1, 11):
    step = {}
    for x, p in convolution.items():
        for y, q in base.items():
            step[x * y] = step.get(x * y, 0) + p * q
    convolution = step
    if k % 2 == 0:
        for x, p in step.items():
            mu[x] = mu.get(x, 0) + p / factorial(k + 1)
D = []
for j in range(7):
    c = sum(p * x**j for x, p in base.items())
    D.append(sum(c**k / factorial(k + 1) for k in range(2, 11, 2)))
    assert D[j] == sum(p * x**j for x, p in mu.items())
assert D[0] - 2 * D[1] + D[2] == sum(p * (1 - x) ** 2 for x, p in mu.items()) > 0

for p, nbits in product((Q(1, 2), Q(1, 5), Q(1, 256)), (1, 3, 8)):
    cov = [0] * nbits
    for bits in product((0, 1), repeat=nbits):
        prob = p ** sum(bits) * (1 - p) ** (nbits - sum(bits))
        for i, b in enumerate(bits):
            cov[i] += prob * any(bits) * (b - p)
    assert sum(c**2 / (p * (1 - p)) for c in cov) == (
        nbits * p * (1 - p) ** (2 * nbits - 1)
    )

# Floating-point illustration only, eta = 1/8.
for J in (4, 8, 16, 32, 64):
    m = 2**J
    n = int(48 * m**2 * log(m))
    u = n // 8
    lo, hi = 0.0, 8.0
    for _ in range(60):
        c = (lo + hi) / 2
        val = n**3 * sum(log1p(exp(-c * u / (m * 2**j))) for j in range(J + 1))
        if val > log(1.25):
            lo = c
        else:
            hi = c
    print(f"J={J}, approximate c_m={c:.8f}")
print("finite algebra passed")
