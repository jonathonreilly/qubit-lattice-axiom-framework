"""Finite checks for EX195 on aggregated paths and based loops."""
import numpy as np


def mul(x, y):
    return np.r_[x[0]*y[0] - x[1:] @ y[1:],
                 x[0]*y[1:] + y[0]*x[1:] + np.cross(x[1:], y[1:])]


def inv(x):
    return x * [1., -1., -1., -1.]


def transport(u, x, y):
    return mul(mul(x, u), inv(y))


def normed(a):
    return a / np.linalg.norm(a)


def frame(a, b):
    i = normed(a[1:])
    k = normed(np.cross(a[1:], b[1:]))
    return np.column_stack((i, np.cross(k, i), k))


def theta(data):
    q, p, r, a, b = data
    u = transport(q, p, r)
    return np.r_[u[0], frame(a, b).T @ u[1:]]


def differential(data):
    out = np.empty((5, 3, 4))
    h = 1e-5
    for i in range(5):
        for k in range(3):
            step = np.eye(4)[k+1] * np.sin(h)
            step[0] = np.cos(h)
            plus, minus = data.copy(), data.copy()
            plus[i] = mul(step, data[i])
            minus[i] = mul(inv(step), data[i])
            out[i, k] = (theta(plus) - theta(minus)) / (2*h)
    return out


rng = np.random.default_rng(1951)
for _ in range(20):
    q, p, r, a, b, x, y, root, mode = map(normed, rng.normal(size=(9, 4)))
    data = np.array([q, p, r, a, b])
    changed = np.array([transport(q, x, y), transport(p, root, x),
                        transport(r, root, y), transport(a, root, root),
                        transport(b, root, root)])
    reference = theta(data)
    assert np.linalg.norm(theta(changed) - reference) < 1e-12
    assert np.linalg.norm(transport(*changed[:3]) - transport(q, p, r)) > 1e-5
    jac = differential(data)
    assert np.linalg.norm(jac[0] @ jac[0].T - np.eye(3)) < 1e-8
    free_sq = np.linalg.norm(jac[0] @ mode)**2
    assert abs(free_sq - (1 - (reference @ mode)**2)) < 1e-8
    d = np.linalg.norm(np.cross(a[1:], b[1:]))**2
    # Each path differentiates by an isometry. Normalized i and k cost
    # at most 1/sqrt(d) each per unit loop derivative, k cross i twice that.
    assert np.linalg.norm(jac[1:] @ mode)**2 <= (2 + 36/d)*free_sq + 1e-8

print("EX195 gauge changes, omitted frame, isometry and exterior derivatives passed")
