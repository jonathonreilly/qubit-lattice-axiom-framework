"""Finite diagnostics for round 87. No sampling, continuum fit or certification."""

import itertools
import os
import random
import resource
import sys
from collections import Counter
from functools import lru_cache

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    if os.environ.get(key) != "1":
        raise SystemExit(f"require {key}=1")
if os.getpriority(os.PRIO_PROCESS, 0) <= 0 or not __debug__:
    raise SystemExit("use positive nice and keep assertions enabled")

import numpy as np


def watch():
    high = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    size = high if sys.platform == "darwin" else high * 1024
    if size >= 1_500_000_000:
        raise MemoryError("diagnostic budget exceeded")
    return size


def move(v, axis, delta):
    return v[:axis] + (v[axis] + delta,) + v[axis + 1:]


def neighbors(v, folded=True):
    for axis in range(4):
        for sign in (-1, 1):
            u = move(v, axis, sign)
            if not folded or u[0] >= 0:
                yield u


def incidence():
    # Enumerate subfaces with orientation, and cofaces by reversing incidence.
    # Coordinate zero is depth. Use no ghost values at negative depths.
    rng = random.Random(87)

    @lru_cache(None)
    def face(v, axes):
        assert v[0] >= 0 and len(axes) == 2
        return rng.randrange(-97, 98)

    def exterior(f, v, axes):
        total = 0
        for i, a in enumerate(axes):
            cut = axes[:i] + axes[i + 1:]
            total += (-1)**i * (f(move(v, a, 1), cut) - f(v, cut))
        return total

    def adjoint(f, v, axes, spatial=False):
        total = 0
        for a in range(int(spatial), 4):
            if a in axes:
                continue
            grown = tuple(sorted((*axes, a)))
            back = move(v, a, -1)
            old = f(back, grown) if back[0] >= 0 else 0
            total += (-1)**grown.index(a) * (old - f(v, grown))
        return total

    def interior(v, axes):
        if v[0] == 0 and axes[0] != 0:
            return 0
        return adjoint(face, v, axes)

    def cube(v, axes):
        return exterior(face, v, axes)

    def mixed(v, i):
        axes = (0, i)
        return exterior(interior, v, axes) + adjoint(cube, v, axes)

    def wall(v, i):
        return adjoint(face, v, (i,), spatial=True) if v[0] == 0 else 0

    count = wrong = 0
    for v in itertools.product(range(4), range(-2, 3), range(-2, 3), range(-2, 3)):
        for i in range(1, 4):
            lap = sum(face(v, (0, i)) - face(u, (0, i)) for u in neighbors(v))
            assert mixed(v, i) == lap + wall(v, i)
            count += 1
            wrong += int(mixed(v, i) != lap - wall(v, i))
    assert wrong > 300
    print("RW87 exact mixed identities", count, "reversed boundary failures", wrong)

    start = (0, 0, 0, 0)
    flat = half = Counter({start: 1})
    total = 0
    for j in range(8):
        folded = Counter()
        for v, a in flat.items():
            folded[(max(v[0], -1 - v[0]), *v[1:])] += a
        assert half == folded and sum(half.values()) == 16**j
        terminal = sum(a * face(v, (0, 1)) for v, a in half.items())
        assert terminal + total == 16**j * face(start, (0, 1))
        total = 16 * total + sum(a * (mixed(v, 1) - wall(v, 1))
                                 for v, a in half.items())
        flat_next, half_next = Counter(), Counter()
        for v, a in flat.items():
            flat_next[v] += 8 * a
            for u in neighbors(v, False):
                flat_next[u] += a
        for v, a in half.items():
            half_next[v] += (9 if v[0] == 0 else 8) * a
            for u in neighbors(v):
                half_next[u] += a
        flat, half = flat_next, half_next
        watch()
    print("RW87 fold and integrated telescope through step 7 exact")


def gaussian():
    # A transverse Fourier mode of the Gaussian field on an entire time circle.
    # Compare a walk in depth to marginalizing all other rows by dense inversion.
    size = 128
    diff = np.eye(size) - np.roll(np.eye(size), 1, axis=0)
    half = diff.copy()
    half[0] = 0
    errors = []
    bad = []
    for freq in (0.25, 0.72, 1.0, 2.5, 6.0, 9.0, 12.0):
        precision = diff.T @ diff + freq * np.eye(size)
        variance = np.linalg.inv(precision)[0, 0]
        step = np.eye(size) - (half.T @ half + freq * np.eye(size)) / 16
        prob = np.eye(size)[0]
        coeff = freq
        for _ in range(2304):
            coeff += freq * prob[0] / 8
            prob = prob @ step
        for h in (0, 0.001, 0.02, 0.3, 1.0, 15.0):
            direct = 1 / (variance + 2 * h)
            errors.append(abs(direct - coeff / (1 + 2 * h * coeff)))
            bad.append(abs(direct - freq / (1 + 2 * h * freq)))
        watch()
    assert max(errors) < 2e-12 and max(bad) > 1
    print("PI87 Gaussian score cases", len(errors),
          "max error < 2e-12, omitting boundary error > 1")


def sphere():
    # Latent signs independent given x, the real part of a unit quaternion.
    # The measure is not the Wilson lattice. Use exact spherical heat multipliers
    # on the finite expansion and direct integration of all four sign densities.
    order = 96
    theta = np.pi * np.arange(1, order + 1) / (order + 1)
    x = np.cos(theta)
    y = 1 - x*x
    weights = 2 * np.sin(theta)**2 / (order + 1)
    modes = np.arange(1, 41)
    basis = np.sin(modes[:, None] * theta) / np.sin(theta)
    alpha = np.array([-0.8, 1.2])
    a = alpha[:, None, None]
    c = alpha[None, :, None]
    raw = np.exp((a + c) * x)
    density = raw / (raw * weights).sum()
    given = density / density.sum(axis=(0, 1))
    mean = (a * given).sum(axis=(0, 1))
    var = ((a - mean)**2 * given).sum(axis=(0, 1))
    v = 0.25
    score = y * (a + c)**2 - 3 * x * (a + c)
    cross = 2 * y * (a - mean) * (c - mean)
    div = (a - v) * (y * (a + c) - 3*x)

    def expect(f, law=density):
        return (weights * law * f).sum()

    s = expect((y * var)**2)
    d = expect(div**2)
    assert abs(expect(cross * score) - 4*s) < 1e-12
    assert abs(expect(cross**2) - 4*s) < 1e-12
    assert abs(expect(cross * div) - 2*s) < 1e-12
    assert abs(expect(score)) + abs(expect(div)) < 1e-12

    def coefficients(law, t):
        return ((law * weights) @ basis.T) * np.exp(-t * (modes**2 - 1))

    def ratios(t):
        heated = coefficients(density, t) @ basis
        initial = density * np.exp(-t * cross)
        initial *= density.sum(axis=(0, 1)) / initial.sum(axis=(0, 1))
        tilt = coefficients(initial, t)
        marginal = heated.sum(axis=(0, 1))
        join = (heated.sum(axis=0, keepdims=True)
                * heated.sum(axis=1, keepdims=True) / marginal)
        assert np.min(heated) > 0 and np.min(join) > 0
        assert abs(expect(1, heated) - 1) + abs(expect(1, join) - 1) < 1e-12
        log_ratio = np.log(heated / join)
        flow = np.tanh(np.arctanh(x) - 2*t*(a - v))
        angles = np.arccos(flow)
        harmonics = np.sin(angles[..., None] * modes) / np.sin(angles[..., None])
        shifted = np.einsum("ijk,ixnk->ijn", tilt, harmonics)
        log_jac = 1.5 * np.log((1 - flow**2) / y)
        log_test = np.log(shifted / heated) + log_jac
        reverse = -expect(log_ratio, join)
        assert reverse >= expect(log_test, join)
        return np.array([expect(log_ratio, heated) / t**2,
                         reverse / t**2, expect(cross, heated - join) / t,
                         expect(div, heated - join) / t,
                         expect(log_test, join) / t**2,
                         expect(log_test - log_jac, join) / t**2])

    values = [ratios(t) for t in (0.001, 0.0005, 0.00025)]
    extrapolated = (8*values[2] - 6*values[1] + values[0]) / 3
    targets = np.array([2*s, 2*s, 4*s, 2*s, 2*s - 2*d])
    error = np.abs(extrapolated[:5] - targets)
    assert error.max() < 2e-5 and abs(extrapolated[5] - targets[4]) > 1
    for name, target, value in zip(("forward", "reverse", "cross", "div", "flow"),
                                   targets, extrapolated):
        print(f"RV87 VL87 {name:7s} target {target: .7f} extrapolated {value: .7f}")
    print("Omitting the Haar Jacobian gives error > 1 in this test")
    watch()


if __name__ == "__main__":
    incidence()
    gaussian()
    sphere()
    print("Peak bytes", watch(), file=sys.stderr)
