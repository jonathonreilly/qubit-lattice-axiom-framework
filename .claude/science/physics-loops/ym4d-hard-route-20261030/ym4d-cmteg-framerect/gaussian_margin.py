"""Evaluate the finite Gaussian terms of row 2225. Floating-point guides only."""

import argparse
import itertools
import json
import math
import os
import resource
import sys

import numpy as np


def fejer_residual(spectrum, degree):
    x = np.sqrt(np.maximum(spectrum, 0.0) / 16.0)
    # The sinc ratio extends smoothly to x=0.
    angle = np.arcsin(np.minimum(x, 1.0))
    return (np.sinc(degree * angle / np.pi) / np.sinc(angle / np.pi)) ** 2


def antisymmetric_pair(left, right):
    outer = left.conj()[:, :, None] * right[:, None, :]
    return outer - outer.conj().swapaxes(-1, -2)


def block_terms(indices, n, h, multiplier):
    """Each row of Y evaluates a frame link on white, one-colour coordinates."""
    phase = np.exp((2j * np.pi / n) * np.array(indices))
    grad = 1.0 - phase
    u = np.sum(np.abs(grad) ** 2, axis=1)
    regular = np.where(u > 0, u, 1.0)
    longitudinal = grad[:, :, None] * grad.conj()[:, None, :] / regular[:, None, None]
    transverse = np.eye(3)[None, :, :] - longitudinal
    modes = np.arange(1, h)
    eigenvalues = 4.0 * np.sin(np.pi * modes / (2 * h)) ** 2
    times = np.arange(h + 1)
    width = 3 * (h - 1) + 1
    y = np.zeros((len(u), h + 1, 3, width), dtype=complex)
    filt = np.empty((len(u), width))
    for j, eigenvalue in enumerate(eigenvalues):
        inverse_root = (longitudinal / np.sqrt(eigenvalue)
                        + transverse / np.sqrt(eigenvalue + u)[:, None, None])
        sine = np.sqrt(2.0 / h) * np.sin(np.pi * (j + 1) * times / h)
        sine[0] = sine[-1] = 0.0
        cols = slice(3 * j, 3 * j + 3)
        y[:, :, :, cols] = sine[None, :, None, None] * inverse_root[:, None, :, :]
        filt[:, cols] = fejer_residual(eigenvalue + u, multiplier * h)[:, None]
    wall = np.zeros((len(u), width), dtype=complex)
    wall[:, -1] = np.where(u > 0, np.sqrt(h / regular), 0.0)
    y[:, :, :, -1] = ((times / h)[None, :, None] * grad[:, None, :]
                       * wall[:, None, -1, None])
    filt[:, -1] = fejer_residual(u, multiplier * h)
    diff = np.diff(y[:, :, 0, :], axis=1)
    contact = -3.0 / (2 * h) * np.sum(np.abs(diff) ** 2, axis=(1, 2))
    spin = -antisymmetric_pair(wall, phase[:, 0, None] * wall) / h
    orbital = np.zeros_like(spin)
    spatial_direct = np.zeros(len(u))
    for t in range(h):
        spin += antisymmetric_pair(y[:, t, 0], y[:, t + 1, 0]) / h
        if t == 0:
            continue
        c = 1.0 - t / h
        for j in (1, 2):
            edge = y[:, t, j]
            staple = grad[:, j, None] * y[:, t, 0] + phase[:, 0, None] * edge
            orbital += 2 * c * antisymmetric_pair(staple, edge)
            spatial_direct += 8 * h * c * c * np.sum((staple.conj() * edge).real, axis=1)
    both = orbital + spin
    residual = (filt[:, :, None] + filt[:, None, :]) * both / 2
    def hs2(matrix):
        return np.sum(np.abs(matrix) ** 2, axis=(1, 2))
    cross = 2 * h * np.sum((orbital.conj() * spin).real, axis=(1, 2))
    full = contact + spatial_direct - h * hs2(both)
    return np.column_stack((full, h * hs2(residual), contact, spatial_direct,
                            h * hs2(orbital), h * hs2(spin), cross))


def evaluate(n, h, multiplier):
    momenta = itertools.product(range(n), repeat=3)
    total = np.zeros(7)
    for indices in itertools.batched(momenta, 24):
        total += block_terms(indices, n, h, multiplier).sum(axis=0)
    keys = ("F", "excess", "contact", "spatial_direct", "orbital", "spin", "twice_cov")
    return dict(zip(keys, total / n**3))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("heights", type=int, nargs="+")
    args = parser.parse_args()
    if not (2 <= args.n <= 128 and all(1 <= h <= 16 for h in args.heights)):
        parser.error("use 2 <= n <= 128 and 1 <= h <= 16 for this numerical guide")
    if os.getpriority(os.PRIO_PROCESS, 0) < 1:
        parser.error("run with positive niceness")
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        if os.environ.get(key) != "1":
            parser.error(f"set {key}=1")
    last = None
    for h in args.heights:
        terms = evaluate(args.n, h, 4)
        print(json.dumps(dict(n=args.n, h=h, **terms)), flush=True)
        if last is not None:
            previous, old_terms = last
            threshold = (2 / 3) * 11 / (3 * math.pi**2) * math.log(h / previous)
            exact_gain = old_terms["F"] - terms["F"]
            paid = exact_gain - terms["excess"]
            print(json.dumps(dict(n=args.n, child=previous, parent=h,
                                  exact_gain=exact_gain, paid=paid,
                                  margin=paid-threshold)), flush=True)
        last = (h, terms)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_mib = peak / (2**20 if sys.platform == "darwin" else 1024)
    print(json.dumps(dict(peak_MiB=peak_mib, nice=os.getpriority(os.PRIO_PROCESS, 0))))


if __name__ == "__main__":
    main()
