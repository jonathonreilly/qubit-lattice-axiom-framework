"""SC183i. Regress on raw rows of a coloured, twisted, finite cyclic Gaussian."""

from math import cosh, pi, sinh, tanh

import numpy as np
from scipy.integrate import quad
from scipy.spatial.transform import Rotation


def covariance(n, omega, rotations):
    # Rows of the design matrix are the actual nearest-neighbour differences.
    e = np.eye(3 * n).reshape(n, 3, -1)
    faces = (e - rotations @ np.roll(e, -1, axis=0)).reshape(3 * n, -1)
    design = np.vstack((faces, 2 * sinh(omega / 2) * np.eye(3 * n)))
    return np.linalg.inv(design.T @ design), e


def regress(cov, reading, pins):
    return np.linalg.solve(pins @ cov @ pins.T, pins @ cov @ reading.T).T @ pins


def variance(cov, rows):
    return rows @ cov @ rows.T


def check(n, k, x, rotations):
    j = n // 2
    a, b = j - k, j + k
    omega = x / n
    cov, e = covariance(n, omega, rotations)
    forward = e[0] - rotations[0] @ e[1]
    backward = e[0] - rotations[-1].T @ e[-1]
    pins = np.vstack((e[0], e[a]))
    half = np.vstack((e[0], e[j]))
    first = regress(cov, forward, pins)
    second = regress(cov, backward, pins)
    middle = regress(cov, forward, half)
    p = n // 8
    early = regress(cov, forward, np.vstack((e[0], e[p])))
    # Project the early prediction again, using only the actual display.
    projected = regress(cov, early, pins)
    err = [np.max(np.abs(projected - first))]
    for r, u, v in [(a, k, first - middle), (p, a - p, early - first)]:
        pred = sinh(omega) * sinh(u * omega) / (sinh(r * omega) * sinh((u + r) * omega))
        err.append(np.max(np.abs(variance(cov, v) / pred - np.eye(3))))

    holonomy = np.eye(3)
    for rotation in rotations:
        holonomy = holonomy @ rotation
    phase = np.linalg.eigvalsh((holonomy + holonomy.T) / 2)
    diag = sinh(omega) * (1 / tanh(a * omega) + 1 / tanh(b * omega))
    rho2 = (sinh(k * omega) / sinh(j * omega)) ** 2
    theta = (1 - phase) / (2 * sinh(j * omega) ** 2)
    pred = np.sort(diag * (rho2 + theta) / (1 + theta))
    actual = np.linalg.eigvalsh(variance(cov, first - second))
    err.append(np.max(np.abs(actual / pred - 1)))
    return max(err), float(np.max(abs(actual - diag * rho2)))


def main():
    rng = np.random.default_rng(183)
    cases = []
    for n in (16, 22, 36):
        for k in (1, n // 4):
            for x in (0.15, 2, 7):
                for twists in (np.repeat(np.eye(3)[None], n, axis=0),
                               Rotation.random(n, random_state=rng).as_matrix()):
                    cases.append(check(n, k, x, twists))
    error, wrong = np.max(cases, axis=0)
    print("regressions", len(cases), "max error", error, "ignoring rotation", wrong)
    assert error < 2e-8 and wrong > 0.01

    # Radial trace in per-link units, through x=90.
    for coefficient, fun in [
        (32 * pi**2 / 3, lambda x: 2 * x**5 / tanh(x / 2) / sinh(x / 2) ** 2),
        (16 * pi**2 / 15, lambda x: x**4 / sinh(x / 2) ** 2),
        (4 * pi**2, lambda x: 2 * x**3 / sinh(x / 2)),
    ]:
        value = quad(fun, 0, 90, epsrel=1e-12)[0] / pi**2
        print("radial coefficient", value, "absolute difference", abs(value - coefficient))
        assert abs(value - coefficient) < 1e-10


if __name__ == "__main__":
    main()
