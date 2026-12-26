"""Evaluate the first local score correction on an even torus, over integers."""

from fractions import Fraction
from itertools import product
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_winding import check_memory


def multiply(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g,
            a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e)


def dot(p, q):
    return sum(a*b for a, b in zip(p, q))


def scale(a, p):
    return tuple(a*t for t in p)


def exact_quotient(side):
    real = (1, 0, 0, 0)
    axes = ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    vertices = list(product(range(side), repeat=3))
    spin_score = dict.fromkeys(product(vertices, range(3)), 0)
    divergence = dict.fromkeys(vertices, 0)
    entries = []
    pin_norm = 0
    for z in vertices:
        parity = (-1)**sum(z)
        for j, (amplitude, sign) in enumerate(zip((1, -1, 0), (1, -1, 1))):
            end = tuple((x + (m == j)) % side for m, x in enumerate(z))
            v = scale(parity * amplitude, axes[0])
            w = scale(sign, real)
            pin_norm += dot(v, v)
            divergence[z] += parity * amplitude
            divergence[end] -= parity * amplitude
            for a, gen in enumerate(axes):
                # Differentiate g_z v g_end^{-1} at the two endpoints.
                spin_score[z, a] += dot(multiply(gen, v), w)
                spin_score[end, a] -= dot(multiply(v, gen), w)
            entries.append((z, end, w))
    assert not any(divergence.values())

    # X_g U vanishes at central w. Only d_w(X_g U) times X_g s survives.
    energy_times_36 = 0
    spin_hessian = dict.fromkeys(spin_score, 0)
    for z, end, w in entries:
        for frame in axes:
            dw = multiply(w, frame)
            raw = sum(dot(gen, dw) * (spin_score[z, a] - spin_score[end, a])
                      for a, gen in enumerate(axes))
            energy_times_36 += raw*raw
        for a in range(3):
            # The Hessian of Re(g_z g_end^{-1} w^{-1}) at a central w.
            flux = w[0] * (spin_score[z, a] - spin_score[end, a])
            spin_hessian[z, a] -= flux
            spin_hessian[end, a] += flux
    joint_times_36 = energy_times_36 + sum(s*s for s in spin_hessian.values())
    raw_norm = pin_norm + sum(s*s for s in spin_score.values())
    return (Fraction(raw_norm, pin_norm), Fraction(energy_times_36, 36 * pin_norm),
            Fraction(joint_times_36, 36 * pin_norm))


if __name__ == "__main__":
    for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                     "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
        os.environ[variable] = "1"
    check_memory(start=True)
    for side in (4, 6):
        raw, middle, joint = exact_quotient(side)
        assert (raw, middle, joint) == (9, Fraction(8, 3), Fraction(56, 9))
        print(f"side {side}, squared ratios: raw/beta^2 = {raw}, "
              f"middle/beta^4 = {middle}, joint/beta^4 = {joint}")
    check_memory()
