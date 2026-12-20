"""Finite deterministic checks for LA103i and IP103i, no fits to Wilson data."""

import itertools as it
import math
import os
import resource
import sys
from fractions import Fraction as Fr

import numpy as np


def memory():
    used = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert used * (1 if sys.platform == "darwin" else 1024) < 1_500_000_000


def near(a, b, tol=2e-10):
    err = float(np.max(np.abs(np.asarray(a) - np.asarray(b))))
    assert err < tol, err
    return err


def step(v, i, length=1):
    return v[:i] + (v[i] + length,) + v[i + 1:]


def vertices(shape):
    return list(it.product(*(range(m) for m in shape)))


def grid(shape):
    verts = vertices(shape)
    ids = {v: j for j, v in enumerate(verts)}
    edges = [(v, i) for v in verts for i, m in enumerate(shape) if v[i] + 1 < m]
    idx = {e: j for j, e in enumerate(edges)}
    faces = [(v, i, j) for v, i in edges for j in range(i) if (v, j) in idx]
    grad = np.zeros((len(edges), len(ids)))
    curl = np.zeros((len(faces), len(edges)))
    for n, (v, i) in enumerate(edges):
        grad[n, [ids[v], ids[step(v, i)]]] = [-1, 1]
    for n, (v, i, j) in enumerate(faces):
        curl[n, [idx[v, i], idx[step(v, i), j], idx[step(v, j), i], idx[v, j]]] = [1, 1, -1, -1]
    near(curl @ grad, 0)
    return edges, grad[:, 1:], curl


def logdet(matrix):
    return 2 * np.log(np.diag(np.linalg.cholesky(matrix))).sum()


def bare(shape):
    # Tree from each vertex to zero by decreasing its first nonzero coordinate.
    edges, grad, curl = grid(shape)
    cols = [n for n, (v, i) in enumerate(edges) if any(v[:i])]
    assert len(cols) == len(edges) - grad.shape[1]
    reduced = curl[:, cols]
    return logdet(reduced.T @ reduced)


def normal():
    count = 0
    for q, depth, fixed in it.product([Fr(1, 3), Fr(7, 9), Fr(99, 100)], range(1, 13), (0, 1)):
        mu = 1 / q + q - 2
        # Effective stiffness from eliminating the last variable, one at a time.
        stiffness = mu + fixed
        for _ in range(1, depth):
            stiffness = mu + stiffness / (1 + stiffness)
        g = q / (1 - q)
        target = (g * (1 - q**(2*depth)) / (1 + q**(2*depth+1)) if fixed
                  else g * (1 + q**(2*depth-1)) / (1 - q**(2*depth)))
        assert stiffness * target == 1
        assert mu * (1 + 2*g)**2 == 4 + mu
        if depth == 1:
            assert target != 1 / (mu + 1 - fixed)
        count += 1
    print("Exact normal eliminations, both end conditions and surface identity", count)


def join(shape, depth):
    edges, grad, curl = grid(shape)
    gram = grad.T @ grad
    proj = np.eye(len(edges)) - grad @ np.linalg.solve(gram, grad.T)
    eig_free = []
    vertex = []
    for j in vertices(shape):
        mu = sum(4*math.sin(math.pi*a/(2*m))**2 for a, m in zip(j, shape))
        if any(j):
            vertex.append(mu)
        eig_free.extend([mu] * max(0, sum(a > 0 for a in j) - 1))
    near(logdet(gram), sum(map(math.log, vertex)) - math.log(math.prod(shape)))
    w = 2*np.arcsinh(np.sqrt(eig_free)/2)
    q = np.exp(-w)
    g_n = (1 + q**(2*depth-1)) / (np.expm1(w)*(1-q**(2*depth)))
    predicted = logdet(gram) + np.log1p(2*g_n).sum()
    full = bare(shape + (2*depth,)) - 2*bare(shape + (depth,))
    near(full, predicted)
    assert abs(full - logdet(gram)) > 1
    # Restricted trace directly from the supported curl, before and after projection.
    cols = [n for n, (v, i) in enumerate(edges)
            if all(0 < v[j] < m-1 for j, m in enumerate(shape) if i != j)]
    c = curl[:, cols]
    expected = [0.] * math.prod(m-2 for m in shape)
    for j in vertices(tuple(m-1 for m in shape)):
        mu = sum(4*math.sin(math.pi*a/(2*(m-1)))**2 for a, m in zip(j, shape))
        expected.extend([mu] * max(0, 2-j.count(0)))
    near(np.linalg.eigvalsh(c.T @ c), sorted(expected))
    diff = np.eye(depth) - np.eye(depth, k=1)
    precision = np.kron(np.eye(depth), c.T @ c) + np.kron(diff.T @ diff, np.eye(len(cols)))
    h = np.linalg.inv(precision)[:len(cols), :len(cols)]
    h_minus = proj[:, cols] @ h @ proj[cols, :]
    assert np.linalg.eigvalsh(h_minus).min() > -1e-10
    cost_minus = logdet(np.eye(len(edges)) + 2*h_minus)
    assert 0 < cost_minus < full - logdet(gram)
    print("Joined box", shape, "depth", depth, "tree and mode log ratios",
          f"{full:.9f}", f"{predicted:.9f}", "constrained trace", f"{cost_minus:.9f}")
    memory()


def section_test():
    # Add a rooted gradient by midpoint equalization of actual sums.
    n, k = 32, 4
    rng = np.random.default_rng(731)
    raw = np.zeros((n+1, n+1, n+1, 3))
    raw[:k, k:2*k-1, k+1:2*k-1, 1] = rng.normal(size=(k, k-1, k-2))
    raw[:k, k+1:2*k-1, k:2*k-1, 2] = rng.normal(size=(k, k-2, k-1))

    def equalize(a):
        potential = np.zeros(a.shape[:-1])
        spacing = [n]*3
        while max(spacing) > 1:
            for axis in range(3):
                length = spacing[axis]
                coords = [range(0, n+1, h) for h in spacing]
                for v in it.product(*coords):
                    if v[axis] == n:
                        continue
                    w = step(v, axis, length)
                    middle = step(v, axis, length//2)
                    values = [a[step(v, axis, j)+(axis,)] for j in range(length)]
                    left, right = sum(values[:length//2]), sum(values[length//2:])
                    potential[middle] = (potential[v]+potential[w]+right-left)/2
                spacing[axis] //= 2
        return potential

    potential = equalize(raw)
    near(potential[k:], 0)
    assert np.max(abs(potential[:k])) > 0.05
    # The first attempted countertest at a newly inserted transverse product
    # stays local. An older segment feeding midpoint potentials does leak.
    first = raw.copy()
    first[0, k, k, 1] += 1
    near(equalize(first)[k:], 0)
    raw[0, k, 4*k, 1] += 1
    assert np.max(abs(equalize(raw)[k:])) > 0.01
    print("Section locality, new transverse product and older segment leakage passed")


def mul(a, b):
    return np.r_[a[0]*b[0] - a[1:] @ b[1:],
                 a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])]


def inv(a):
    return a * np.array([1, -1, -1, -1])


def expq(a):
    r = np.linalg.norm(a)
    return np.r_[math.cos(r), np.sinc(r/np.pi)*a]


def seam_test():
    rng = np.random.default_rng(103)
    roots = [expq(x) for x in rng.normal(size=(5, 3))]
    v, w, v0, w0, r, t, prev, other = rng.normal(size=(8, 3))
    left, right, next_left, next_right, base = roots
    errors = []
    for scale in [500, 1000, 2000]:
        def g(x):
            return expq(x/scale)

        def product(*args):
            out = args[0]
            for z in args[1:]:
                out = mul(out, z)
            return out

        # Go to raw frames and form the actual mixed plaquette before transforming.
        l0, l1 = mul(g(prev), left), product(g(prev), g(v0), next_left)
        r0, r1 = mul(g(other), right), product(g(other), g(w0), next_right)
        b = product(inv(l0), g(r), base, r0)
        b_next = product(inv(l1), g(t), base, r1)
        u = product(inv(left), g(v), next_left)
        z = product(inv(right), g(w), next_right)
        chord = scale*(mul(u, b_next) - mul(b, z))
        delta = product(l0, chord, inv(r1), inv(base))
        y = v - v0 - product(base, np.r_[0., w-w0], inv(base))[1:] + t-r
        errors.append(np.linalg.norm(delta - np.r_[0., y]))
        assert abs(np.linalg.norm(chord)-np.linalg.norm(delta)) < 1e-9
    assert errors[2] < errors[0]*0.27 and errors[2] < 0.01
    print("Noncommuting seam scaled errors", *(f"{x:.7f}" for x in errors))


def surface_test():
    def omega(m):
        return 2*np.arcsinh(np.sqrt(m)/2)

    p = 4*np.sin((np.arange(144)+0.5)*np.pi/288)**2
    a = p[:, None] + p
    bulk = sum(omega(a+b).mean() for b in p) / len(p)
    surf = sum(np.log(4+a+b).mean() for b in p) / len(p)
    near(surf, omega(a+4).mean(), 2e-12)
    ratios = []
    for side in (12, 24, 48):
        mu = 4*np.sin(np.arange(side)*np.pi/(2*side))**2
        values = omega(mu[:, None, None]+mu[None, :, None]+mu)
        open_sum = 2*values.mean() - 3*values[0].mean()/side
        ratios.append(abs(open_sum-2*bulk+3*surf/side)/abs(open_sum-2*bulk))
    assert ratios[-1] < 0.35*ratios[0] < 0.1
    print("Remaining fraction of open correction at 12, 24, 48",
          *(f"{r:.7f}" for r in ratios))
    # Twice the powers of K in the per-site errors, omitting logarithms.
    # beta ~ K^11, N = K^5. Temporal endpoints add K^-5 / u separately.
    exponents = {"interior": 10-22, "layer": 2-10+5-11, "transport": 4+5-11-10,
                 "patch logs": 8-11-10, "anchors": -4-10, "breaks": -2-10}
    assert max(exponents.values()) == -12
    assert 3*Fr(3, 22) < Fr(5, 11) and 4*Fr(3, 22) == Fr(6, 11)
    print("Power budget passed")


if __name__ == "__main__":
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
        assert os.environ[key] == "1"
    memory()
    normal()
    join((3, 3, 3), 2)
    join((4, 3, 4), 3)
    section_test()
    seam_test()
    surface_test()
    memory()
    print("Finite controls only, no continuum or long-period inference")
