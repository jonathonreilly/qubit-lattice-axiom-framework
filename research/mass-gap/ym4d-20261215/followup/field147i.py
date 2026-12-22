"""Small matrix and Fourier checks for PF147i."""

from itertools import product
from math import exp

import numpy as np

from flat147i import curl


def compare(s, theta, root):
    # Use the actual deleted-edge matrix at one real or one charged color.
    n = (s,) * 4
    a, _ = curl(n, theta, root)
    rows = list(product(range(s), repeat=4))
    points = [(0, 0, 0, 0), (0, 0, 0, 1), (1, 1, 0, 0), (1, 0, 0, 1)]
    selected = a[[6 * rows.index(x) for x in points]]
    gram = a.conj().T @ a
    b = np.linalg.solve(gram, selected.conj().T)
    assert np.max(abs(gram @ b - selected.conj().T)) < 1e-9
    actual = selected @ b
    symbol = np.zeros_like(actual, dtype=complex)
    for k in rows:
        p = (2 * np.pi * np.array(k) + theta) / s
        nu = np.sin(p / 2) ** 2
        if sum(nu) > 0:
            wave = np.exp(1j * np.array(points) @ p)
            symbol += np.outer(wave, wave.conj()) * sum(nu[:2]) / sum(nu) / s ** 4
    err = np.max(abs(actual - symbol))
    assert err < 1e-9
    if root is not None:
        real = np.block([[symbol.real, -symbol.imag], [symbol.imag, symbol.real]])
        full = np.block([[selected.real, -selected.imag], [selected.imag, selected.real]])
        real_b = np.block([[b.real, -b.imag], [b.imag, b.real]])
        assert np.max(abs(real - full @ real_b)) < 1e-9
        assert np.max(abs(symbol.imag)) > 1e-5
    print("grid", s, "root", root, "projection error", float(err))


def gauss(cov, mean):
    a = np.eye(len(mean)) + 2 * cov
    chol = np.linalg.cholesky(a)
    return exp(-mean @ np.linalg.solve(a, mean)) / np.prod(chol.diagonal())


def gaussian_test():
    v = 0.4
    a = np.eye(3) * v
    base = np.array([[1., 0.2, -0.4], [-0.2, 1., 0.3], [0., -0.1, 1.]])
    for u in (0.05, 0.01, 0.002):
        zero = np.zeros(3)
        cross = base * u
        cov = np.block([[a, cross], [cross.T, a]])
        connected = gauss(cov, np.zeros(6)) - gauss(a, zero) ** 2
        leading = 2 * (1 + 2 * v) ** (-5) * np.sum(cross ** 2)
        assert abs(connected / leading - 1) < 6 * u ** 2
        shift = u * np.array([1., -0.5, 0.])
        shifted = gauss(cov, np.tile(shift, 2)) - gauss(a, shift) ** 2
        assert abs(shifted - connected) < 3 * u ** 3
        cov = np.block([[a, np.eye(3) * u], [np.eye(3) * u, a]])
        assert abs(gauss(cov, np.zeros(6)) - ((1 + 2 * v) ** 2 - 4 * u ** 2) ** -1.5) < 1e-13
    print("Gaussian tests", 3)


if __name__ == "__main__":
    for side in (2, 3, 4):
        compare(side, np.zeros(4), None)
        compare(side, np.array([0.2, -0.3, 0., 1.4]), 3)
    gaussian_test()
