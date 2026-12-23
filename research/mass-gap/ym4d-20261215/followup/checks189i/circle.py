"""Four angular coordinates on a Klein square. Finite controls for SG and EQ."""
import itertools

import numpy as np


def pairing(a, b):
    return np.einsum("ij,ji->", a, b)


q = 4
rows = np.array(list(itertools.product(range(q), repeat=4)))
x = 2 * np.pi / q * rows
n, d = rows.shape
permutation = np.arange(n).reshape((q,) * d)


def action(axes):
    return permutation[tuple(rows[:, axes].T)]


shift = np.array([action(np.arange(d) ^ i) for i in range(d)])
swap = action([0, 2, 1, 3])
chars = np.array([[(-1) ** (i & j).bit_count() for i in range(d)]
                  for j in range(d)])
beta = 0.93
edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
potential = sum(np.cos(x[:, u] - x[:, v]) for u, v in edges)
half = np.exp(0.21 * potential + 0.17 * np.cos(x).sum(axis=1))
angles = x[None, :, :] - x[:, None, :]
T = np.exp(beta * np.cos(angles).sum(axis=2)) * np.outer(half, half)
T /= np.linalg.eigvalsh(T)[-1]
deriv = beta * np.sin(angles).transpose(2, 0, 1) * T

# Pick a single nontrivial character, then reflect the actual vector.
P = sum(sign * np.eye(n)[p] for sign, p in zip(chars[1], shift)) / d
values, basis = np.linalg.eigh(P @ T @ P)
lam = values[-1]
f = basis[:, -1]
g = f[swap]
assert abs(f @ g) < 1e-12
assert max(np.linalg.norm(T @ u - lam * u) for u in [f, g]) < 1e-12
df = deriv[0] @ f / lam
dg = deriv[0] @ g / lam
wedge = f * dg - g * df
W = (wedge / np.max(abs(wedge)))[shift]
A = T @ (W[0, :, None] * deriv[0])
J = A - A.T
signals = np.array([f @ J[np.ix_(p, p)] @ g for p in shift])
amplitude = lam**2 * W[0] @ wedge
assert amplitude > 1e-6
assert np.max(abs(signals - amplitude * chars[3])) < 1e-13
assert abs(f @ J @ f) < 1e-14
print("equal eigenvalue, amplitude, spatial Fourier", lam, amplitude, chars @ signals)

# Lag-by-lag trace. Compare at the midpoint with pinned endpoint derivatives
# and at time zero with a conditional two-arm covariance.
j = 5
powers = [np.eye(n)]
for _ in range(2 * j):
    powers.append(powers[-1] @ T)
Z = np.trace(powers[2 * j])
C = np.zeros((2 * j, d))
for t in range(2, 2 * j - 1):
    B = powers[2 * j - t - 2] @ J @ powers[t - 2]
    for i, p in enumerate(shift):
        C[t, i] = -pairing(B, J[np.ix_(p, p)]) / Z

K = powers[j]
score = deriv @ powers[j - 1]
mixed = np.empty(d)
raw = np.empty(d)
uncentered = np.empty(d)
for i in range(d):
    joint = deriv[0] @ powers[j - 2] @ deriv[i].T
    endpoint = np.outer(W[0], W[i])
    uncentered[i] = 2 * np.sum(endpoint * K * joint) / Z
    mixed[i] = uncentered[i] - 2 * np.sum(endpoint * score[0] * score[i].T) / Z
    second = (deriv[0] * deriv[i] / T) @ powers[j - 1]
    covariance = K * second - score[0] * score[i]
    raw[i] = 2 * np.sum((W[0] * W[i])[:, None] * covariance) / Z

error = np.max(abs(mixed - C[j]))
wrong = np.max(abs(uncentered - C[j]))
assert error < 1e-13 and wrong > 1e-8
chat = C @ chars.T
shat = chat[2:2 * j:2].sum(axis=0)
rhat = chars @ raw
assert np.min(chat) >= -1e-13
assert np.min(shat - (j - 1) * chat[j]) >= -1e-13
assert np.min(rhat - shat) >= -1e-13
pair_weight = 2 * lam ** (2 * j - 4) * amplitude**2 / Z
assert chat[j, 3] / d >= pair_weight - 1e-14
print("midpoint, mixed error, uncentered error", C[j, 0], error, wrong)
print("alternating mode, equality pair", chat[j, 3] / d, pair_weight)
print("minimum variance slack", min(rhat - shat))
