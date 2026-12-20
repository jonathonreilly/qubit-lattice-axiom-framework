"""Finite algebra checks of BS99 and WP99. No simulated Wilson measure."""
import itertools
import math
import os
import resource
import sys

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
            "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    assert os.environ.get(key) == "1"
assert os.getpriority(os.PRIO_PROCESS, 0) >= 10

import numpy as np


def rss():
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return value if sys.platform == "darwin" else value * 1024


def move(x, i, d):
    return tuple(a + d * (k == i) for k, a in enumerate(x))


def det_exact(mat):
    """Bareiss elimination of an integer matrix."""
    a = mat.tolist()
    div, sign = 1, 1
    for i in range(len(a) - 1):
        if not a[i][i]:
            j = next(j for j in range(i + 1, len(a)) if a[j][i])
            a[i], a[j] = a[j], a[i]
            sign *= -1
        row, pivot = a[i], a[i][i]
        for sub in a[i + 1:]:
            val = sub[i]
            for j in range(i + 1, len(a)):
                sub[j], residue = divmod(sub[j] * pivot - val * row[j], div)
                assert residue == 0
        div = pivot
    return sign * a[-1][-1]


def section(n):
    # Recover maximal segments directly from transverse grid coordinates.
    sites = list(itertools.product(range(n + 1), repeat=3))
    edges = [(x, i) for x in sites for i in range(3) if x[i] < n]
    pos = {e: k for k, e in enumerate(edges)}
    grad = np.zeros((len(edges), len(sites)), dtype=int)
    segments = {}
    pinned = set()
    for k, (x, i) in enumerate(edges):
        grad[k, sites.index(x)] = -1
        grad[k, sites.index(move(x, i, 1))] = 1
        # Last transverse insertion, in order 0,1,2 at each dyadic level.
        ranks = [(min(n, a & -a), -j) for j, a in enumerate(x)
                 if j != i and a not in (0, n)]
        if ranks:
            h, neg = min(ranks)
            length = h if i < -neg else 2 * h
        else:
            length = n
        start = move(x, i, -(x[i] % length))
        label = (start, i, length)
        segments.setdefault(label, []).append(k)
        if not ranks and not any(x[j] for j in range(i + 1, 3)):
            pinned.add(label)
    assert len(pinned) == 7
    free = sorted(segments.keys() - pinned)
    assert len(free) == len(edges) - len(sites) + 1
    assert all(len(group) == label[-1] for label, group in segments.items())
    rep = np.zeros((len(edges), len(free)), dtype=int)
    for j, label in enumerate(free):
        rep[segments[label], j] = 1
    lengths = [label[-1] for label in free]
    a = grad[:, 1:]
    det = abs(det_exact(np.column_stack((a, rep))))
    assert det == math.prod(lengths)
    if n > 1:
        assert det != 1  # using common link values without the Jacobian fails
    print("N", n, "edges", len(edges), "sums", len(free), "det times lengths", det)
    faces = []
    for x, i in edges:
        for j in range(i + 1, 3):
            if x[j] < n:
                row = np.zeros(len(edges))
                row[pos[x, i]] = row[pos[move(x, i, 1), j]] = 1
                row[pos[x, j]] = row[pos[move(x, j, 1), i]] = -1
                faces.append(row)
    curl = np.array(faces)
    assert np.max(np.abs(curl @ a)) == 0
    return a, rep / np.array(lengths), curl


def rotation(i, theta):
    mat = np.eye(3)
    j, k = (i + 1) % 3, (i + 2) % 3
    mat[j, j] = mat[k, k] = math.cos(theta)
    mat[j, k], mat[k, j] = -math.sin(theta), math.sin(theta)
    return mat


def direct(a, rep, curl, roots):
    # Build the entire precision from linear faces in segment and vertex variables.
    e, m = rep.shape
    u = len(roots)
    f, s, d = [np.zeros((3 * e * u, 3 * e * u)) for _ in range(3)]
    space = np.zeros((3 * len(curl) * u, 3 * e * u))
    path = np.eye(3)
    frames = []
    for t, rot in enumerate(roots):
        frames.append(path)
        path = path @ rot
        sl = slice(3 * e * t, 3 * e * (t + 1))
        z = slice(sl.start, sl.start + 3 * m)
        v = slice(z.stop, sl.stop)
        j = (t + 1) % u
        zp = slice(3 * e * j, 3 * e * j + 3 * m)
        f[sl, z] = s[sl, z] = np.kron(rep, np.eye(3))
        s[sl, zp] = np.kron(rep, rot)
        f[sl, zp] = -s[sl, zp]
        f[sl, v] = np.kron(a, np.eye(3))
        d[sl, v] = np.kron(abs(a) / 2, np.eye(3))
        space[t * 3 * len(curl):(t + 1) * 3 * len(curl), z] = np.kron(curl @ rep, np.eye(3))
    precision = space.T @ space + f.T @ f
    cov = np.linalg.solve(precision, f.T).T
    fd = (cov @ d.T).reshape(u * e, 3, u * e, 3)
    fs = (cov @ s.T).reshape(u * e, 3, u * e, 3)
    assert abs(fd - fd.transpose(0, 3, 2, 1))[np.arange(u * e), :, np.arange(u * e), :].max() < 2e-11
    coeff = np.array([[block[1, 2] - block[2, 1], block[2, 0] - block[0, 2],
                       block[0, 1] - block[1, 0]]
                      for k in range(e * u) for block in [fs[k, :, k, :]]]).reshape(u, e, 3)
    factor = np.linalg.cholesky(precision)
    assert np.max(np.abs(factor @ factor.T - precision)) < 2e-11
    return np.log(np.diag(factor)).sum(), coeff, path, frames


def winding(a, rep, curl):
    base = rep.T @ curl.T @ curl @ rep
    max_var = np.diag(rep @ np.linalg.solve(base, rep.T)).max()
    ev = np.linalg.eigvalsh(curl.T @ curl)
    omega = np.arccosh(1 + ev[ev > 1e-8] / 2)
    assert len(omega) == rep.shape[1]
    for u in (4, 7):
        ref, zero, _, _ = direct(a, rep, curl, [np.eye(3)] * u)
        assert abs(zero).max() < 1e-12
        for angles in ((0.8, -0.4, 0.25), (0.02, 0.04, -0.01)):
            roots = [rotation(i, x) for i, x in enumerate(angles)] + [np.eye(3)] * (u - 3)
            val, coeff, path, frames = direct(a, rep, curl, roots)
            ct = (path.trace() - 1) / 2
            sine_axis = (path - path.T)[[2, 0, 1], [1, 2, 0]] / 2
            cost = np.log1p((1 - ct) / (np.cosh(u * omega) - 1)).sum()
            assert abs(val - ref - cost) < 2e-10
            pred = (2 / (np.cosh(u * omega) - ct)).sum() * sine_axis
            for mat, values in zip(frames, coeff):
                assert abs(mat @ values.sum(axis=0) - pred).max() < 2e-11
            assert np.linalg.norm(pred) > 1e-6
            ratio = u * (coeff ** 2).sum() / (max_var * cost)
            assert 0 < ratio <= 16
            print("period", u, "W %.10g" % cost, "scaled square %.8g" % ratio)


def expq(x):
    radius = np.linalg.norm(x)
    return np.r_[math.cos(radius), np.sinc(radius / math.pi) * x]


def mul(a, b):
    return np.r_[a[0] * b[0] - a[1:] @ b[1:],
                 a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:])]


def action():
    a, b, r, d = np.array([[1., 1, 3], [0, 2, -1], [1, -3, 0], [4, 2, -2]])
    f = a - b + r
    cubic = f @ np.cross(a + b, d)
    assert cubic != 0

    def exact(t):
        diff = mul(expq(t * a), expq(t * (d + r / 2))) - mul(expq(t * (d - r / 2)), expq(t * b))
        return diff @ diff / (2 * t * t)

    for scale in (1, 8, 64):
        t = 1e-5 / scale
        odd = (exact(t) - exact(-t)) / (2 * t)
        assert abs(odd - cubic) < 1e-6 * abs(cubic)
        assert abs(odd + cubic) > abs(cubic)
        print("mixed face cubic", cubic, "odd difference %.9g" % odd)
        d *= 8
        cubic *= 8
    lam = 32
    outside = np.array([1.25 * math.pi * lam, 0., 0.])
    assert np.linalg.norm(outside) > math.pi * lam
    assert np.linalg.norm(expq(outside / lam) - expq(-0.6 * outside / lam)) < 1e-14
    print("outside principal chart two logs give the same segment product")


if __name__ == "__main__":
    section(1)
    matrices = section(2)
    section(4)
    winding(*matrices)
    action()
    print("peak bytes", rss())
    assert rss() < 2_000_000_000
