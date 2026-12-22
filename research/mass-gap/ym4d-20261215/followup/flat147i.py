"""Independent matrix calculations for FT147i at small sizes, no Monte Carlo."""

from itertools import combinations, product
from math import log, prod

import numpy as np


def curl(n, theta, root=None):
    vertices = list(product(*(range(t) for t in n)))
    directions = range(4)
    edges = []
    for x in vertices:
        for i in directions:
            tree = x[i] < n[i] - 1 and not any(x[i + 1:])
            wrap = x[i] == n[i] - 1 and sum(x) == n[i] - 1
            if tree or (wrap and (root is None or i == root)):
                continue
            edges.append((x, i))
    columns = {edge: j for j, edge in enumerate(edges)}
    faces = [(x, i, j) for x in vertices for i, j in combinations(directions, 2)]
    mat = np.zeros((len(faces), len(edges)), dtype=complex if root is not None else float)
    source = np.zeros(len(faces))
    for row, (x, i, j) in enumerate(faces):
        if x[i] == n[i] - 1 and x[j] == n[j] - 1:
            source[row] = i + 2 * j
        for k, l, sign in ((i, j, 1), (j, i, -1)):
            y = list(x)
            y[k] = (y[k] + 1) % n[k]
            factor = np.exp(1j * theta[k]) if root is not None and y[k] == 0 else 1
            forward = (tuple(y), l)
            backward = (x, l)
            if forward in columns:
                mat[row, columns[forward]] += sign * factor
            if backward in columns:
                mat[row, columns[backward]] -= sign
    return mat, source


def lap(n, theta):
    return sum(log(4 * sum(np.sin((2 * np.pi * x + t) / (2 * l)) ** 2
                           for x, t, l in zip(k, theta, n)))
               for k in product(*(range(l) for l in n)) if any(k) or any(theta))


def bareiss(gram):
    # Integer elimination on the small real slice. Positive leading minors.
    rows = gram.astype(int).tolist()
    old = 1
    for i in range(len(rows) - 1):
        pivot = rows[i][i]
        assert pivot > 0
        for j in range(i + 1, len(rows)):
            for k in range(i + 1, len(rows)):
                value = rows[j][k] * pivot - rows[j][i] * rows[i][k]
                rows[j][k], rem = divmod(value, old)
                assert rem == 0
        old = pivot
    return rows[-1][-1]


def test(n, theta, root):
    w = prod(n)
    a, b = curl(n, theta, root)
    gram = a.conj().T @ a
    factor = np.linalg.cholesky(gram)
    assert np.max(abs(factor @ factor.conj().T - gram)) < 1e-9
    logdet = 2 * np.log(factor.diagonal().real).sum()
    expected = lap(n, theta)
    if root is None:
        assert a.shape[1] == 3 * w - 3
        if w == 16:
            exact_det = bareiss(gram)
            scalar = prod((4 * j) ** count for j, count in
                          enumerate((0, 4, 6, 4, 1)) if j)
            assert exact_det * w == scalar ** 2
            print("integer determinant", exact_det)
        expected -= log(w) / 2
        residual = b - a @ np.linalg.solve(gram, a.T @ b)
        exact = sum(w * ((i + 2 * j) / (n[i] * n[j])) ** 2
                    for i, j in combinations(range(4), 2))
        assert abs(residual @ residual - exact) < 1e-8
        # Factor the untwisted scalar product in one direction.
        u = n[0]
        roots = 2 * log(u)
        for k in product(*(range(l) for l in n[1:])):
            if any(k):
                omega = 2 * np.arcsinh(np.sqrt(sum(np.sin(np.pi * x / l) ** 2
                                                    for x, l in zip(k, n[1:]))))
                roots += u * omega + 2 * np.log1p(-np.exp(-u * omega))
        assert abs(lap(n, theta) - roots) < 1e-9
    else:
        assert a.shape[1] == 3 * w
        expected += log(abs(np.exp(1j * theta[root]) - 1))
        wrong = expected - log(abs(np.exp(1j * theta[root]) - 1))
        assert abs(logdet / 2 - wrong) > 1e-3
    return abs(logdet / 2 - expected)


if __name__ == "__main__":
    for lengths in ((2, 2, 2, 2), (3, 2, 4, 3), (4, 4, 4, 4)):
        errors = [test(lengths, (0.,) * 4, None)]
        for twist, axis in (((0.2, -0.5, 1.7, 0.), 2),
                            ((-2.8, 0.3, -2., 0.04), 0),
                            ((0., 0., 0., 0.14), 3)):
            errors.append(test(lengths, twist, axis))
        assert max(errors) < 1e-7
        print(lengths, "log Jacobian errors", errors)
