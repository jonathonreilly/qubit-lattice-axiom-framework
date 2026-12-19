"""Finite controls for VB74 and IB74. No continuum or Wilson inference."""

from collections import Counter
from itertools import product
from math import cos, exp, fsum, log, pi, sin, sqrt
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


def step(x, i, sign=1):
    return tuple(t + sign * (j == i) for j, t in enumerate(x))


def flip():
    cases = 0
    for normal, tangent in product(range(4), repeat=2):
        if normal == tangent:
            continue
        v = tuple(0 if i == normal else 3 for i in range(4))
        x = step(v, normal, -1)
        touched = {(u, i) for i in range(4) for u in (v, step(v, i, -1))}
        face = {(x, normal), (v, tangent), (step(x, tangent), normal),
                (x, tangent)}

        def sides(edges):
            return Counter(u[normal] for u, _ in edges)

        assert sides(touched) == {-1: 1, 0: 7}
        assert sides(face) == {-1: 3, 0: 1}
        assert sides(face & touched) == {-1: 1, 0: 1}
        cases += 1
    print("normal and tangent choices", cases)


def normal_integral():
    # Direct normal sum on a long circle vs integrated infinite-line result.
    n = 4096
    grid = [cos(2 * pi * i / n) for i in range(n)]
    errors = []
    for a in (0.001, 0.01, 0.1, 1, 4, 9, 12):
        scale = sqrt(a * (a + 4))
        rho = 2 / (a + 2 + scale)
        for d in (0, 1):
            value = fsum(t**d / (a + 2 - 2 * t) for t in grid) / n
            errors.append(abs(scale * value - rho**d))
        assert 0 <= (1 - rho) / scale <= 0.5
    assert max(errors) < 2e-12
    print("normal integrals", len(errors), "max scaled error",
          format(max(errors), ".3g"))


def magnetic(a):
    # Odd periodic spatial box, infinite normal direction. Fold by signs.
    n = 8 * a + 1
    modes = []
    for j in range(n // 2 + 1):
        p = 2 * pi * j / n
        b = fsum(exp(-1 / (1 - (x / a)**2)) * cos(p * x)
                 for x in range(1 - a, a))
        modes.append((4 * sin(p / 2)**2, b**2 * (1 if j == 0 else 2) / n))
    v = c = bound = 0.0
    for (r, u), (s, w), (t, z) in product(modes, repeat=3):
        if r == 0:
            continue
        h = r + s + t
        root = sqrt(h * (h + 4))
        weight = a**2 * r * u * w * z * (r + s)
        v += weight / root
        c += weight / root * (2 / (h + 2 + root))
        bound += weight / 2
    assert 0 < v - c <= bound
    print("patch", a, "v/a^2 %.8f c/v %.8f loss/a %.8f" %
          (v / a**2, c / v, (v - c) / a))
    return c / v


def entropy(counter):
    n = sum(counter.values())
    return -fsum((j / n) * log(j / n) for j in counter.values())


def bits():
    # The exterior bit selects a coordinate recoding. Enumerate the whole
    # conditional table for four independent bits vs a single repeated bit.
    for repeat in (False, True):
        n = 1 if repeat else 4
        for z in (0, 1):
            joint = Counter()
            for word in product((0, 1), repeat=n):
                s = word * (4 // n)
                x = tuple(b ^ z for b in s)
                joint[x, s] += 1
            cx, cy = Counter(), Counter()
            for (x, y), count in joint.items():
                cx[x] += count
                cy[y] += count
            total = sum(joint.values())
            info = entropy(cx) + entropy(cy) - entropy(joint)
            assert abs(info - n * log(2)) < 1e-12
            variation = 0.5 * fsum(
                cy[y] * cy[u] / total**2 *
                abs(joint[x, y] / cy[y] - joint[x, u] / cy[u])
                for y, u, x in product(cy, cy, cx))
            test = sum(cx[tuple(b ^ z for b in y)] * cy[y]
                       for y in cy) / total**2
            assert variation == 1 - test == 1 - 2.0**(-n)
        print("four noiseless readings, conditional bits", n,
              "mean variation", variation)


flip()
normal_integral()
ratios = [magnetic(a) for a in (3, 6, 12, 24)]
assert all(r < s < 1 for r, s in zip(ratios, ratios[1:]))
bits()
print("peak RSS", check_limits(), file=sys.stderr)
