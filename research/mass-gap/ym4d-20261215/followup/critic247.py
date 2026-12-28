"""Finite diagnostics for CC247. Run python3 critic247.py with NumPy."""
from itertools import combinations, product
from math import exp, sqrt
import numpy as np


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-11, rtol=2e-11)


def relative_curl():
    # Direct incidence on a small box, including all plaquettes with
    # some active edge. Compare to the tensor Laplacian built separately.
    b = 3
    axes = range(4)
    slots = lambda i, j: range(b) if i == j else range(1, b)
    links = [(i, x) for i in axes for x in product(*(slots(i, j) for j in axes))]
    edges = dict(zip(links, range(len(links))))
    verts = {x: i for i, x in enumerate(product(range(1, b), repeat=4))}
    grad = np.zeros((len(edges), len(verts)))

    def move(x, i):
        return tuple(t + (i == j) for j, t in enumerate(x))

    for (i, x), e in edges.items():
        for y, sign in [(x, -1), (move(x, i), 1)]:
            if y in verts:
                grad[e, verts[y]] = sign
    rows = []
    for i, j in combinations(axes, 2):
        for x in product(*(range(b) if a in (i, j) else range(b + 1) for a in axes)):
            row = np.zeros(len(edges))
            for e, sign in [((i, x), 1), ((j, move(x, i)), 1),
                            ((i, move(x, j)), -1), ((j, x), -1)]:
                if e in edges:
                    row[edges[e]] = sign
            if np.any(row):
                rows.append(row)
    curl = np.array(rows)
    close(curl @ grad, 0)
    rank = 4 * b * (b - 1)**3 - (b - 1)**4
    assert np.linalg.matrix_rank(curl) == rank
    D = np.diff(np.eye(b + 1), axis=0)[:, 1:-1]
    hodge = np.zeros((len(edges), len(edges)))
    for i in axes:
        ids = [j for j, (l, _) in enumerate(links) if i == l]
        for j in axes:
            h = np.ones((1, 1))
            for k in axes:
                m = D @ D.T if k == i else D.T @ D
                h = np.kron(h, m if k == j else np.eye(len(m)))
            hodge[np.ix_(ids, ids)] += h
    close(curl.T @ curl + grad @ grad.T, hodge)
    assert np.linalg.eigvalsh(hodge)[0] >= 1 / b**2
    assert np.linalg.norm(curl.T @ curl - hodge) > 1


def double_integration():
    # Inhomogeneous compact Gaussian image plus a deterministic complement.
    # Three-point Gauss-Hermite integrates all degree-four terms exactly.
    rng = np.random.default_rng(723)
    U = np.linalg.qr(rng.normal(size=(9, 3)))[0]
    W = np.linalg.qr(rng.normal(size=(9, 4)))[0].T
    T = np.array([U.T @ (w[:, None] * U) for w in W])
    a = np.linalg.norm(W, axis=0).max()
    assert np.linalg.eigvalsh(sum(t @ t for t in T))[-1] <= a**2 + 1e-12
    offset = (np.eye(9) - U @ U.T) @ rng.normal(size=9)
    terms = np.zeros((4, 4, 5))
    quadrature = [(0, 2 / 3), (-sqrt(3), 1 / 6), (sqrt(3), 1 / 6)]
    for batch in product(quadrature, repeat=3):
        x = np.array([z for z, _ in batch])
        mass = np.prod([p for _, p in batch])
        F = U @ x + offset
        Z = np.array([(x @ t @ x - np.trace(t)) / 2 for t in T])
        for i, j in product(range(4), repeat=2):
            V = T[i] @ U.T @ (W[j] * F)
            d = x @ V - np.trace(T[i] @ T[j])
            terms[i, j] += mass * np.array(
                [Z[i] * Z[j], x @ V / 2, d**2, V @ V, V @ T[j] @ T[i] @ x])
    compact = W @ ((U @ U.T)**2) @ W.T / 2
    close(terms[:, :, 0], compact)
    close(terms[:, :, 1], compact)
    close(terms[:, :, 2], terms[:, :, 3] + terms[:, :, 4])
    assert np.linalg.norm(terms[:, :, 2] - terms[:, :, 3]) > 1e-4
    assert np.linalg.norm(terms[:, :, 0] - 2 * compact) > 1e-4


def angular():
    x = np.arange(2, 9, 2)
    c = np.array([4, -6, 4, -1])
    close([c @ (x**j) for j in range(4)], [1, 0, 0, 0])
    assert c @ x**4 != 0
    for n in (64, 128, 512):
        r = n**(-0.5)
        for s in np.linspace(r / 3, 1, 50):
            z = 1 - s
            def kernel(q):
                return 2*s*(1+np.cos(q))/((1+z)*(s*s+2*z*(1-np.cos(q))))
            drop = 1 - kernel(1/n) / kernel(0)
            assert 0 <= drop <= 11 / (n*r)**2


def controls():
    n = 100
    averages = np.ones((n, 2))
    averages[-1, 1] = 0
    W = np.linalg.qr(averages)[0]
    close(np.linalg.norm(W[-1]), 1)
    assert np.max(averages / np.linalg.norm(averages, axis=0)) < 0.11
    v = np.ones(n) / sqrt(n)
    extra = np.outer(v, v)
    close(np.trace(extra), 1)
    close(v @ extra @ v, 1)
    m = 4096
    outcomes = []
    sign = np.array([-1., 1.])
    for g in (1., 1/m, 0.):
        p = -np.expm1(-g/m) / 2
        transfer = np.array([[1-p, p], [p, 1-p]])
        after = np.linalg.matrix_power(transfer, m) @ sign
        outcomes.append(after @ after / 2)
        close(outcomes[-1], exp(-2*g))
    assert outcomes[0] < 0.2 < 0.999 < outcomes[1] < outcomes[2]
    A = np.diag([1e-3, 1.])
    assert np.linalg.det(A)**-1 > 900 * np.linalg.det(np.eye(2))**-1


if __name__ == "__main__":
    relative_curl()
    double_integration()
    angular()
    controls()
    print("CC247 finite diagnostics passed")
