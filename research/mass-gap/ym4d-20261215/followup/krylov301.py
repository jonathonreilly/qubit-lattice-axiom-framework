"""BK301. Exact rational controls, Python 3 standard library only."""
from fractions import Fraction as Q
from itertools import product


def chebyshev_even(x, d):
    """U_{2d}(sqrt(x)) by pairing the two ordinary recurrences."""
    a, b = Q(1), 4*x - 1
    for _ in range(d):
        a, b = b, (4*x - 2)*b - a
    return a


def polynomial_tests():
    count = 0
    for B, d in product((2, 4, 10), (0, 1, 2, 4, 8)):
        for i in range(101):
            y = Q(i, 100)
            x = y**B
            U = chebyshev_even(x, d)
            assert (1-x)*U*U <= 1
            assert B*(1-y)*x*x*U*U <= 1
            count += 1
        # Removing the prefactor x in (2) breaks the B improvement.
        assert B*chebyshev_even(Q(0), d)**2 > 1
        for x in (Q(1), Q(101, 100), Q(2), Q(13, 4)):
            assert x*chebyshev_even(x, d) >= 2*d+1
    print("polynomial grid", count, "plus growth and omitted-factor controls")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def determinant(A):
    if not A:
        return Q(1)
    return sum((-1)**i * v * determinant([row[:i]+row[i+1:] for row in A[1:]])
               for i, v in enumerate(A[0]))


def finite_transfer():
    eig = (Q(1), Q(3, 4), Q(1, 2))
    basis = ((1, 1, 1), (-1, 0, 1), (1, -2, 1))

    def entry(k, x, y):
        return sum(t**k * u[x]*u[y]/dot(u, u) for t, u in zip(eig, basis))

    assert min(entry(1, i, j) for i, j in product(range(3), repeat=2)) > 0
    B = 2
    diag = [entry(B, i, i) for i in range(3)]
    Z = sum(diag)
    assert Z == sum(t**B for t in eig)
    for t, u in zip(eig, basis):
        mean_squared = Q(0)
        mean = [Q(0)]*3
        for i, mass in enumerate(diag):
            v = [entry(1, i, j) for j in range(3)]
            assert dot(v, v) == mass
            err = [Z*dot(v, u)*vj/(mass*t**B)-uj for vj, uj in zip(v, u)]
            mean_squared += (mass/Z)*dot(err, err)/dot(u, u)
            mean = [a+(mass/Z)*b for a, b in zip(mean, err)]
        assert mean == [0, 0, 0]
        assert mean_squared == Z/t**B-1

    # On an outer pin the three columns recover the three exact levels.
    # On the middle pin the whole antisymmetric direction is missed.
    for i, levels in ((0, eig), (1, (eig[0], eig[2]))):
        indices = range(len(levels))
        G = [[entry(B*(1+j+k), i, i) for j in indices] for k in indices]
        D = [[entry(B*(1+j+k)+1, i, i) for j in indices] for k in indices]
        assert determinant(G) > 0
        for t in levels:
            assert determinant([[D[j][k]-t*G[j][k] for k in indices]
                                for j in indices]) == 0
        if i == 1:
            for k in range(1, 17):
                assert dot([entry(k, i, j) for j in range(3)], basis[1]) == 0
            assert levels[1] < eig[1]
    print("three-state column moments, two exact pencils and missing direction")


def heavy_pair():
    for K in (5, 10, 20, 100, 300):
        n, kappa = K**3, Q(1, K**4)
        a = Q(1, K)
        b = (1-2*a)/(n-2)
        assert 2*a+(n-2)*b == 1
        lo, hi = (1-kappa)*a, a+2*kappa
        true_lower, missed_upper = lo/hi, (b+2*kappa)/lo
        assert true_lower > Q(9, 10) and missed_upper < Q(1, 10)
        assert true_lower - missed_upper > Q(4, 5)
        # In a diagonally similar basis the two aggregate levels are
        # eigenvalues of this rational matrix.  Both light and heavy
        # coordinates are needed to distinguish its Perron line.
        M = [[lo+2*kappa*a, kappa*(n-2)*b],
             [2*kappa*a, (1-kappa)*b+kappa*(n-2)*b]]
        assert M[0][1] > 0 and M[1][0] > 0
        shifted = [[M[i][j] - (lo if i == j else 0) for j in range(2)]
                   for i in range(2)]
        assert determinant(shifted) < 0  # aggregate levels straddle lo
        if K >= 20:
            r = 3
            assert (1-2*a)**r >= 1-2*r*a
    print("two equal heavy atoms, aggregate levels and clipped failure")


if __name__ == "__main__":
    polynomial_tests()
    finite_transfer()
    heavy_pair()
