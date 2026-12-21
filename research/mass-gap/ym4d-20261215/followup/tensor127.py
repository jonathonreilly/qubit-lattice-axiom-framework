"""Test the two cuts on finite positive kernels. No Wilson simulation."""

from itertools import product
from math import exp, isclose, log, log1p, tanh

import numpy as np


def transfer_test():
    w = np.array([0.91, 0.62, 0.91, 0.62]) / 2
    d, beta = 5, 1.3
    phase = np.pi * np.arange(4) / 2
    energy = 1 - np.cos(phase[:, None] - phase)
    projection = (np.eye(4) + np.roll(np.eye(4), 2, axis=0)) / 2

    def transfer(a):
        return np.outer(w, w) * np.exp(-a * energy)

    T = transfer(beta)
    lam = np.linalg.eigvalsh(T)[-1]
    R = T / lam
    power = np.linalg.matrix_power
    g = np.log(np.trace(projection @ power(R, 2 * d)))
    A = projection @ power(R, d - 1)
    nodes, weights = np.polynomial.legendre.leggauss(24)
    points = list(zip(beta * (nodes + 1) / 2, beta * weights / 2))

    def B(j):
        return w @ power(R, j) @ w

    previous = float("inf")
    for q in (0, 1, 4, 20):
        z = power(T, q) @ w
        z = z / (w @ z)
        t = d + 2 * q + 1

        def entries(a):
            F = transfer(a)
            D = -energy * F
            u, v = F @ z, D @ z
            return [(1, F @ A, D @ A),
                    (-1, np.outer(u, u) @ A,
                     (np.outer(u, v) + np.outer(v, u)) @ A)]

        assert np.allclose(entries(0)[0][1], entries(0)[1][1])
        tab = [(h, entries(a)) for a, h in points]
        cross = single = corners = 0.0
        for i, j in product(range(2), repeat=2):
            ei, x, _ = entries(beta)[i]
            ej, y, _ = entries(beta)[j]
            sign = ei * ej
            corners += sign * log(np.trace(x @ y))
            for h, left in tab:
                _, x, dx = left[i]
                single += h * sign * np.trace(dx @ y) / np.trace(x @ y)
                for k, right in tab:
                    _, zmat, dz = right[j]
                    W = np.trace(x @ zmat)
                    cov = (np.trace(dx @ dz) / W -
                           np.trace(dx @ zmat) * np.trace(x @ dz) / W**2)
                    cross += h * k * sign * cov
        target = g + 2 * log(B(t) / B(t + d))
        assert all(abs(v - target) < 2e-12 for v in (cross, single, corners))
        assert target <= previous + 1e-12
        assert -1e-12 <= target - g <= 2 * d / t * log(B(0) / B(t)) + 1e-12
        previous = target
        print(f"q={q:2d}  heat={g:.10g}  signed integral={cross:.10g}")


def check_forest():
    # Binary group test of the four-edge cancellation only.
    for a in (0.07, 0.13, 0.31):
        v = tanh(a)
        for k in (1, 2, 3, 4):
            total = 0.0
            for g in product((-1, 1), repeat=4):
                term = 1.0
                for i in range(k):
                    term *= 1 + v * g[i] * g[(i + 1) % 4]
                total += term / 16
            assert isclose(total, 1 + (v**4 if k == 4 else 0), abs_tol=1e-14)


def short_tail_control():
    d, t = 6, 51
    for n in (40, 80, 160):
        delta, rho = exp(-n), exp(-n / (2 * t))
        w = np.sqrt([1 - delta, delta])
        psi = w[::-1]
        P = np.outer(psi, psi)
        T = delta / 2 * (P + rho * (np.eye(2) - P))
        assert np.all((0 < T) & (T <= np.outer(w, w)))
        c = (psi @ w)**2

        def B(k):
            return c + (1 - c) * rho**k

        g = log1p(rho**(2 * d))
        excess = 2 * log(B(t) / B(t + d))
        assert abs(excess * t / (n * d) - 1) < 1e-6
        print(f"n={n:3d}  heat={g:.9g}  excess={excess:.9g}")


if __name__ == "__main__":
    transfer_test()
    check_forest()
    short_tail_control()
