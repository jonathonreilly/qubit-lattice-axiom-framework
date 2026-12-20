"""Finite controls for round 114i. Use the numeric lock and the handoff environment."""
import itertools as it
import math
import os
import resource
import sys
from fractions import Fraction as Q

THREADS = ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
           "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")
if not __debug__ or any(os.getenv(key) != "1" for key in THREADS):
    raise RuntimeError("enable assertions and set all thread limits to one")
if os.getpriority(os.PRIO_PROCESS, 0) < 1:
    raise RuntimeError("run at reduced priority")

import numpy as np


def memory():
    unit = 1 if sys.platform == "darwin" else 1024
    if unit * resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 1_500_000_000:
        raise MemoryError("diagnostic RSS threshold")


def radius(x):
    return max(map(abs, x))


def step(x, i):
    return x[:i] + (x[i] + 1,) + x[i + 1:]


def shell(lo, hi):
    # Relative cochain rank by elimination, without selecting a forest.
    vertices = {x for x in it.product(range(-hi, hi + 1), repeat=4) if radius(x) >= lo}
    interior = sum(lo < radius(x) < hi for x in vertices)
    free = {}
    for x in sorted(vertices):
        for i in range(4):
            y = step(x, i)
            if y in vertices and not (radius(x) == radius(y) in (lo, hi)):
                free[x, i] = len(free)
    pivots = {}
    faces = 0
    for x in sorted(vertices):
        for i, j in it.combinations(range(4), 2):
            a, b = step(x, i), step(x, j)
            if a not in vertices or b not in vertices or step(a, j) not in vertices:
                continue
            row = sum(1 << free[e] for e in ((x, i), (a, j), (b, i), (x, j)) if e in free)
            faces += bool(row)
            while row:
                pivot = row.bit_length()
                if pivot not in pivots:
                    pivots[pivot] = row
                    break
                row ^= pivots[pivot]
    assert len(pivots) == len(free) - interior - 1
    print("relative GF2 rank", lo, hi, "edges", len(free), "vertices", interior,
          "faces", faces, "rank", len(pivots), "residual", len(free) - interior - len(pivots))
    memory()


def swap():
    # Marginalize a hidden coordinate. Test a nonrectangular event, exactly.
    K = [[sum((1 + x + 2 * h) * (3 + y * y + h * y) for h in range(3))
          for y in range(4)] for x in range(3)]
    data = [(x, y, (3 + x) * K[x][y] * (7 - y))
            for x, y in it.product(range(3), range(4))]
    total = sum(w for x, y, w in data)
    values = [(x, y, Q(w, total)) for x, y, w in data]
    test = lambda x, y: (x + 2 * y) % 3 == 1
    p = q = moved = Q(0)
    for x, y, w in values:
        if test(x, y):
            p += w
        for u, v, z in values:
            if test(x, v):
                q += w * z
            if test(x, y):
                moved += w * z * Q(K[x][v] * K[u][y], K[x][y] * K[u][v])
    assert p != q == moved
    print("pair event P Q exchanged", p, q, moved)


def multiply(x, y):
    a, b, c, d = x
    w, s, t, u = y
    return np.array([a*w-b*s-c*t-d*u, a*s+b*w+c*u-d*t,
                     a*t-b*u+c*w+d*s, a*u+b*t-c*s+d*w])


def inverse(x):
    return x * (1, -1, -1, -1)


def expq(v):
    r = np.linalg.norm(v)
    return np.r_[math.cos(r), np.sinc(r / np.pi) * v]


def shifts():
    # Noncommuting prefixes and a positive spatial weight in a small transfer.
    n = 13
    rows = np.array([[expq(np.array([math.sin(k + l), .19 * (l - k), math.cos(2*k + l)]))
                      for l in range(3)] for k in range(n)])
    beta, t = 3., -.71
    coeff = np.array([2., -1., 2.]) / 3
    u = np.array([0., 1., 2., 2.]) / 3
    new = np.empty_like(rows)
    b = np.empty_like(rows[:, :, 1:])
    for i, row in enumerate(rows):
        path = np.array([1., 0., 0., 0.])
        for l, x in enumerate(row):
            b[i, l] = multiply(multiply(inverse(path), u), path)[1:] * coeff[l]
            new[i, l] = multiply(expq(t * b[i, l] / math.sqrt(beta)), x)
            path = multiply(path, x)

    def kernel(x, y):
        return np.exp(beta * (x.reshape(n, -1) @ y.reshape(n, -1).T - 3))

    k, g, h = kernel(rows, rows), kernel(new, rows), kernel(new, new)
    for i, j in it.product(range(n), repeat=2):
        z = np.array([multiply(x, inverse(y))[1:] for x, y in zip(rows[i], rows[j])])
        s = math.sqrt(beta) * np.sum(b[i] * z)
        assert math.log(g[i, j] / k[i, j]) >= -t * s - t*t/2 - 1e-12
        chords = math.sqrt(beta) * np.linalg.norm(rows[i] - rows[j], axis=1)
        bound = sum(abs(coeff[l]) * chords[l] * sum(chords[:l]) for l in range(3))
        assert math.log(h[i, j] / k[i, j]) <= 2 * abs(t) * bound / math.sqrt(beta) + 1e-12
    d = np.diag(np.linspace(.5, 1.5, n))
    a, b1, c = d @ k @ d, d @ g @ d, d @ h @ d
    assert np.linalg.eigvalsh(np.block([[c, b1], [b1.T, a]]))[0] > -1e-11
    ratio = np.linalg.norm(b1, 2)**2 / (np.linalg.norm(a, 2) * np.linalg.norm(c, 2))
    assert ratio <= 1 + 1e-12
    assert np.linalg.norm(h - k) > 1e-4
    print("shifted Gram norm ratio", format(ratio, ".8f"), "double shift differs from original")
    memory()


def covariance():
    # Rank, first singular value and folding on finite open cubes.
    side = 3
    v = list(it.product(range(side), repeat=4))
    edges = [(x, i) for x in v for i in range(4) if x[i] < side - 1]
    idx = {e: l for l, e in enumerate(edges)}
    faces = [(x, i, j) for x in v for i, j in it.combinations(range(4), 2)
             if x[i] < side - 1 and x[j] < side - 1]
    d = np.zeros((len(faces), len(edges)))
    for a, (x, i, j) in enumerate(faces):
        d[a, [idx[x, i], idx[step(x, i), j], idx[step(x, j), i], idx[x, j]]] = 1, 1, -1, -1
    spectrum = np.linalg.eigvalsh(d.T @ d)
    assert np.sum(spectrum < 1e-10) == len(v) - 1
    assert abs(spectrum[len(v)-1] - 8 * math.sin(math.pi / (2*side))**2) < 1e-10
    a = np.cos(1.31 * np.arange(len(edges)))
    lookup = {f: y for f, y in zip(faces, d @ a)}

    def fold(x):
        return tuple(min(t % 4, 4 - t % 4) for t in x)

    def link(x, i):
        u, w = fold(x), fold(step(x, i))
        return a[idx[min(u, w), i]] * (w[i] - u[i])

    count = 0
    for x in it.product(range(-1, 4), repeat=4):
        for i, j in it.combinations(range(4), 2):
            value = link(x, i) + link(step(x, i), j) - link(step(x, j), i) - link(x, j)
            corners = [fold(z) for z in (x, step(x, i), step(x, j), step(step(x, i), j))]
            sign = (corners[1][i] - corners[0][i]) * (corners[2][j] - corners[0][j])
            assert abs(value - sign * lookup[min(corners), i, j]) < 1e-12
            count += 1
    print("open curl rank", int(np.sum(spectrum > 1e-10)), "folded signed faces", count)
    memory()


def gaussian():
    # Direct product quadrature against independent standard normals.
    x, w = np.polynomial.hermite.hermgauss(48)
    x, w = math.sqrt(2) * x, w / math.sqrt(math.pi)
    a, b = x[:, None], x[None, :]
    errors = []
    for rho in (.04, .11, -.14):
        z = np.exp((2*rho*a*b-rho**2*(a*a+b*b))/(2*(1-rho**2))) / math.sqrt(1-rho**2)
        for q in (1.5, 2, 3, 4):
            target = (1-rho**2)**((1-q)/2) / math.sqrt(1-(q-1)**2*rho**2)
            errors.append(abs(w @ (z**q) @ w - target))
        errors.append(abs(w @ ((z-1-rho*a*b)**2) @ w - rho**4/(1-rho**2)))
        errors.append(abs(w @ ((a*a-1)*(b*b-1)*z/2) @ w - rho**2))
    assert max(errors) < 1e-11
    print("joint Gaussian moment, projection and quadratic errors below 1e-11")
    # Independent numerical integration of the spatial derivative energies.
    x, w = np.polynomial.legendre.leggauss(32)
    t = (x + 1) * math.pi
    n0, n1, n2 = (w @ (y*y) / 2 for y in ((1-np.cos(t))/2, np.pi*np.sin(t), 2*np.pi**2*np.cos(t)))
    rms = math.sqrt(n2/n1 + 2*n1/n0)
    assert abs(rms**2 / math.pi**2 - 20/3) < 1e-12
    lower = math.exp(-2*rms/128)
    assert lower > 7/8
    print("crossing lower A=128", format(lower, ".9f"))
    memory()


if __name__ == "__main__":
    memory()
    for pair in ((1, 2), (1, 3), (2, 3)):
        shell(*pair)
    swap()
    shifts()
    covariance()
    gaussian()
    print("finite controls only")
