"""Finite local controls for OP169i. The finite group has no HL continuation."""
from itertools import product

import numpy as np


def multiply(a, b):
    return np.r_[a[0]*b[0] - a[1:] @ b[1:],
                 a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])]


def corner():
    group = np.vstack([np.eye(4), -np.eye(4)])
    table = np.array([[(group @ multiply(u, v)).argmax() for v in group] for u in group])
    inv = (table == 0).argmax(axis=1)
    mul = lambda a, b: table[a, b]
    one, two = np.indices((8, 8)).reshape(2, -1)
    pairs = np.column_stack([one, two])
    orders = np.arange(len(one))
    beta = 1.43

    def through(transport):
        paths = mul(mul(one, transport), inv[two])
        return np.exp(beta * (group[paths] @ group.T))

    # A common integrated link or separate normalized links.
    x, y = through(2), through(3)
    shared = x @ y.T / len(group)
    separate = np.outer(x.mean(axis=1), y.mean(axis=1))
    centered = shared - shared.mean()
    assert abs(centered).max() > .1 and np.ptp(separate) < 1e-12
    # Keeping the same transports across copies but averaging before the
    # coincidence test erases all variation of that test.
    mixture = sum((through(i) @ through(j).T / 8)**2 for i, j in product(range(8), repeat=2))
    assert np.ptp(mixture) < 1e-10 and np.ptp(shared**2) > .1
    print("fixed vs mixed range", float(np.ptp(shared**2)), float(np.ptp(mixture/64)))

    # Axial holonomies X^-1 Y. Verify against the full four-link trace.
    hol = mul(inv[pairs[:, None, :]], pairs[None, :, :])
    index = 8*hol[:, :, 0] + hol[:, :, 1]
    hidden = np.bincount(index.ravel(), weights=shared.ravel(), minlength=64)/64
    gauge = group[mul(mul(one, 3), inv[two])]
    compare = np.exp(beta * gauge @ group.T) @ np.exp(beta * (group @ group[2])) / 8
    assert np.allclose(hidden, compare)
    path_kernel = np.exp(beta * (group[pairs].reshape(64, -1) @ group[pairs].reshape(64, -1).T))
    g = path_kernel @ hidden / 64
    full = g[index]
    for u, v in [(11, 23), (5, 47), (17, 33)]:
        phases = mul(mul(mul(pairs[u], inv[pairs[:, None]]), pairs[None, :]), inv[pairs[v]])
        raw = (shared * np.exp(beta*group[phases, 0].sum(axis=2))).mean()
        assert abs(raw-full[u, v]) < 1e-11
    assert np.linalg.norm(g - g.mean()) > .001
    top = np.linalg.svd(full/64, compute_uv=False)[0]
    assert abs(top-g.mean()) < 1e-10

    # Mixture choices conditionally on actual links.
    left = 1+.6*np.cos(orders)
    right = 1+.7*np.sin(3*orders)
    left /= left.mean()
    right /= right.mean()
    alpha = .25
    ratio = g.mean()/np.sqrt((g*g).mean())
    weight = np.outer(left, right)
    actual = np.linalg.svd(np.sqrt(weight)*full/64, compute_uv=False)[0]**2
    bound = np.mean(weight*full**2*(1-(1-ratio**2)*alpha**2/weight))
    total = np.mean(weight*full**2)
    assert actual <= bound < total
    print("axial squared ratios", float(actual/total), float(bound/total))

    # Gaussian features evaluated at a finite list of real marks.
    rng = np.random.default_rng(707)
    marks = rng.normal(size=(21, 8))
    feature = np.exp(np.sqrt(beta)*marks @ group[pairs].reshape(64, -1).T - 2*beta)
    ampl = feature @ shared @ feature.T
    lost = feature @ separate @ feature.T
    frac = lambda a: np.linalg.svd(a, compute_uv=False)[0]**2 / np.sum(a**2)
    assert frac(ampl) < .99999 and abs(frac(lost)-1) < 1e-12
    print("marked squared ratios", float(frac(ampl)), float(frac(lost)))


if __name__ == "__main__":
    corner()
