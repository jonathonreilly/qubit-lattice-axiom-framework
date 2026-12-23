"""Gram and trace tests of SL187i with a symmetric two-bit row."""
from itertools import product

import numpy as np


def sums(k):
    grid = np.arange(len(k))
    x, z = grid[:, None], grid[None, :]
    diagonal = np.outer(k.diagonal(), k.diagonal())
    weighted = np.zeros((2, 2))
    joint = np.zeros_like(weighted)
    full = 0.
    for a, b in product(range(4), repeat=2):
        minor = k * k[x ^ a, z ^ b] - k[x ^ a, z] * k[x, z ^ b]
        # For each old pair enumerate all replacements, using bit masks.
        full += np.sum(minor**2)
        if a in (1, 2) and b in (1, 2):
            weighted[a-1, b-1] = np.sum(minor**2 / diagonal)
            joint[a-1, b-1] = np.sum(minor**2 / k**2)
    return full, weighted, joint


def features(k):
    h = np.linalg.cholesky(k)
    grams = []
    for bit in (1, 2):
        other = h[np.arange(4) ^ bit]
        pairs = [(h[:, i]*other[:, j] - h[:, j]*other[:, i])
                 for i in range(4) for j in range(i+1, 4)]
        w = np.stack(pairs, axis=1) / np.sqrt(k.diagonal())[:, None]
        grams.append(w.T @ w)
    return np.array([[np.vdot(a, b) for b in grams] for a in grams])


def run():
    # Invariant on interchanging the two coordinates, strictly diagonally dominant.
    t = np.array([[1., .1, .1, .05], [.1, 1., .001, .4],
                  [.1, .001, 1., .4], [.05, .4, .4, 1.]])
    t /= np.linalg.eigvalsh(t)[-1]
    _, good, bad = sums(t)
    print("two weights, off/diagonal", good[0, 1]/good[0, 0], bad[0, 1]/bad[0, 0])
    assert np.linalg.eigvalsh(good)[0] > 0 and np.linalg.eigvalsh(bad)[0] < 0
    errors = []
    spectrum = np.linalg.eigvalsh(t)
    for step in (1, 2, 3, 5, 8):
        k = np.linalg.matrix_power(t, step)
        full, weighted, _ = sums(k)
        lam = spectrum**(2*step)
        answer = 4 * np.triu(np.outer(lam, lam), k=1).sum()
        errors.extend([abs(full/answer-1),
                       np.linalg.norm(weighted - features(k))/np.linalg.norm(weighted)])
        assert weighted[0, 0] >= weighted[0, 1] and full >= 4*lam[-2]*(1-1e-11)
    print("max relative error", max(errors))
    assert max(errors) < 1e-11


if __name__ == "__main__":
    run()
