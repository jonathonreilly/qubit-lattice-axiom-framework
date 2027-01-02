"""Finite Wilson slab at one loop, with direct, variance and range costs.

Usage: python modes.py N HEIGHT [FEJER_MULTIPLIER ...]
The actual polynomial parameter is m = HEIGHT * FEJER_MULTIPLIER.
Every printed number is a deterministic floating-point diagnostic.
"""
import argparse
import itertools
import json
import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS"):
    os.environ[name] = "1"

import numpy as np


def residual(z, m):
    angle = np.arcsin(np.sqrt(np.clip(z / 16, 0, 1)))
    return (np.sinc(m * angle / np.pi) / np.sinc(angle / np.pi)) ** 2


def inner(left, right):
    return np.vdot(left, right).real


def momentum_orbits(n):
    # Reflection of the source axis reverses the wall angle. We take two
    # derivatives. The two other axes can be exchanged or reflected.
    folded = range(n // 2 + 1)
    def weight(k):
        return 1 if (2 * k) % n == 0 else 2
    for s in folded:
        for y, z in itertools.combinations_with_replacement(folded, 2):
            yield (s, y, z), weight(s) * weight(y) * weight(z) * (1 + (y != z))


def fixed_mode(n, h, k, sine, lam, multipliers):
    p = np.array(k) * (2 * np.pi / n)
    a = np.expm1(1j * p)
    u = inner(a, a)
    f = np.arange(h + 1) / h
    size = 3 * (h - 1) + 1
    # A vanishing last column represents the absent constant holonomy.
    field = np.zeros((3, h + 1, size), dtype=complex)
    if h > 1:
        root = np.tile(np.eye(3, dtype=complex), (h - 1, 1, 1))
        root /= np.sqrt(lam + u)[:, None, None]
        if u:
            proj = np.outer(a, a.conj()) / u
            root += (1 / np.sqrt(lam) - 1 / np.sqrt(lam + u))[:, None, None] * proj
        inner_field = np.einsum("tj,jik->itjk", sine, root)
        field[:, 1:h, :-1] = inner_field.reshape(3, h - 1, size - 1)
    if u:
        field[:, :, -1] = -a[:, None] * (1 - f) * np.sqrt(h / u)

    electric_contact = -inner(np.diff(field[0], axis=0), np.diff(field[0], axis=0)) / h**2
    # Positive charge q=2; the opposite charge gives the same summed trace.
    orbital_half = np.zeros((size, size), dtype=complex)
    orbital_direct = 0.0
    for j in (1, 2):
        curl = a[0] * field[j, 1:h] - a[j] * field[0, 1:h]
        rotated = np.exp(1j * p[0]) * f[1:h, None] * field[j, 1:h]
        first = 2j * rotated
        second = -4 * f[1:h, None] * rotated
        orbital_half += curl.conj().T @ first
        orbital_direct += 2 * (inner(first, first) + inner(curl, second))
    orbital = orbital_half + orbital_half.conj().T
    ordered = (2j / h) * (field[0, :-1].conj().T @ field[0, 1:])
    spin = (ordered + ordered.conj().T) / 2
    if u:
        spin[-1, -1] += 2 * np.sin(p[0]) / u
    total = orbital + spin
    cross = 2 * inner(orbital, spin)
    stiffness = 3 * electric_contact + 2 * (orbital_direct - inner(total, total))
    data = [stiffness, electric_contact, 2 * cross, 2 * (orbital_direct - inner(orbital, orbital))]
    spectrum = np.r_[np.repeat(lam + u, 3), u]
    for multiplier in multipliers:
        r = residual(spectrum, h * multiplier)
        error = ((r[:, None] + r[None, :]) / 2) * total
        data.append(2 * inner(error, error))
    return np.array(data)


def evaluate(n, h, multipliers, full_grid=False):
    if min(n, h, *multipliers) < 1 or h > 128:
        raise ValueError("use positive sizes and multipliers; h <= 128 for this dense diagnostic")
    j = np.arange(1, h)
    sine = np.sqrt(2 / h) * np.sin(np.pi * np.outer(j, j) / h)
    lam = 4 * np.sin(np.pi * j / (2 * h)) ** 2
    summed = np.zeros(4 + len(multipliers))
    count = 0
    grid = (((k, 1) for k in itertools.product(range(n), repeat=3)) if full_grid
            else momentum_orbits(n))
    for k, multiplicity in grid:
        summed += multiplicity * fixed_mode(n, h, k, sine, lam, multipliers)
        count += multiplicity
    if count != n**3:
        raise RuntimeError("incomplete Brillouin zone")
    data = (h / (2 * n**3)) * summed
    return dict(n=n, h=h, F=float(data[0]), U1=float(data[1]),
                spin_orbit_trace=float(data[2]), charged_orbital=float(data[3]),
                excess={str(h * a): float(val) for a, val in zip(multipliers, data[4:])})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("h", type=int)
    parser.add_argument("multiplier", type=int, nargs="*", default=[2, 4, 8])
    parser.add_argument("--full-grid", action="store_true")
    args = parser.parse_args()
    print(json.dumps(evaluate(args.n, args.h, args.multiplier, args.full_grid), sort_keys=True))
