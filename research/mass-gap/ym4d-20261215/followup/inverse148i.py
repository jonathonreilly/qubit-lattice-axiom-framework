"""Finite geometry and harmonic checks for IV148i. Requires NumPy and mpmath."""

from itertools import product
from math import comb
import sys
import resource

import mpmath as mp
import numpy as np


def geometry(s, radius, angle):
    # Positive-link store on a full periodic spatial cube.
    one = np.eye(2, dtype=complex)

    def diag(a):
        return np.diag([a, 1 / a]).astype(complex)

    def shift(x, i, h=1):
        y = list(x)
        y[i] = (y[i] + h) % s
        return tuple(y)

    def dagger(a):
        # Polynomial inverse, not conjugate transpose off the real group.
        return np.array([[a[1, 1], -a[0, 1]], [-a[1, 0], a[0, 0]]])

    links = {}

    def put(a, b, mat):
        i, = [j for j in range(3) if a[j] != b[j]]
        if b != shift(a, i):
            assert a == shift(b, i)
            a, mat = b, dagger(mat)
        assert (a, i) not in links
        assert abs(np.linalg.det(mat) - 1) < 1e-10
        links[a, i] = mat

    def edge(a, i, h):
        return links.get((a, i), one) if h == 1 else dagger(links.get((shift(a, i, -1), i), one))

    x = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
    w = radius * np.exp(1j * angle)
    put(x[0], x[1], diag(1 / w))
    omega = np.exp(2j * np.pi / 3)
    for k, (axis, sign) in enumerate(((1, -1), (2, 1), (2, -1))):
        y = [shift(u, axis, sign) for u in x]
        q = omega**k
        put(y[0], y[1], np.array([[radius, q], [-1 / q, 0]], dtype=complex))
        con = [diag(radius**a) for a in (1, -1, -1/3, 1/3)]
        for i in range(2 if k == 0 else 4):
            put(x[i], y[i], con[i])
        if k:
            for i in (1, 2, 3):
                j = (i+1) % 4
                put(y[i], y[j], dagger(con[i]) @ diag(omega**sign) @ con[j])

    # Enumerate every spatial face. Extract the paths from the actual incidence list.
    faces = []
    for a in product(range(s), repeat=3):
        for i, j in ((0, 1), (0, 2), (1, 2)):
            b, d = shift(a, i), shift(a, j)
            c = shift(b, j)
            face = (a, b, c, d)
            if set(face) == set(x):
                continue
            for seq in (face, face[::-1]):
                for offset in range(4):
                    p = seq[offset:] + seq[:offset]
                    if (p[0], p[-1]) not in [(x[t], x[(t+1) % 4]) for t in range(4)]:
                        continue
                    path = one
                    for left, right in zip(p, p[1:]):
                        axis, = [u for u in range(3) if left[u] != right[u]]
                        h = 1 if shift(left, axis) == right else -1
                        path = path @ edge(left, axis, h)
                    faces.append((x.index(p[0]), path))
    assert len(faces) == 12
    for i in range(4):
        paths = [a for label, a in faces if label == i]
        assert len(paths) == 3
        target = np.diag([3*radius**3, 0]) if i == 0 else np.zeros((2, 2))
        assert np.allclose(sum(paths), target, atol=1e-9)
        if i == 0:
            q = np.trace(dagger(edge(x[0], 0, 1)) @ sum(paths)) / 2
            assert abs(q - 1.5 * w * radius**3) < 1e-8
    norms = sorted((np.linalg.norm(t, 2) for t in links.values()), reverse=True)
    assert norms[0] <= radius + 1.0001
    assert norms[9] >= radius - 1e-9 and norms[10] <= radius**(2/3) + 1e-9
    assert sum(t**4 for t in norms) < 12 * radius**4


def harmonic(beta):
    mp.mp.dps = 180
    beta = mp.mpf(beta)
    # Angular quadrature in the original Haar integral, without Bessel derivatives.
    theta = [mp.pi * j / 128 for j in range(1, 128)]
    x = list(map(mp.cos, theta))
    weights = [mp.sin(t) * mp.exp(beta * z) for t, z in zip(theta, x)]
    b = []
    r = []
    for l in range(41):
        row = [v * mp.sin((l+1) * t) for v, t in zip(weights, theta)]
        value = mp.fsum(u * z for u, z in zip(row, x)) / mp.fsum(row)
        b.append(value)
        r.append(mp.besseli(l + 2, beta) / mp.besseli(l + 1, beta))
        assert abs(value - l / beta - r[-1]) < mp.mpf("1e-63"), (beta, l, mp.nstr(abs(value-l/beta-r[-1]), 8))
    for l in range(40):
        assert abs(r[l] * (2*(l+2)/beta + r[l+1]) - 1) < mp.mpf("1e-118")
    diff = []
    while b:
        diff.append(b[0])
        b = [y-x for x, y in zip(b, b[1:])]
    for n in range(2, 41):
        direct = mp.fsum((-1)**(n-j)*comb(n, j)*r[j] for j in range(n+1))
        assert abs(direct - diff[n]) < mp.mpf("1e-60")
    # Cancellations grow with order. Use a separate continued fraction with
    # guard digits beyond the size of the binomial coefficients.
    with mp.workdps(250):
        ratios = [mp.mpf(0)] * 641
        for j in reversed(range(640)):
            ratios[j] = 1 / (2*(j+2)/beta + ratios[j+1])
        assert max(abs(r[j] - ratios[j]) for j in range(41)) < mp.mpf("1e-160")
        roots = []
        for n in (40, 128, 512):
            value = mp.fsum((-1)**(n-j)*comb(n, j)*ratios[j] for j in range(n+1))
            if n == 40:
                assert abs(value - diff[n]) < mp.mpf("1e-60")
            roots.append(round(float(abs(value)**(mp.mpf(1)/n)), 8))
        print(f"beta {float(beta):g}, roots at 40, 128 and 512 {roots}")


if __name__ == "__main__":
    for case in product((6, 7), (8, 21), (0, 0.6, 2.8)):
        geometry(*case)
    print("12 periodic geometries, each with 12 external paths and 10 large links")
    for value in ("0.5", "2", "9"):
        harmonic(value)
    print("123 Haar quadratures, 120 recurrences and 117 differences")
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss * (1 if sys.platform == "darwin" else 1024) < 2_000_000_000
