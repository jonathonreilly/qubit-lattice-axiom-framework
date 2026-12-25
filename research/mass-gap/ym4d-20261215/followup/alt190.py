"""Exact finite consistency tests for alt190.md. No Wilson integration."""
from fractions import Fraction as R
from itertools import combinations
from math import comb


def matrix_rank(rows):
    a = [list(map(R, row)) for row in rows]
    rank = 0
    for j in range(len(a[0])):
        i = next((i for i in range(rank, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[rank], a[i] = a[i], a[rank]
        pivot = a[rank][j]
        a[rank] = [w / pivot for w in a[rank]]
        for k in range(rank + 1, len(a)):
            a[k] = [v - a[k][j] * w for v, w in zip(a[k], a[rank])]
        rank += 1
    return rank


def orientation_check():
    planes = list(combinations(range(4), 2))
    result = []
    for axis in range(4):
        rows = []
        for j, k in combinations([d for d in range(4) if d != axis], 2):
            for a, b in [(j, k), (k, j)]:
                rows.append([int(set(p) == {axis, a}) - int(set(p) == {b, a})
                             for p in planes])
        assert all(not sum(row) for row in rows)
        assert matrix_rank(rows) == matrix_rank(rows[:-1]) == 5
        assert matrix_rank(rows[:-2]) < 5
        result.append(matrix_rank(rows))
    return result


def convolve(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            key = (i + k, j + l)
            out[key] = out.get(key, R(0)) + x * y
    return {k: v for k, v in out.items() if v}


def add(*arrays):
    out = {}
    for a in arrays:
        for k, v in a.items():
            out[k] = out.get(k, R(0)) + v
    return {k: v for k, v in out.items() if v}


def stencil_check():
    identity = {(0, 0): R(1)}
    w = {(j, k): R(1, 4) for j in range(2) for k in range(2)}
    residual = add(identity, {k: -v for k, v in w.items()})
    square = convolve(residual, residual)
    cube = convolve(square, residual)
    q = add(identity, residual, square)
    assert add(convolve(q, w), cube) == identity
    assert add(convolve(add(identity, residual), w), cube) != identity
    # The residual kills every polynomial of total degree below three.
    moments = [sum(v * i ** a * j ** (d-a) for (i, j), v in cube.items())
               for d in range(4) for a in range(d+1)]
    assert moments[:6] == [0] * 6 and any(moments[6:])
    # At equal arguments, the 3rd power leaves a coefficient -1/8*8.
    assert sum(v * comb(i+j, 3) for (i, j), v in cube.items()) == -1
    return len(cube)


def transfer_check():
    # Positive mixture of three axial eigenvalues, including a zero.
    poles = [(R(0), R(2)), (R(1, 4), R(3)), (R(7, 8), R(1, 5))]
    def density(cosine):
        return 20 + 2 * sum(w * (cosine - x) / (1 - 2*x*cosine + x*x)
                            for x, w in poles)
    for t in (R(1), R(4, 5), R(-1, 7)):
        for u in (R(-1), R(-1, 3)):
            diff = density(t) - density(u)
            terms = [2*(t-u)*w*(1-x*x) /
                     ((1-2*x*t+x*x)*(1-2*x*u+x*x)) for x, w in poles]
            assert diff == sum(terms) and min(terms) > 0
            assert diff != sum(terms[1:])
    # A visible moving pole with mass (1-lambda)^3 leaves finite curvature.
    def drop(n):
        x = 1 - R(1, n)
        c = 1 - R(1, 2*n*n)
        return 2*(1-c)*(1+x)*(1-x)**2/(1-2*x*c+x*x)
    assert all(n*n*drop(n) == 1 for n in (2, 5, 97, 10007))
    return density(R(1)) - density(R(-1))


def alias_check():
    # An axial density with nonpositive nonconstant diagonal coefficients.
    # Frequencies x,y denote cosines in the two swapped axes.
    e = R(1, 4)
    def density(x, y):
        return 1 + (x+y)/2 + e*(1-x*y)
    for c in (R(3, 5), R(9, 10), R(9999, 10000)):
        start = density(R(1), R(1))
        mid = density(R(1), c)
        direct = density(c, c)
        alias = density(-c, -c)
        # Restrict the position covariance to multiples of (1,-1).
        # Its nonzero lags are the two mixed cosine coefficients -e/4.
        diagonal_drop = -e/2 * ((2*c*c - 1)-1)
        assert start > mid > direct
        assert alias == start-mid + mid-direct + 2*diagonal_drop
        assert direct < start and direct + alias > start
        assert alias != start-direct + diagonal_drop
    return alias


if __name__ == "__main__":
    print("orientation ranks", orientation_check())
    print("cubic residual sites", stencil_check())
    print("axial difference", transfer_check())
    print("last alias", alias_check())
