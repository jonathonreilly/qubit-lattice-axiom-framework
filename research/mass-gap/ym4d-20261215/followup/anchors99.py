"""AF99. Noncommuting transports, shared faces and coarse grid counts."""
from itertools import product
from math import prod
import os
import resource
import sys

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
            "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    assert os.environ.get(key) == "1"
assert os.getpriority(os.PRIO_PROCESS, 0) >= 10

import numpy as np

size = (4, 5, 7)
random = np.random.default_rng(415)
norm = np.linalg.norm


def unit(x):
    return x / norm(x)


def inverse(x):
    return x * np.array([1., -1, -1, -1])


def mul(x, y):
    a, b, c, d = x
    return np.array([[a, -b, -c, -d], [b, a, -d, c], [c, d, a, -b],
                     [d, -c, b, a]]) @ y


def shifted(x, j, step):
    return tuple(v + (i == j) * step for i, v in enumerate(x))


def weights(x, base):
    t = [(x[i]-base[i]) / size[i] for i in range(3)]
    order = sorted(range(3), key=lambda i: -t[i])
    weights = {}
    value = 1.
    corner = base
    for i in order:
        weights[corner] = value - t[i]
        corner = shifted(corner, i, size[i])
        value = t[i]
    weights[corner] = value
    assert min(weights.values()) >= 0 and abs(sum(weights.values()) - 1) < 1e-14
    return {key: v for key, v in weights.items() if v}


def path(x, y, coarse=False):
    out = np.array([1., 0., 0., 0.])
    for i in range(3):
        step = size[i] if coarse else 1
        while y[i] != x[i]:
            positive = y[i] > x[i]
            z = shifted(x, i, step if positive else -step)
            key = (x if positive else z, i)
            link = reference[key] if coarse else raw[key]
            out = mul(out, link if positive else inverse(link))
            x = z
    return out


origin = (0, 0, 0)
points = list(product(*(range(z+1) for z in size)))
corners = list(product(*((0, z) for z in size)))
raw = {(x, i): unit(random.normal(size=4)) for x in points for i in range(3) if x[i] < size[i]}
d = {v: unit(random.normal(size=4)) for v in corners}
h = {v: unit(random.normal(size=4)) for v in corners}
reference = {}
delta = 0.03
for v in corners:
    for i in range(3):
        if v[i] == 0:
            z = shifted(v, i, size[i])
            real = mul(inverse(d[v]), mul(path(v, z), d[z]))
            reference[v, i] = unit(real + delta * 0.4 * unit(random.normal(size=4)))
            assert norm(reference[v, i] - real) < delta

w = {x: weights(x, origin) for x in points}
for i in range(3):
    for x in points:
        if x[i] == size[i]:
            assert w[x] == weights(x, shifted(origin, i, size[i]))
z = {x: sum(coef * mul(path(origin, v, True), h[v]) for v, coef in w[x].items())
     for x in points}
field = {x: sum(coef * mul(path(x, v), mul(d[v], h[v])) for v, coef in w[x].items())
         for x in points}
failures = 0
for (x, i), link in raw.items():
    y = shifted(x, i, 1)
    initial = mul(inverse(d[origin]), path(origin, x))
    xp = mul(initial, field[x])
    yp = mul(initial, mul(link, field[y]))
    left = mul(inverse(unit(field[x])), mul(link, unit(field[y])))
    assert norm(left - mul(inverse(unit(xp)), unit(yp))) < 1e-12
    errors = [norm(mul(path(origin, x), path(x, v)) - path(origin, v)) for v in corners]
    strips = [norm(path(x, v) - mul(link, path(y, v))) for v in corners]
    upper = sum(abs(w[x].get(v, 0.) - w[y].get(v, 0.)) * (err + 3 * delta)
                for v, err in zip(corners, errors))
    deviation = norm((xp-yp) - (z[x]-z[y]))
    assert deviation <= upper + sum(w[y].get(v, 0.) * r for v, r in zip(corners, strips)) + 2e-12
    failures += int(deviation > upper + 1e-9)
assert failures > 0
print("points", len(points), "edges", len(raw), "failure count dropping strips", failures)
print("smallest reference length %.7g" % min(map(norm, z.values())))
# A continuous mixture of more than four unit vectors can hit zero.
axes = np.eye(4)
assert norm(sum(list(axes) + list(-axes))) == 0
print("eight-corner antipodal average vanishes")
for m in (8, 11, 29, 64):
    counts = {}
    for i in range(m-1):
        level = 1 << (i ^ (i+1)).bit_length()
        counts[level] = counts.get(level, 0) + 3 * m**2
    wraps = 3 * m**2
    assert sum(counts.values()) + wraps == 3 * m**3
    assert all(n * side <= 6 * m**3 for side, n in counts.items())
    print("coarse side", m, "levels", len(counts), "wraps", wraps)
assert prod(size) == 140
peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
if sys.platform != "darwin":
    peak *= 1024
print("peak bytes", peak)
assert peak < 2_000_000_000
