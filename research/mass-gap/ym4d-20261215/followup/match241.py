"""SM241. Exact finite controls on one open 4-cube and on hidden labels."""
from fractions import Fraction as F
from itertools import combinations, product


def transpose(matrix):
    return list(map(list, zip(*matrix)))


def multiply(left, right):
    columns = transpose(right)
    return [[sum(a*b for a, b in zip(row, col)) for col in columns]
            for row in left]


def inverse(matrix):
    k = len(matrix)
    rows = [[F(x) for x in row]+[F(i == j) for j in range(k)]
            for i, row in enumerate(matrix)]
    for j in range(k):
        pivot = next(i for i in range(j, k) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        rows[j] = [x/rows[j][j] for x in rows[j]]
        for i in range(k):
            if i != j:
                rows[i] = [x-rows[i][j]*y for x, y in zip(rows[i], rows[j])]
    return [row[k:] for row in rows]


def gaussian():
    axes = [1, 2, 4, 8]
    edges = [(x, a) for x in range(16) for a in axes if not (x & a)]
    faces = [(x, a, b) for x in range(16)
             for a, b in combinations(axes, 2) if not (x & (a | b))]
    roots = [0, 4, 8, 12]
    # Three edges per packed square, followed by three connectors.
    tree = {(x+d, a) for x in roots for d, a in [(0, 1), (0, 2), (1, 2)]}
    tree.update([(0, 4), (0, 8), (4, 8)])
    free = [e for e in edges if e not in tree]
    assert len(free) == 17
    curl = []
    for x, a, b in faces:
        terms = {(x, a): 1, (x+a, b): 1, (x+b, a): -1, (x, b): -1}
        curl.append([terms.get(e, 0) for e in free])
    covariance = inverse(multiply(transpose(curl), curl))
    proj = multiply(multiply(curl, covariance), transpose(curl))
    assert multiply(proj, proj) == proj
    packed = [faces.index((x, 1, 2)) for x in roots]
    # The variance is also rank/number of faces by cube symmetry.
    var = F(len(free), len(faces))
    assert all(proj[i][i] == var for i in range(len(faces)))
    for x, i in zip(roots, packed):
        assert curl[i][free.index((x+2, 1))] == -1
        assert sum(abs(v) for v in curl[i]) == 1
    # Test Gaussian relative entropy for a shift in the first curl.
    shift = proj[packed[0]]
    joint = sum(x*x for x in shift)/2
    marginal = sum(shift[i]**2 for i in packed)/(2*var)
    assert marginal <= joint/var
    # Using four copies of the SAME face breaks the disjoint estimate.
    assert 4*shift[packed[0]]**2/(2*var) > joint/var
    assert shift[packed[1]] != 0


def rare():
    for r, u in product([F(1, 2), F(1, 10**16)], [F(1), F(1, 17), F(1, 10**6)]):
        # Record 0 means erased. Records 1, 2 name the two frozen values.
        laws = [[1-u, u, 0], [1-u, 0, u]]
        weights = [1-r, r]
        mass = [sum(a*b for a, b in zip(weights, col)) for col in transpose(laws)]
        diff = [a-b for a, b in zip(*laws)]
        tv = sum(map(abs, diff))/2
        # Conditional variance is rank one on centered records.
        corr2 = r*(1-r)*sum(d*d/p for d, p in zip(diff, mass) if p)
        assert corr2 == u == tv
        if u == 1:
            assert corr2 == 1 and corr2 > r*(1-r)


def signs():
    m = 64
    # Eigenvalues of the product transfer on sign monomials at lag m.
    for sizes in [[1], [1, 2, 4, 8, 16]]:
        prev = None
        for k in sizes:
            eigen = [F(1)]
            for i in range(1, k+1):
                lam = F(m*i, m*i+1)
                eigen += [v*lam for v in eigen]
            assert eigen.count(1) == 1
            edge = max(eigen[1:])**m
            assert edge == F(m*k, m*k+1)**m < 1
            if k == 1:
                assert edge < F(1, 2)
            if prev is not None:
                assert edge > prev
            prev = edge
        if len(sizes) > 1:
            assert prev > F(9, 10)


if __name__ == '__main__':
    gaussian()
    rare()
    signs()
    print('SM241 exact controls passed')
