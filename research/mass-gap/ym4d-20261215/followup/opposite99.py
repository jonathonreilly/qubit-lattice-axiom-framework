"""Algebra controls for OC99. Finite Gram data and Dirichlet bridges."""
import math
import os
import resource
import sys

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
            "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    assert os.environ.get(key) == "1"
assert os.getpriority(os.PRIO_PROCESS, 0) >= 10

import numpy as np


def mixed_circle(d, noise):
    # Columns incorporate the square roots of the terminal reference masses.
    l = np.array([[0.9, 0.05, 0.15, 0.1], [0.2, 0.85, 0.05, 0.4],
                  [0.15, 0.1, 0.8, 0.3]])
    t = l @ l.T
    full = np.trace(np.linalg.matrix_power(t, 2*d))
    twice = np.trace(np.linalg.matrix_power(t, 4*d))
    pressure = math.log(full ** 2 / twice)
    k = np.linalg.matrix_power(t, 2*d - 1)
    # A disclosure channel from the terminal label, intentionally nonuniform.
    pi = np.array([0.1, 0.2, 0.4, 0.3])
    channel = (1 - noise) * np.eye(4) + noise * np.tile(pi, (4, 1))
    y = 0.
    for flip in channel.T:
        h = l @ np.diag(flip) @ l.T
        y += math.sqrt(np.trace(k @ h @ k @ h))
    tail = -2 * math.log(y / full)
    # Separate computation from conditional position probabilities.
    pair = (l.T @ np.linalg.matrix_power(t, d - 1) @ l) ** 2 / full
    assert abs(pair.sum() - 1) < 1e-13
    integral, info, wrong = 0., 0., 0.
    for flip in channel.T:
        z = pair * flip[:, None]
        mass = z.sum()
        post = z / mass
        pos, prior = post.sum(0), post.sum(1)
        for g, r in zip(*np.nonzero(post)):
            info += z[g, r] * math.log(post[g, r] / (prior[g] * pos[r]))
        rho = np.sqrt(post).T @ np.sqrt(post)
        purity = np.trace(rho @ rho)
        integral += mass * math.sqrt(purity)
        wrong += mass * purity
    assert abs(tail + 2 * math.log(integral)) < 2e-13
    assert -1e-13 <= tail <= min(pressure, 2 * info) + 2e-13
    if noise == 0:
        assert abs(tail) < 1e-13
    elif noise == 1:
        assert abs(tail - pressure) < 1e-13
    else:
        assert abs(tail + math.log(wrong)) > 1e-11
    print("period", 2*d, "noise", noise, "tail %.9g" % tail,
          "2 CMI %.9g" % (2 * info), "wrong %.9g" % (-math.log(wrong)))


def bridge(period, omega):
    n = period - 1
    mat = 2 * math.cosh(omega) * np.eye(n - 1)
    off = np.arange(n - 2)
    mat[off, off+1] = mat[off+1, off] = -1
    cov = np.linalg.solve(mat, np.eye(n-1))
    mid = np.array([period//2 - 1, period//2])
    central = cov[np.ix_(mid-1, mid-1)]
    exact = cov[mid-1, :][:, [0, -1]]
    formulas = np.stack([np.sinh(omega * (n-mid)), np.sinh(omega * mid)], 1)
    formulas /= math.sinh(n * omega)
    assert np.max(abs(exact - formulas)) < 2e-12
    cost = exact.T @ np.linalg.solve(central, exact)
    # Extend fixed values to zero at the boundaries by linear interpolation.
    ramp = np.array([np.interp(np.arange(n+1), [0, *mid, n], [0, *col, 0])
                     for col in formulas.T])
    grad = np.diff(ramp)
    trial = grad @ grad.T + 4 * math.sinh(omega/2)**2 * ramp @ ramp.T
    assert np.linalg.eigvalsh(trial - cost).min() > -1e-11
    assert np.linalg.norm(cost) * period * math.exp(0.25 * period * omega) < 50
    # Omitting the central difference gives the wrong precision for opposite endpoints.
    delta = exact @ np.array([1., -1])
    both = delta @ np.linalg.solve(central, delta)
    separate = (delta ** 2 / central.diagonal()).sum()
    assert both > separate
    return both / separate


def missed_scale():
    # A finite positive transfer with two nearly equal eigenvalues.
    # This control tests the size of D alone as the gap shrinks.
    for side in (8, 32, 128):
        p = 2 * math.ceil(math.log(side))
        energy = side ** -2
        defect = 2 * math.log1p(math.exp(-p * energy)) - math.log1p(math.exp(-2 * p * energy))
        assert defect > 0.68
        print("one soft level", side, "period", p, "defect %.9g" % defect)


if __name__ == "__main__":
    for half in (3, 5):
        for level in (0., 0.3, 0.9, 1.):
            mixed_circle(half, level)
    for b in (6, 8, 32, 128):
        ratios = [bridge(b, w) for w in (0.0001, 1 / b, 0.2, 1., 2.)]
        print("bridge period", b, "max precision ratio %.8g" % max(ratios))
    missed_scale()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    print("peak bytes", peak)
    assert peak < 2_000_000_000
