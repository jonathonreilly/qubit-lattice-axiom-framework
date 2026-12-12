"""Floating-point falsifiers for the three preregistered tests in row 2282."""

import math
import os
import resource
import sys

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np


def poisson_tail(mean, cap):
    if mean == 0:
        return 0.0
    term = math.exp(-mean + (cap + 1) * math.log(mean) - math.lgamma(cap + 2))
    terms = [term]
    for degree in range(cap + 2, cap + 500):
        term *= mean / degree
        terms.append(term)
        if term < 1e-22 and degree > mean:
            break
    return math.fsum(terms)


def wilson_test():
    largest_error = 0.0
    cases = 0
    for beta in (0.0, 0.5, 2.0, 8.0, 20.0):
        for cap in (0, 4, 16, 40, 70):
            tail = poisson_tail(2 * beta, cap)
            for i in range(257):
                x = math.cos(math.pi * i / 256)
                mu = beta * (1 + x)
                terms = [1.0]
                for degree in range(1, cap + 1):
                    terms.append(terms[-1] * mu / degree)
                approx = math.exp(-2 * beta) * math.fsum(terms)
                exact = math.exp(-beta * (1 - x))
                loss = 1 - approx / exact
                largest_error = max(largest_error, -loss, loss - tail, -approx)
                cases += 1
    print(f"G1 cases={cases} max_violation={largest_error:.4g} tolerance=2e-13")
    assert largest_error < 2e-13


def noncommuting_test():
    basis = np.array([[1.0, 0.25], [0.25, 0.75], [0.5, 0.25]])
    v = np.array([0.125, 0.5, 0.25])
    kept = basis @ basis.T
    full = kept + np.outer(v, v)
    eigenvalues = np.linalg.eigvalsh(full)[::-1]
    print(f"G2 commutator_norm={np.linalg.norm(full @ kept - kept @ full):.7g}")
    for time in (1, 2, 3, 8):
        trace = sum(eigenvalues**time)
        escaped = eigenvalues[2] ** time / trace
        lost = np.trace((full - kept) @ np.linalg.matrix_power(full, time - 1)) / trace
        print(f"G2 t={time} spectral_tail={escaped:.8g} one_seam_loss={lost:.8g}")
        assert 0 <= escaped <= lost + 2e-13


def low_pair_test():
    for time in (3, 8, 16):
        weights = np.array([1.0, 1.0, 0.1]) ** time
        print(f"G3 t={time} escaped={weights[2] / sum(weights):.8g} "
              f"retained_excited_over_vacuum={weights[1] / weights[0]:.8g}")


if __name__ == "__main__":
    wilson_test()
    noncommuting_test()
    low_pair_test()
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = rss if sys.platform == "darwin" else 1024 * rss
    print(f"peak_rss_MiB={peak_bytes / 2**20:.1f}")
    assert peak_bytes < 2_000_000_000
