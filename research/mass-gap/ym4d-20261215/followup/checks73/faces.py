"""Small exact controls of FC73, GR73 and NP73. No Wilson approximation."""
from itertools import combinations, product
import os
from random import Random
import resource
import sys


def budget():
    if not __debug__:
        raise RuntimeError("Assertions are required")
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[key] == "1"
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    assert peak < 2_000_000_000
    return peak


# Scalar face constraints only. Rank by elementary row operations.
P = 65537


def rank(rows):
    pivots = {}
    for row in rows:
        r = list(row)
        for i in range(len(r)):
            if (a := r[i] % P):
                if i not in pivots:
                    inv = pow(a, -1, P)
                    pivots[i] = [x*inv % P for x in r]
                    break
                r = [(x-a*y) % P for x, y in zip(r, pivots[i], strict=True)]
    return len(pivots)


def unit(n, i):
    return [int(k == i) for k in range(n)]


def cauchy(xs, ys):
    return [[pow(x-y, -1, P) for y in ys] for x in xs]


def matrix(rng, d):
    data = rng.sample(range(P), 2*d)
    return cauchy(data[:d], data[d:])


def corner_checks(m):
    rows = [unit(4, k) for k in range(4)] + m
    assert all(rank(c) == 4 for c in combinations(rows, 4))


def box():
    # All unknowns, including the interiors. No propagation from a corner.
    rng = Random(735)
    cells = list(product(range(2), repeat=4))

    def port(d, c, side):
        t = list(c)
        t[d] += side
        return d, tuple(t)

    faces = sorted({port(d, c, s) for d, c, s in product(range(4), cells, range(2))})
    base = {f: unit(len(faces), i) for i, f in enumerate(faces)}
    eq = []
    for c in cells:
        m = matrix(rng, 4)
        corner_checks(m)
        for d in range(4):
            row = base[port(d, c, 1)].copy()
            for j in range(4):
                row[faces.index(port(j, c, 0))] = -m[d][j]
            eq.append(row)
    n = rank(eq)
    assert n == 64

    def h(items):
        return rank(eq + [base[f] for f in items]) - n

    boundary = {f for f in faces if f[1][f[0]] != 1}
    assert h(boundary) == h(faces) == 32
    for d in range(4):
        cut = {f for f in faces if f[0] == d and f[1][d] == 1}
        left = {f for f in faces if f[1][d] == 0} | cut
        right = set(faces) - left | cut
        assert h(left) + h(right) == h(faces) + h(cut)
        both = {f for f in boundary if f[0] == d}
        assert h(both) == 16 and h(cut) == 8
        a = {f for f in both if f[1][(d+1) % 4] == 0 and f[1][d] == 0}
        b = {f for f in both if f[1][(d+1) % 4] == 1}
        assert h(a | b) == h(a) + h(b)
    print("4D box: 96 ports, 64 independent constraints, boundary and total rank 32")
    print("1120 invertible four-port projections, four screens and single-to-pair tests")


def diagonal():
    # The four shared spectator values are independent inputs on one cell.
    rows = cauchy(range(20, 36), range(4))
    half = [rows[j:j+2] for j in range(0, len(rows), 2)]
    for f, g in combinations(half, 2):
        corner_checks(f + g)
    for f in half:
        assert rank(f+f) == 2
        assert rank([f[0], f[0]]) == 1
    print("diagonal cell: 28 distinct pairs, 1960 free projections, 8 repeat failures")


def projected(t, u, v, a, b, rng):
    # Separate check by propagation of two-dimensional linear forms.
    # The same matrix at every cell could impose extra cancellations.
    width, height = a+b, u+t+v
    basis = [unit(width+height, k) for k in range(width+height)]
    planes = [basis[:width]]
    for j in range(height):
        west = basis[width+j]
        top = []
        for south in planes[-1]:
            def combine(pair):
                x, y = pair
                return [(x*w+y*s) % P for w, s in zip(west, south, strict=True)]
            east, north = map(combine, matrix(rng, 2))
            top.append(north)
            west = east
        planes.append(top)
    x = planes[u][:a] + planes[u+t][:a]
    y = planes[0][a:] + planes[-1][a:]
    return rank(x) + rank(y) - rank(x+y)


def increments():
    rng = Random(737)
    count = 0
    for t, u, v, extra in product((1, 2, 3), (0, 1, 4), (0, 2, 5), (0, 2)):
        height = t+u+v
        amounts = []
        for b in range(height+2):
            amounts.append(projected(t, u, v, t+extra, b, rng))
            count += 1
        changes = [y-x for x, y in zip(amounts, amounts[1:])]
        assert changes == [0]*(u+v) + [1]*t + [0], (t, u, v, extra, changes)
    print("direct projected ranks of paired ends", count, "widths, 54 increment lists")


def wires():
    # Independent labels run at the two slopes. Count sets, not field ranks.
    def row(x, n, z):
        return {(j-k*z, k) for j in range(x, x+n) for k in (-1, 1)}

    def wall(x, t):
        return {(x-z-1, 1) for z in range(t)} | {(x+z, -1) for z in range(t)}

    k = fail = 0
    for w, t in product(range(1, 11), range(1, 11)):
        sides = [row(0, w, 0), row(0, w, t), wall(0, t), wall(w, t)]
        full = set.union(*sides)
        assert len(full) == 2*(w+t)
        assert all(set.union(*triple) == full for triple in combinations(sides, 3))
        grid = set.union(*(row(0, w, z) for z in range(t+1)))
        assert grid == full
    for t, u, v, w in product(range(1, 5), range(5), range(5), range(1, 30)):
        a = row(-w, w, 0)
        x = a | row(-w, w, t)
        r = row(0, w, 0) | row(0, w, t)
        y = row(0, w, -u*t) | row(0, w, (1+v)*t)
        joint = len(x & y)
        correction = len((x & r) - y)
        c = lambda z: len(a & (row(0, w, 0) | row(0, w, z)))
        assert joint + correction == len(x & r) + c(u*t) + c(v*t)
        fail += int(correction > 0)
        if w >= (1+u+v)*t:
            assert joint == (2+u+v)*t and not correction
        k += 1
    assert fail > 0
    print("wires: 100 grids,", k, "four-time identities,", fail, "need correction")


if __name__ == "__main__":
    budget()
    box()
    diagonal()
    increments()
    wires()
    print("peak resident bytes", budget(), file=sys.stderr)
