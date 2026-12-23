"""Check the two-sided prediction and two different window powers."""
import numpy as np
from numpy.polynomial.legendre import leggauss


def quadrature(low, high, order=100):
    nodes, weights = leggauss(order)
    return low + (nodes + 1) * (high - low) / 2, (high - low) * weights / 2


# Build a period-four Gaussian covariance by assembling the exact interval
# actions on a nonuniform grid. Predict each difference from three points.
errors = []
wrong = []
for r in (0.4, 1.3, 3.5):
    for a in (0.71, 1.9, 2.56, 3.41):
        d = 0.16
        eps = 0.02
        offsets = np.array([-d, -eps, 0.0, eps, d])
        times = np.r_[offsets, a + offsets]
        sizes = np.diff(np.r_[times, times[0] + 4])
        Q = np.zeros((len(times), len(times)))
        for index, h in enumerate(sizes):
            endpoints = [index, (index + 1) % len(times)]
            Q[np.ix_(endpoints, endpoints)] += (
                r / np.sinh(r * h) * np.array([[np.cosh(r * h), -1], [-1, np.cosh(r * h)]])
            )
        cov = np.linalg.inv(Q)
        derivative = np.eye(len(times))[[3, 8]] - np.eye(len(times))[[1, 6]]
        derivative *= r / np.sinh(r * eps)
        pins = [0, 2, 4, 5, 7, 9]
        predicted = np.linalg.solve(cov[np.ix_(pins, pins)], cov[pins] @ derivative.T).T
        expected = r / np.sinh(d * r) * np.array([[-1, 0, 1, 0, 0, 0],
                                                  [0, 0, 0, -1, 0, 1]])
        direct = -(derivative @ cov @ derivative.T)[0, 1]
        goal = 2 * r * np.cosh((a - 2) * r) / np.sinh(2 * r)
        errors.extend([np.max(abs(predicted - expected)), abs(direct - goal)])
        wrong.append(abs(direct - 2 * r * np.exp(-a * r)))
assert max(errors) < 1e-10
assert max(wrong) > 0.5
print("pin maximum error, omitting circle images", max(errors), max(wrong))


def f(x):
    return x**3 / (3 * np.pi**2 * np.sinh(2 * x))


r, weights = quadrature(0, 30, 128)
mass = weights @ f(r)
assert abs(mass - np.pi**2 / 384) < 1e-13
print("half mass, endpoint ratio", mass, mass / (4 * np.pi**2 / 4**4))

# One positive Hermite term of (10). Use a radial Schwartz profile for
# quadrature, not the compactly supported multiplier of the proof.
alpha = weights * r**5 * np.exp(-r**2)
nu = alpha / np.sinh(2 * r) / (alpha @ (1 / np.tanh(2 * r)))
limit = 2 * nu @ f(r)
for h in (0.1, 0.03, 0.01, 0.003):
    x, w = quadrature(0, h, 32)
    cubic = 2 * w @ f(x) / h**3
    linear = w @ (f(x[:, None] - r) + f(x[:, None] + r)) @ nu / h
    print("half-width, cubic quotient, linear quotient", h, cubic, linear)
assert abs(9 * np.pi**2 * cubic - 1) < 1e-5
assert limit > 1e-4 and abs(linear / limit - 1) < 1e-5

# Recovering alignment using separate magnetic coordinates.
rho = []
for scale in [1, 4, 16, 64]:
    rho.append((alpha @ (1 / np.sinh(2 * r / scale))) /
               (alpha @ (1 / np.tanh(2 * r / scale))))
assert rho[0] < 0.5 and rho[-1] > 0.998
print("endpoint correlations", np.array(rho))
