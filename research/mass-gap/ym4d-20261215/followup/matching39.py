"""MA39 finite algebra and comparison models. No Wilson sampling."""
from fractions import Fraction as Q
from math import factorial

# Angular integral in units pi^-2.  Ordinary area = 2*pi*d(omega_3).
angular = Q(2, 16) * (2 - Q(2, 3))
assert angular == Q(1, 6)
# Second-order sinc term from 1/2 * E cos^2(theta), including 1/(7!).
sinc2 = Q(1, 2) * Q(1, 3)
density = sinc2 * angular**2 * sum(
    Q((-1)**k * (1, 3, 3, 1)[k], 4 + k) for k in range(4))
assert density == Q(1, 6 * factorial(7))

# Gaussian Wick squares at two different buffers with covariance (t+s)^-4.
# Cross pairing is negative in their difference. Suppressing it predicts
# the wrong exponent, 8 rather than 10.
T = 10**6
def power(b):
    return Q(1, (T + b)**8)

true = 2 * (power(2) - 2*power(3) + power(4))
wrong = 2 * (power(2) + power(4))
expected = Q(2 * factorial(9), factorial(7))  # leading wave (e^-E-e^-2E)^2
assert abs(true * T**10 / expected - 1) < Q(1, 10000)
assert wrong * T**10 > 10**9 * expected

# Positive spectral returns with tiny overlap. Wait ratios rise even when
# both terms are tiny. A fixed shift of the spectrum multiplies each ratio.
ratios = []
for n in (2, 4, 16, 64):
    r, w = 1-Q(1, n), Q(1, n**8)
    def c(j):
        return Q(1, 4)**j + w*r**j
    steps = [c(j+1)/c(j) for j in (0, n, 8*n)]
    assert steps == sorted(steps)
    assert r - steps[-1] < Q(1, n**2)
    assert all(x / 2 <= Q(1, 2) for x in steps)
    ratios.append(round(float(steps[-1]), 8))
print('sinc density coefficient in scaled units', density)
print('two-buffer coefficient', expected, 'late ratios', ratios)
