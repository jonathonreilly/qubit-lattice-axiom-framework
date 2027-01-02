"""Scalar controls for row 2320. Execute in this folder with one BLAS thread."""

from itertools import product
from math import cos, fsum, log, pi
import os
import resource

import numpy as np


DIM = 4
SIDE = 2
SIGNS = list(product((0, 1), repeat=DIM))
PERIODIC = (0,) * DIM
TOL = 2e-9


def box_matrix(side, mass_sq, twist):
    points = list(product(range(side), repeat=DIM))
    index = {x: i for i, x in enumerate(points)}
    matrix = mass_sq * np.eye(len(points))
    for i, x in enumerate(points):
        for axis in range(DIM):
            y = list(x)
            y[axis] = (y[axis] + 1) % side
            j = index[tuple(y)]
            sign = -1 if y[axis] == 0 and twist[axis] else 1
            matrix[i, i] += 1
            matrix[j, j] += 1
            matrix[i, j] -= sign
            matrix[j, i] -= sign
    return matrix


def spectrum_log(values, expected_nullity):
    if min(values) < -TOL:
        raise ValueError("negative eigenvalue")
    positive = [v for v in values if v > TOL]
    assert len(values) - len(positive) == expected_nullity
    return fsum(log(v) for v in positive)


def symbol_spectrum(side, mass_sq, twist):
    return [mass_sq + sum(2 - 2*cos((2*k + e)*pi/side)
                          for k, e in zip(momentum, twist))
            for momentum in product(range(side), repeat=DIM)]


def close(a, b):
    assert abs(a-b) < TOL, (a, b)


def control(mass_sq):
    zero = int(mass_sq == 0)
    large = box_matrix(2*SIDE, mass_sq, PERIODIC)
    small = box_matrix(SIDE, mass_sq, PERIODIC)
    cover = spectrum_log(np.linalg.eigvalsh(large), zero)
    base = spectrum_log(np.linalg.eigvalsh(small), zero)
    blocks = []
    for twist in SIGNS:
        nullity = zero * (twist == PERIODIC)
        direct = spectrum_log(np.linalg.eigvalsh(box_matrix(SIDE, mass_sq, twist)), nullity)
        close(direct, spectrum_log(symbol_spectrum(SIDE, mass_sq, twist), nullity))
        blocks.append(direct)
    raw = 16*(-base/2) - (-cover/2)
    decomposition = fsum(v-base for v in blocks)/2
    close(raw, decomposition)
    close(cover, fsum(blocks))
    print(f"mass_squared={mass_sq} nullity(small,large,twisted)=({zero},{zero},0) "
          f"direct={raw:.12f} characters={decomposition:.12f} "
          f"cover_minus_blocks={cover-fsum(blocks):.3e}")
    if zero:
        a = 2*fsum(map(log, np.diag(np.linalg.cholesky(small[1:, 1:]))))
        b = 2*fsum(map(log, np.diag(np.linalg.cholesky(large[1:, 1:]))))
        close(a, base-log(len(small)))
        close(b, cover-log(len(large)))
        pinned = (b-16*a)/2
        close(pinned-raw, (16*log(len(small))-log(len(large)))/2)
        print(f"pinned={pinned:.12f} pinned_minus_mean_zero={pinned-raw:.12f}")
    c = log(1.7)
    site = 16*(-base/2+len(small)*c) - (-cover/2+len(large)*c)
    torus = 16*(-base/2+c) - (-cover/2+c)
    close(site-raw, 0)
    close(torus-raw, 15*c)
    print(f"site_shift={site-raw:.3e} torus_shift={torus-raw:.12f} "
          f"expected_15_log_c={15*c:.12f}")


if __name__ == "__main__":
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        assert os.environ.get(var) == "1", var
    for mass in (1, 0):
        control(mass)
    # On Darwin ru_maxrss is in bytes.
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss < 2_000_000_000
    print(f"peak_rss_bytes={rss}")
