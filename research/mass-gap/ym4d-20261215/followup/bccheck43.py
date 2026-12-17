"""Exact controls for WB43. No Wilson samples or asymptotic tests."""
from fractions import Fraction as F
from itertools import product


def powers():
    cap, a0 = F(37, 36), F(5, 6)
    assert 3 * cap - 1 - F(5, 2) * a0 == 0
    delta, kappa = F(1, 600), F(1, 2000)
    a, x = a0 - kappa, cap - delta
    assert F(9, 10) < x and 0 < kappa < min(delta / 2, F(1, 120))
    assert F(6, 5) * a < 1 and F(21, 20) * a - 1 < -a / 10
    assert a * (2 - F(24, 10)) < 0
    # Three independent exponents, before taking the largest.
    closed = 3 * (x - a) + a / 2 - 1
    changed = 2 * (x - a) + max(a / 2, x / 2, x - a / 2) - 1
    older = 3 * (x - a) + a - F(7, 5)
    assert changed == closed == F(5, 2) * kappa - 3 * delta < 0 < older
    # At scale r=lambda^t take the two endpoint costs of the boundary count.
    def exponent(t, count_dimension):
        return count_dimension * (a - t) + 2 * (t - a) + t - 1
    assert exponent(0, 3) == exponent(a, 3) == a - 1 < 0 < exponent(0, 4)
    print('powers for closedness, tree change and earlier reflection', closed, changed, older)
    print('boundary and bulk substitutes at unit depth', exponent(0, 3), exponent(0, 4))


def counts():
    n, b = 32, 8
    for center in [(0, 0, 0, 0), (16, 16, 16, 16), (1, 15, 18, 29)]:
        pieces = {r: set() for r in (1, 2, 4, 8)}
        ranges = [range(max(0, x - b), min(n, x + b + 1)) for x in center]
        volume = 0
        for point in product(*ranges):
            depth = min(min(point) + 1, n - max(point), b)
            r = 1 << (depth.bit_length() - 1)
            pieces[r].add(tuple(x // r for x in point))
            volume += 1
        assert volume == len(ranges[0]) * len(ranges[1]) * len(ranges[2]) * len(ranges[3])
        for r, blocks in pieces.items():
            # Eight possible sides, at most two intersecting grid slabs,
            # at most 4b/r grid intervals on every other axis.
            assert len(blocks) <= 16 * (4 * b // r) ** 3
            assert len(blocks) * F(r, b)**2 * r <= 1024*b
        print('depth pieces', center, [len(v) for v in pieces.values()])


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return [list(x) for x in zip(*a)]


def multiply(a, b):
    columns = transpose(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in columns] for row in a]


def plus(a, b, sign=1):
    return [[x+sign*y for x, y in zip(row, other)] for row, other in zip(a, b)]


def solve(a, b):
    rows = [x+y for x, y in zip(a, b)]
    n = len(a)
    for j in range(n):
        pivot = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        scale = rows[j][j]
        rows[j] = [x/scale for x in rows[j]]
        for i in range(n):
            if i != j:
                coefficient = rows[i][j]
                rows[i] = [x-coefficient*y for x, y in zip(rows[i], rows[j])]
    return [x[n:] for x in rows]


def anchor():
    # A small scalar nonconstant perturbation on an open 2D grid.
    # Check every source column by the original rooted equation.
    vertices = list(product(range(3), repeat=2))
    edges = [(i, j) for i, x in enumerate(vertices) for j, y in enumerate(vertices)
             if i < j and sum(abs(s-t) for s, t in zip(x, y)) == 1]
    n = len(vertices)
    d = [[F((v == j) - (v == i)) for v in range(n)] for i, j in edges]
    p = [[F(2*(v == i) + (v == j), 70+e) for v in range(n)]
         for e, (i, j) in enumerate(edges)]
    dt = transpose(d)
    k = solve(plus(multiply(dt, d), [[F(1, n)]*n]*n), dt)
    operator = plus(identity(n), multiply(k, p), -1)
    z = solve(operator, [[-x for x in row] for row in k])
    ell = solve(operator, [[F(1)]]*n)
    lhs = multiply(dt, plus(p, d, -1))
    assert multiply(lhs, z) == dt and any(z[0])
    for q in (0, n-1):
        corrected = [[x-ell[i][0]*y/ell[q][0] for x, y in zip(row, z[q])]
                     for i, row in enumerate(z)]
        wrong = [[x-y for x, y in zip(row, z[q])] for row in z]
        assert not any(corrected[q]) and multiply(lhs, corrected) == dt
        assert not any(wrong[q]) and multiply(lhs, wrong) != dt
        # Delete the anchor equation and impose the anchor directly.
        keep = [i for i in range(n) if i != q]
        reduced = solve([[lhs[i][j] for j in keep] for i in keep], [dt[i] for i in keep])
        assert reduced == [corrected[i] for i in keep]
    print('rooted inverse agrees with direct deletion for both corners and all', len(edges), 'sources')


if __name__ == '__main__':
    powers()
    counts()
    anchor()
