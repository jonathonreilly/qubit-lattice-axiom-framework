"""Direct finite ring tests for IC94, HC94 and FP94, including adverse controls."""
from itertools import product

import numpy as np


def entropy(p, axes):
    q = p.sum(axis=tuple(i for i in range(p.ndim) if i not in axes))
    q = q[q > 0]
    return -(q @ np.log(q))


def information(p, x, y, z=()):
    return (entropy(p, x + z) + entropy(p, y + z)
            - entropy(p, z) - entropy(p, x + y + z))


def divergence(p, q):
    return (p * np.log(p / q)).sum()


def display(n, error):
    return (1 - error) * np.eye(n) + error * np.ones((n, n)) / n


def run(matrix, d):
    eigenvalues = np.linalg.eigvalsh(matrix)
    assert min(eigenvalues) > 0
    T = matrix / max(eigenvalues)
    length = 4 * d
    powers = [np.linalg.matrix_power(T, j) for j in range(6 * d + 1)]
    G = np.log(np.trace(powers, axis1=1, axis2=2))
    q = np.zeros(length)
    for j in range(2, length):
        p = np.einsum('xa,ay,yx->xay', T, powers[j - 1], powers[length - j])
        q[j] = information(p / p.sum(), (1,), (2,), (0,))
    assert max(np.diff(q[2:])) < 1e-12
    for m in range(2, length - 1):
        assert q[m + 1:].sum() <= G[m] - G[length] + 1e-12

    # The hidden sign on row zero is uniform. A transported sign at a
    # neighbor depends on the endpoint pair and that sign. The untransported
    # independent neighbor sign is omitted from all entropy calculations.
    ring = np.einsum('xa,ay,yw,wc,cx->xaywc', T, powers[d - 1], powers[2*d],
                     powers[d - 1], T)
    ring /= ring.sum()
    flip = np.array([[.1, .61, .39], [.61, .37, .13], [.39, .13, .20]])
    b = np.stack([1 - flip, flip], axis=2)
    signs = np.stack([b, b[:, :, ::-1]], axis=1)
    raw = .5 * np.einsum('xaywc,xsab,xscj->xsabywcj', ring, signs, signs)
    assert abs(raw.sum() - 1) < 1e-13
    X, A, R, C, U = (0, 1), (2, 3), (4, 5), (6, 7), (8,)
    clean = information(raw, X, R)
    assert G[length] <= clean + 1e-12 <= 2*G[d] - G[length] + 2e-12
    errors = [abs(information(raw, X, R, A) - q[d + 1])]
    signed, losses, costs, broken = [], [], [], []
    for eps in (0, .002, .01, .05, .19, .4, .7, .95, 1):
        # Nested channels on six states, with a simultaneous sign and label read.
        channel = display(6, eps).reshape(3, 2, 6)
        p = np.einsum('xsabywcj,xsu->xsabywcju', raw, channel)
        D = information(p, A, C, U) - information(p, A, C, U + R)
        H = information(p, X, R, U)
        cost = information(p, X, R, A + U)
        errors.extend([abs(D-H-q[-1]+2*cost), abs(cost + information(p, U, R, A)
                                                   - q[d+1]),
                       abs(information(p, A, R, U) - H - q[d] + cost)])
        broken.append([abs(D-H+2*cost), abs(D-H-q[-1]+cost),
                       abs(D-H-q[-1]-2*cost)])
        signed.append(D)
        losses.append(H)
        costs.append(cost)
    assert min(np.diff(costs)) >= -1e-12 and min(np.diff(losses)) >= -1e-12
    assert sum(abs(np.diff(np.subtract(signed, losses)))) <= 2*q[d+1] + 1e-12

    K = powers[d]
    long = np.einsum('ab,bc,cd,da->abcd', K, K, K, K)
    short = K**2
    long /= long.sum()
    short /= short.sum()
    pressure = 2*G[2*d]-G[length]
    missing = abs(divergence(long, np.einsum('ab,cd->abcd', K**2, K**2))
                  - pressure)
    pair_gap = []
    for eps in (0, .04, .25, .6, 1):
        k = display(3, eps)
        u = np.einsum('abcd,ai,bj,ck,dl->ijkl', long, k, k, k, k)
        p = k.T @ short @ k
        L = divergence(u, np.einsum('ij,kl->ijkl', p, p))
        M = information(u, (0, 1), (2, 3))
        pair_gap.append(L-M)
        errors.append(abs(L-M-2*divergence(u.sum(axis=(2, 3)), p)))
        assert L-M <= 2*(G[2*d]+G[6*d]-2*G[length]) + 1e-12
        r = short @ k
        plus = np.einsum('ab,cd->abcd', r, r)
        minus = np.einsum('cb,ad->abcd', r, r)
        F = -np.log(np.sqrt(plus * minus).sum())
        assert F <= 2*information(r, (0,), (1,)) + 1e-12
        if eps == 0:
            errors.extend([abs(F-pressure), abs(L-pressure)])
    assert max(np.diff(pair_gap)) < 1e-12
    return [max(errors), *np.max(broken, axis=0), missing]


if __name__ == '__main__':
    matrices = [np.array([[1., .025, .008], [.025, .986, .033], [.008, .033, .991]]),
                np.array([[.79, .27, .13], [.27, .99, .04], [.13, .04, .91]])]
    runs = [run(T, d) for T, d in product(matrices, (4, 5, 8, 13))]
    err, omit, single, wrong, scale = np.max(runs, axis=0)
    assert err < 1e-11 and min(omit, single, wrong, scale) > 1e-6
    print("rings", len(runs), "signed displays", 9*len(runs),
          "pressure displays", 5*len(runs))
    print("all identities within 1e-11, cut and variation bounds passed")
    print("maximum discrepancies under omitted return, one cost, sign, normalization")
    print(*(f"{x:.7g}" for x in (omit, single, wrong, scale)))
