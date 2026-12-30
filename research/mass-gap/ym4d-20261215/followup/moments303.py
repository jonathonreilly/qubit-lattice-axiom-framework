"""MP303. Exact checks of power matching, one-pin data and separated levels."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def coefficients(m, q):
    # Enumerate choices independently of any polynomial recurrence.
    return [sum(q**sum(J) for J in combinations(range(m), l))
            for l in range(m + 1)]


def power_test(m):
    q = m**6
    r = F(m*m - 1, m*m)
    c = coefficients(m, q)
    assert r < 1 - F(1, q*q)

    def heat(e, t):
        return 1 + sum(c[l]*(r/q**l)**t for l in range(e, m+1, 2))

    for t in range(1, m+1):
        diff = heat(0, t) - heat(1, t)
        assert diff == r**t * prod(1 - F(q**j, q**t) for j in range(m))
        assert (diff == 0) == (t < m)
    assert heat(1, m) - 1 <= F(3, q)
    assert heat(0, m) - 1 >= r**m
    # A missing copy on coordinate 1 breaks every matched trace.
    assert all(heat(0, t) != heat(1, t) - (r/q)**t for t in range(1, m))
    # Scalar line bound before taking the spatial product.
    n = (2*m)**3
    if m >= 8:
        # (1+x)^n <= 1/(1-nx) by expansion, nx<1.
        assert n*(heat(1, m)-1) < F(1, 10)
        assert 1 + n*(heat(0, m)-1) > F(10, 9)


def matrix_test():
    # Small full matrices at alternate admissible parameters.
    m, q, r = 2, 2, F(1, 2)
    c = coefficients(m, q)
    xs = list(product(*(range(d+1) for d in c)))
    n = len(xs)

    def matrix(e):
        return [[(1 + sum(r/q**l*((c[l]+1)*(x[l] == y[l])-1)
                         for l in range(e, m+1, 2)))/n
                 for y in xs] for x in xs]

    a, b = (matrix(i) for i in range(2))
    for mat in (a, b):
        assert all(min(row) > 0 and sum(row) == 1 for row in mat)
        assert mat == [list(row) for row in zip(*mat)]
    assert a != b
    assert all(a[i][i] == b[i][i] for i in range(n))
    sign = [(-1)**x[0] for x in xs]
    for mat, expected in ((a, r), (b, 0)):
        assert all(sum(x*y for x, y in zip(row, sign)) == expected*sign[i]
                   for i, row in enumerate(mat))
    # Multiply entries directly, with no use of spectral multiplicities.
    def diag2(mat):
        return [sum(mat[i][j]*mat[j][i] for j in range(n)) for i in range(n)]
    da, db = map(diag2, (a, b))
    assert len(set(da)) == len(set(db)) == 1
    assert sum(da) - sum(db) == r**m * (1-F(1, q*q)) * (1-F(1, q))


if __name__ == "__main__":
    matrix_test()
    for m in (2, 4, 6, 8, 10, 12):
        power_test(m)
    print("MP303 exact matrix, shorter periods, separated heats and deletion control OK")
