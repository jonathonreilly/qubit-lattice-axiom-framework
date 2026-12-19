"""Finite controls for DM74 and CH74. No Wilson measure in these tests."""
from itertools import combinations, product
from math import acosh, cos, pi, sin, sinh, sqrt

import os
import resource
import sys


def check_limits():
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
        assert os.environ[key] == "1"
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss * (1 if sys.platform == "darwin" else 1024) < 2_000_000_000
    return rss


check_limits()
import numpy as np


def cells(lengths, degree):
    out = {}
    for face in combinations(range(4), degree):
        # Relative complex, tangential boundary entries set to zero.
        ranges = [range(int(i not in face), size) for i, size in enumerate(lengths)]
        for x in product(*ranges):
            out[face, x] = len(out)
    return out


def coboundary(lo, hi):
    mat = np.zeros((len(hi), len(lo)))
    for (axes, x), row in hi.items():
        for j, i in enumerate(axes):
            sub = axes[:j] + axes[j+1:]
            up = x[:i] + (x[i] + 1,) + x[i+1:]
            for y, sign in ((up, 1), (x, -1)):
                if (sub, y) in lo:
                    mat[row, lo[sub, y]] = sign * (-1)**j
    return mat


def basis(i, k, x, n):
    z = 1.0
    for a, j in enumerate(k):
        if a == i:
            z *= sqrt((1 + (j > 0)) / n) * cos(pi * j * (x[a] + 0.5) / n)
        else:
            z *= sqrt(2 / n) * sin(pi * j * x[a] / n)
    return z


def direct(n, length):
    stages = [cells((n, n, n, length), j) for j in range(4)]
    grad, curl, d2 = (coboundary(stages[j], stages[j+1]) for j in range(3))
    assert not np.any(curl @ grad) and not np.any(d2 @ curl)
    _, edges, faces, _ = stages
    gauge_fixed = curl.T @ curl + grad @ grad.T
    tests = np.zeros((len(faces), 2))
    for j, time in enumerate((n, length - n)):
        tests[faces[(0, 1), (0, 0, 1, time)], j] = 1
    sources = curl.T @ tests
    potentials = np.linalg.solve(gauge_fixed, sources)
    projected = curl @ potentials
    gram = projected.T @ projected
    assert np.max(abs(curl.T @ (tests - projected))) < 1e-12
    assert np.max(abs(grad.T @ potentials)) < 1e-12
    # An independent projection using only the cube constraints.
    coexact = d2.T @ np.linalg.lstsq(d2.T, tests, rcond=None)[0]
    discrepancy = np.max(abs(tests - coexact - projected))
    assert discrepancy < 1e-12

    diagonal = cross = dropped = 0.0
    for i in range(3):
        signal = [(x, sources[idx, 0]) for (axes, x), idx in edges.items()
                  if axes == (i,) and sources[idx, 0] != 0]
        for k in product(*(range(int(j != i), n) for j in range(3))):
            weight = sum(value * basis(i, k, x, n) for x, value in signal)**2
            w = acosh(1 + sum(2 * sin(pi * j / (2*n))**2 for j in k))
            scale = weight * sinh(w*n) / (sinh(w) * sinh(w*length))
            diagonal += scale * sinh(w*(length - n))
            cross += scale * sinh(w*n)
            if k[i] == 0:
                dropped += scale * sinh(w*n)
    error = np.max(abs(gram - [[diagonal, cross], [cross, diagonal]]))
    assert error < 1e-12 and 0 < dropped < cross
    print("length", length, "edges", len(edges), "faces", len(faces),
          "projection and kernel errors %.3g %.3g" % (discrepancy, error))
    print("cross %.9g fraction lost without zero cosines %.7f" %
          (cross, dropped / cross))


def gaussian():
    # Integrate conditional expectations over two Gaussian means using
    # one-color quadrature. Cube only after joint averaging.
    nodes, weights = np.polynomial.hermite_e.hermegauss(40)
    weights /= sqrt(2 * pi)
    for c, z in ((0.22, 0.08), (0.05, 0.12), (0.025, 0.05)):
        v, inside = 0.8, 0.4
        exterior = v - inside
        x = sqrt(exterior) * nodes[:, None]
        y = ((c-z) * x / exterior +
             sqrt(exterior - (c-z)**2/exterior) * nodes[None, :])
        moments = []
        for s in (z, 0.0):
            det = (1 + inside)**2 - s**2
            term = ((1+inside)*(x*x+y*y) - 2*s*x*y) / (2*det)
            value = (weights @ np.exp(-term) @ weights / sqrt(det))**3
            target = ((1+v)**2 - (c-z+s)**2)**(-1.5)
            assert abs(value - target) < 1e-13
            moments.append(value)
        delta = moments[0] - moments[1]
        assert abs(delta) < 1e-13 if z == 2*c else delta * (2*c-z) > 0
        print("free", c, "interior", z, "signed %.10f" % delta)


print("numpy", np.__version__)
for depth in (9, 12):
    direct(3, depth)
gaussian()
print("peak RSS", check_limits(), file=sys.stderr)
