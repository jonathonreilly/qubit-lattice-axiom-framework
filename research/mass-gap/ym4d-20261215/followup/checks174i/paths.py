"""AV174i (5). Direct SU(2) paths in a fluctuating vertex frame."""
from functools import lru_cache
from itertools import product
from math import cos, sin

import numpy as np

rng = np.random.default_rng(174)
eye = np.eye(2, dtype=complex)
origin = (0, 0, 0, 0)


def adj(m):
    return m.conj().T


def imag(m):
    return (m - adj(m)) / 2


def su2(angle, axis):
    x, y, z = axis * (sin(angle) / np.linalg.norm(axis))
    a, b = cos(angle) + 1j * z, y + 1j * x
    return np.array([[a, b], [-b.conjugate(), a.conjugate()]])


def move(p, axis, n):
    return tuple(t + n * (j == axis) for j, t in enumerate(p))


@lru_cache(None)
def frame(p):
    return su2(rng.uniform(-3, 3), rng.normal(size=3))


@lru_cache(None)
def color(p, axis):
    return rng.normal(size=3)


def experiment(delta, size, u, v):
    def path(p, runs):
        val = eye
        for axis, steps in runs:
            for _ in range(abs(steps)):
                q = move(p, axis, 1 if steps > 0 else -1)
                edge = su2(delta, color(min(p, q), axis))
                link = frame(p) @ (edge if steps > 0 else adj(edge)) @ adj(frame(q))
                val = val @ link
                p = q
        return val

    def straight(p, axis):
        return path(p, [(axis, size)])

    def compare(p):
        b = straight(p, 2)
        detours, swapped = [], []
        for i, k in product(range(3), repeat=2):
            side = [(1, i), (3, k)]
            detours.append(path(p, side + [(2, size), (3, -k), (1, -i)]))
            # Take axis 3 as time and transport the remote transverse run.
            base = move(move(p, 1, i), 3, k)
            remote = b @ path(move(p, 2, size), side) @ adj(straight(base, 2))
            swapped.append(imag(remote @ adj(path(p, side))))
        return b, np.mean(detours, axis=0), np.mean(swapped, axis=0)

    x = move(move(origin, 0, u), 2, v)
    y = move(x, 0, size)
    near = straight(x, 0)
    far = straight(move(x, 2, size), 0)
    bx, ax, sx = compare(x)
    by, ay, sy = compare(y)
    by = near @ by @ adj(far)
    ay = near @ ay @ adj(far)
    exact = path(x, [(0, size), (2, size), (0, -size), (2, -size)])
    ex, ey = (bx - ax) @ adj(bx), (by - ay) @ adj(by)
    residuals = [
        exact - by @ adj(bx),
        (eye - ey) @ exact @ adj(eye - ex) - ay @ adj(ax),
        imag(ex) - sx,
        imag(ey) - near @ sy @ adj(near),
    ]
    main = imag(exact - ay @ adj(ax))
    return (max(map(np.linalg.norm, residuals)),
            np.linalg.norm(main - imag(ey) + imag(ex)),
            np.linalg.norm(main - sy + sx),
            np.linalg.norm(main + imag(ey) - imag(ex)))


samples = list(product((3, 5, 8), (2, 4), (1, 3)))
errors = np.array([[experiment(2.0**-j, *s) for s in samples]
                   for j in range(8, 13)])
assert errors[:, :, 0].max() < 1e-12
norms = np.linalg.norm(errors[:, :, 1:], axis=1)
orders = np.log2(norms[:-1] / norms[1:])
assert np.all(abs(orders[:, 0] - 2) < 0.08)
assert np.all(abs(orders[:, 1:] - 1) < 0.08)
print("exact comparisons", 4 * errors.shape[0] * len(samples),
      "max error", errors[:, :, 0].max())
print("orders for both corrections, missing rail, reversed signs")
print(orders)
