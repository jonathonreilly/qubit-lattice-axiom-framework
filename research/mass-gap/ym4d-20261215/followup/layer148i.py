"""Exact finite controls for LY148i. Run with Python 3 and no third-party modules."""

from fractions import Fraction as Q
from itertools import product
from math import log, prod
import resource
import sys


def check():
    # Two observable spins and one hidden, slowly changing charged spin.
    rows = list(product((-1, 1), repeat=3))
    signs = rows
    size = len(rows)
    rho = (Q(3, 4), Q(1, 2), Q(31, 32))
    tau = Q(2, 5)
    m = len(rho)
    indices = range(m)
    masks = list(product((0, 1), repeat=m))

    def mark(x):
        a, b, _ = x
        return (Q(a), Q(a + b, 2), Q(2 * b - a, 3))

    def observation(x, z):
        return prod((1 + tau * a * t) / 2 for a, t in zip(mark(x), z))

    obs = {(x, z): observation(x, z) for x in rows for z in signs}
    p = {z: sum(obs[x, z] for x in rows) / size for z in signs}
    assert sum(p.values()) == 1
    collision = size * sum(t * t for t in p.values())
    assert collision == sum(prod(1 + tau**2 * a * b for a, b in zip(mark(x), mark(y)))
                            for x in rows for y in rows) / size**2

    def prediction(i, z):
        same = [y for y in signs if y[:i] == z[:i]]
        return sum(p[y] * y[i] for y in same) / sum(p[y] for y in same)

    a = {(i, z): z[i] - prediction(i, z) for i in indices for z in signs}
    for i in indices:
        for j in indices:
            gram = sum(p[z] * a[i, z] * a[j, z] for z in signs)
            assert gram <= 1 if i == j else gram == 0
    v = {(i, x): sum(a[i, z] * obs[x, z] for z in signs) for i in indices for x in rows}

    def mode(x, mask):
        return prod(t**e for t, e in zip(x, mask))

    weight = {q: sum((sum(mode(x, q) * v[i, x] for x in rows) / size)**2
                     for i in indices) for q in masks}
    assert all(0 <= t <= 1 for t in weight.values())
    assert all(weight[q] == 0 for q in masks if q[2] or sum(q) == 0)
    eig = {q: mode(rho, q) for q in masks}
    band = [q for q in masks if Q(1, 2) <= eig[q] <= Q(3, 4) and not q[2]]
    assert len(band) == 2 and 0 < sum(weight[q] for q in band) <= 2
    assert any(prediction(2, z) != 0 for z in signs)

    # Build powers by matrix multiplication, independently of Walsh projection.
    step = {(x, y): prod((1 + t * b * c) / 2 for t, b, c in zip(rho, x, y))
            for x in rows for y in rows}
    power = step
    for d in range(1, 14):
        if d in (1, 3, 13):
            flipped = {(x, y): (power[x, y] + power[x, (y[0], y[1], -y[2])]) / 2
                       for x in rows for y in rows}
            trace = sum(t**2 for t in flipped.values())
            assert trace == sum(eig[q]**(2 * d) for q in masks if not q[2])
            assert trace < sum(t**2 for t in power.values())

            def lists(kernel):
                return {(z, w): sum(obs[x, z] * kernel[x, y] * obs[y, w]
                                    for x in rows for y in rows) / size
                        for z in signs for w in signs}

            joint = lists(flipped)
            assert joint == lists(power)
            c = sum(t * a[i, z] * a[i, w] for (z, w), t in joint.items()
                    for i in indices) / m
            assert m * c == sum(weight[q] * eig[q]**d for q in masks)
            info = sum(float(t) * log(t / (p[z] * p[w])) for (z, w), t in joint.items())
            assert 0 < m * c**2 < 8 * info < 8 * log(trace)
            print(f"gap {d}, return {float(c):.9g}, information {info:.9g}, "
                  f"neutral log trace {log(trace):.9g}")
        power = {(x, y): sum(power[x, z] * step[z, y] for z in rows)
                 for x in rows for y in rows}
    print("collision, residual Gram, band weights, returns and flip identities exact")
    print("information inequalities checked in double precision")
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss * (1 if sys.platform == "darwin" else 1024) < 2_000_000_000


if __name__ == "__main__":
    check()
