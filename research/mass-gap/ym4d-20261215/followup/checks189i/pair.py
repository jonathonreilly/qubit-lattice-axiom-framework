"""Finite paired projections in a spin chain and a Gaussian spatial control."""
import itertools

import numpy as np


d = 4
spins = np.array(list(itertools.product([-1, 1], repeat=d)))
n = len(spins)
half = np.exp(0.15 * (spins * np.roll(spins, 1, axis=1)).sum(axis=1))
T = np.outer(half, half) * np.exp(0.37 * spins @ spins.T)
vals, vecs = np.linalg.eigh(T)
top = abs(vecs[:, -1])
pi = top**2
P = T / vals[-1] * top[None, :] / top[:, None]
weight = (pi[:, None] * (P @ P)).ravel()
gap = np.diag(pi) @ (np.eye(n) - P @ P)
left, right = np.indices((n, n)).reshape(2, -1)
code = 2 * (spins[left] > 0) + (spins[right] > 0)
L = (np.eye(n)[right] - np.eye(n)[left]) / np.sqrt(2)


def predict(labels, y):
    mass = np.bincount(labels, weights=weight)
    amounts = np.stack([np.bincount(labels, weights=weight * col) for col in y.T], axis=1)
    return amounts[labels] / mass[labels, None]


def exchange(y):
    return y.reshape(n, n, -1).swapaxes(0, 1).reshape(n * n, -1)


tests = []
errors = []
probe = spins[:, 0] + 0.83 * spins[:, 1] * spins[:, 2] - 0.7 * spins[:, 3]
for order in itertools.permutations(range(d)):
    labels = np.zeros(n * n, dtype=int)
    proj = np.zeros_like(L)
    resolution = np.zeros_like(gap)
    for i in order:
        before = labels
        labels = 4 * labels + code[:, i]
        after = predict(labels, L)
        D = after - proj
        proj = after
        resolution += D.T @ (weight[:, None] * D)
        errors.extend([np.max(abs(exchange(D) + D)), np.max(abs(predict(before, D)))])
        if i == 0:
            tests.append(D @ probe)
    errors.append(np.max(abs(gap - resolution)))
assert max(errors) < 1e-12
wrong = predict((spins[left, 0] > 0).astype(int), L)
bad = np.max(abs(exchange(wrong) + wrong))
assert bad > 1e-2
print("orders, maximum error, one-sided defect", len(tests), max(errors), bad)

normal = np.sqrt(np.mean(np.array(tests)**2 @ weight))
F = np.mean(tests, axis=0) / normal
v = ((P @ P) * F.reshape(n, n)).sum(axis=1)
adjoint = L.T @ (weight * F) / pi
assert np.max(abs(adjoint + np.sqrt(2) * v)) < 1e-12
translations = []
for i in range(d):
    perm = np.roll((spins > 0).astype(int), i, axis=1) @ 2**np.arange(d - 1, -1, -1)
    translations.append(F.reshape(n, n)[np.ix_(perm, perm)].ravel())
G = np.array(translations)
peak = np.linalg.eigvalsh((G * weight) @ G.T)[-1]
assert 0.01 < peak <= 1 + 1e-12
J = (P @ P) * F.reshape(n, n)
for t in [2, 3, 6, 11]:
    M = np.linalg.matrix_power(P, t - 2)
    direct = -pi @ J @ M @ J @ np.ones(n)
    reflected = (pi * v) @ M @ v
    assert abs(direct - reflected) < 1e-13
print("spatial majorant peak, lag 11", peak, direct)

# Evaluate the Gaussian conditional covariance by regression, then compare
# with restricting the precision first. Include the zero Fourier mode.
side = 5
sites = np.indices((side,) * 3).reshape(3, -1).T
lap = 4 * (np.sin(np.pi * sites / side)**2).sum(axis=1)
r = np.exp(-np.arccosh(1 + lap / 2))
phase = np.exp(2j * np.pi / side * (sites @ sites.T))
R = ((phase * r) @ phase.conj().T / len(sites)).real
Q = ((phase / r) @ phase.conj().T / len(sites)).real
rng = np.random.default_rng(189)
bounds = []
for count in [1, 10, 50, 85, 124]:
    perm = rng.permutation(np.arange(1, len(sites)))
    old = perm[:count]
    new = np.r_[0, perm[count:]]
    block = R[np.ix_(new, old)]
    residual = R[np.ix_(new, new)] - block @ np.linalg.solve(R[np.ix_(old, old)], block.T)
    correct = np.linalg.inv(Q[np.ix_(new, new)])
    assert np.max(abs(residual - correct)) < 1e-12
    assert np.min(residual) >= -1e-13 and np.min(np.diag(residual)) >= 1 / 8
    assert np.max(residual.sum(axis=1)) <= 1 + 1e-13
    bounds.append(residual[0].sum())
assert max(bounds) - min(bounds) > 0.1
print("undisclosed covariance row sums", np.array(bounds))
