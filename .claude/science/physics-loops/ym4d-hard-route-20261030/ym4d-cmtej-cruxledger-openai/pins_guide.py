"""Test the two laws for drawing pins in a common bin. Quadrature is a guide."""

import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from numpy.polynomial.legendre import leggauss


def quadrature(intervals, roots, weights):
    nodes = []
    masses = []
    for left, right in intervals:
        half_width = (right - left) / 2
        nodes.extend((left + right) / 2 + half_width * roots)
        masses.extend(half_width * weights)
    return np.cos(2 * np.pi * np.array(nodes)), np.array(masses)


def within_bin(f, dx):
    c = 1 / 128
    p = dx * (1 + c * f**2) / (1 + 1 / 256)
    normalized = p / p.sum()
    pair_weights = np.outer(normalized, normalized)
    log_norm = np.log1p(c * f**2) / 2
    half_log_ratio = log_norm[:, None] + log_norm[None, :] - np.log1p(c * np.outer(f, f))
    return p.sum(), np.sum(pair_weights * half_log_ratio), np.sum(pair_weights * -np.expm1(-half_log_ratio))


def test(width, roots, weights):
    left, right = 0.25 - width / 2, 0.25 + width / 2
    bins = [quadrature([(left, right)], roots, weights),
            quadrature([(0, left), (right, 1)], roots, weights)]
    p, half_log, variation = np.array([within_bin(f, dx) for f, dx in bins]).T
    joint = np.array([[np.sum(np.outer(dx, dy) * (1 + np.outer(f, g) / 8)**2) / (1 + 1 / 256)
                       for g, dy in bins] for f, dx in bins])
    rows = joint / p[:, None]
    observed = p[0] * p[1] * np.sum((np.sqrt(rows[0]) - np.sqrt(rows[1]))**2)
    pieces = round(width**-4)
    collision = p**2 / np.array([1, pieces])
    collision /= collision.sum()
    wrong = collision @ half_log
    correct = p @ half_log
    within = p @ variation
    print(f"width={width:.6g} pieces={pieces} V_pi={observed:.8g} collision={wrong:.8g} "
          f"bin_first={correct:.8g} W={within:.8g}")
    assert within <= correct + 2e-13
    return observed < 1 / (4 * 7689) and wrong < 1 / (32 * 7689) and 1 / 256 > 1 / 7688


if __name__ == "__main__":
    roots, weights = leggauss(48)
    print(f"true_neutral_excited_over_vacuum={1 / 256:.9g}")
    hits = [test(1 / k, roots, weights) for k in (8, 16, 32, 64, 128)]
    assert any(hits)
