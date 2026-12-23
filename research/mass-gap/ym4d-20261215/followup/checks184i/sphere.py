"""Independent Dirichlet form and transfer checks for SG and EC184i."""
from itertools import combinations, product

import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import roots_jacobi
from numpy.polynomial.chebyshev import chebvander, chebder


def energy_check():
    # Work with the original radial and angular energies, without supersolutions.
    z, mass = roots_jacobi(160, 0.5, 0.5)
    r2 = 1 - z*z
    b = chebvander(z, 15)
    db = b[:, :-1] @ chebder(np.eye(b.shape[1]), axis=0)
    min_gap, max_variance = 99.0, 0.0
    for h in [0, 0.03, 0.6, 1.5, 2.2, 4.8, 7.3]:
        w = mass * np.exp(h*z)
        w /= w.sum()
        spread = max(w @ r2 / 3, w @ (z - w @ z)**2)
        max_variance = max(max_variance, spread)
        def gram(mat, weight):
            return mat.T @ (weight[:, None] * mat)
        radial = eigvalsh(gram(db, w*r2), gram(b, w))[1]
        deriv = r2[:, None] * db - z[:, None] * b
        angular = eigvalsh(gram(deriv, w) + 2*gram(b, w), gram(b, w*r2))[0]
        min_gap = min(min_gap, radial, angular)
        print("field", h, "radial", radial, "angular", angular, "variance", spread)
    assert abs(min_gap-3) < 1e-9 and abs(max_variance-0.25) < 1e-11


def geometry():
    # Make the actual face and temporal incidences on a four-torus.
    for free_temporal in [True, False]:
        sites = list(product(range(4), repeat=4))
        links = [(x, a) for x in sites for a in range(4 if free_temporal else 3)]
        index = {edge: k for k, edge in enumerate(links)}
        def shift(x, a):
            return tuple((u + (i == a)) % 4 for i, u in enumerate(x))
        matrix = np.zeros((len(links), len(links)))
        for x in sites:
            for a, b in combinations(range(4), 2):
                edges = [(x, a), (x, b), (shift(x, a), b), (shift(x, b), a)]
                ids = [index[e] for e in edges if e in index]
                for i, j in combinations(ids, 2):
                    matrix[i, j] += 1
                    matrix[j, i] += 1
        assert np.all(matrix.sum(1) == (18 if free_temporal else 14))
        if not free_temporal:
            beta = 0.24
            alpha = np.arccosh(np.sqrt(12)/(2*beta) - 6)
            time = np.array([x[-1] for x, a in links])
            weight = np.exp(alpha * time)
            ratio = (beta / np.sqrt(12)) * (matrix @ weight) / weight
            error = np.max(abs(ratio[(time == 1) | (time == 2)] - 1))
            assert error < 1e-12
            print("axial interior residual", error, "rate at beta 0.24", alpha)
        else:
            excess = 0.24 * matrix.sum(1).max() / np.sqrt(12) - 1
            assert excess > 0.1
            print("full influence excess at 0.24", excess)


def finite_strip():
    # A binary reversible chain is a diagnostic for the entropy accounting.
    t = np.array([[0.96, 0.24], [0.24, 0.79]])
    def kernel(h):
        return np.linalg.matrix_power(t, h)
    def entropy(p, q):
        return np.sum(p * np.log(p / q))
    err = 0.0
    bad = 0.0
    for i, other in [(4, 6), (6, 4), (5, 7), (7, 5)]:
        change, ref = kernel(i)*kernel(other), kernel(i)**2
        change /= change.sum()
        ref /= ref.sum()
        full = entropy(change, ref)
        terminal = entropy(change.sum(0), ref.sum(0))
        for h in range(1, i):
            bridge = np.einsum("xu,uz->xzu", kernel(h), kernel(i-h))/kernel(i)[:, :, None]
            channel = bridge[:, :, :, None]*bridge[:, :, None, :]
            q = change[:, :, None, None]*channel
            p = ref[:, :, None, None]*channel
            qy, py = q.sum(0), p.sum(0)
            cond = np.sum((q/qy)*np.log((q/qy)/(p/py)), axis=0)
            erased = (qy*cond).sum()
            err = max(err, abs(full - entropy(qy, py) - erased))
            bad = max(bad, abs(erased - (py*cond).sum()))
            assert -1e-13 <= erased <= full-terminal+1e-13
    assert err < 1e-12 and bad > 1e-7
    print("entropy ledger residual", err, "wrong averaging law", bad)


if __name__ == "__main__":
    energy_check()
    geometry()
    finite_strip()
