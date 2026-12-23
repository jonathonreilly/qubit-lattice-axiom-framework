"""Spatial localization tests for LB187i, in finite massive Gaussian fields."""
import itertools

import numpy as np


def partition(length, radius):
    index = np.arange(length)[:, None] - np.arange(0, length, radius)
    x = (index+length//2) % length - length//2
    return np.where(abs(x) <= 2*radius, (1+np.cos(np.pi*x/(2*radius)))/4, 0.)


def local_trace():
    length = 16
    grid = np.arange(length)
    m = partition(length, 2)
    gram = m @ m.T
    mass = 3/8
    assert np.allclose(m.sum(axis=1), 1) and np.allclose(np.diag(gram), mass)
    diff = -.5*np.sum((m[:, None, :]-m[None, :, :])**2, axis=-1)
    assert np.allclose(diff, gram-mass)
    x = np.roll(np.eye(length), 1, axis=1)
    precision = 2.05*np.eye(length)-x-x.T
    # A nonlocal, nonsymmetric linear field with large skew component.
    v = (np.cos(grid[:, None] + grid[None, :]**2) + 3*(x-x.T))/length
    lower = np.linalg.cholesky(precision).T
    inv = np.linalg.inv(lower)

    def direct(w):
        # Variance of the centered quadratic form by diagonalization.
        b = lower @ w @ inv
        return .5*np.sum(np.linalg.eigvalsh(b+b.T)**2)

    cost = sum(direct(diagonal[:, None]*v) for diagonal in m.T) - mass*direct(v)
    v_cov = v @ np.linalg.inv(precision) @ v.T
    action = np.sum(precision*v_cov*diff)
    trace = np.sum(v*v.T*diff)
    wrong = np.sum(v*v*diff)
    print("mask residual", abs(cost-action-trace), "unsigned error", abs(cost-action-wrong))
    assert abs(cost-action-trace) < 1e-12 and abs(cost-action-wrong) > .01


def contacts():
    s, j = 8, 6
    # Periodic 3-space. Compute the remote response in two ways.
    k = np.arange(s)*np.pi*2/s
    grid = np.array(list(itertools.product(range(s), repeat=3)))
    edges = abs(grid[:, None, :]-grid[None, :, :])
    laplace = 6*np.eye(s**3) - (np.minimum(edges, s-edges).sum(axis=2) == 1)
    p = 2.08*np.eye(s**3) + laplace
    inv = np.linalg.inv(p)
    total = inv
    for _ in range(2, j):
        inv = np.linalg.inv(p-inv)
        total = total @ inv
    freq = 2 - 2*np.cos(k)
    omega = freq[:, None, None]+freq[None, :, None]+freq[None, None, :]
    gamma = np.arccosh(1 + (.08+omega)/2)
    direct = np.fft.ifftn(np.sinh(gamma)/np.sinh(j*gamma)).real.ravel()
    assert np.max(abs(direct-total[0])) < 1e-13
    # Exact one-site conditional variance and the trace contact lower.
    single = direct[0]**2/p[0, 0]
    base = np.ones(len(grid))
    cost = p.trace()
    bound = (base @ total @ base / len(grid))**2 / (cost*len(grid))
    assert single > bound > 0
    # Compare full height and narrower same-position refreshes.
    work = np.minimum(grid, s-grid).max(axis=1)
    gains = []
    for distance in [0, 1, 2]:
        chosen = work <= distance
        m = p[chosen][:, chosen]
        # Schur complement for a slab of height two on each side.
        if distance > 0:
            m = m - 2*np.linalg.inv(m)
        g = direct[chosen]
        gains.append(g @ np.linalg.solve(m, g))
    print("response residual", np.max(abs(direct-total[0])),
          "single/lower", single/bound, "nested gains", gains)
    assert abs(gains[0]/single-1) < 1e-12 and min(np.diff(gains)) > 0


if __name__ == "__main__":
    local_trace()
    contacts()
