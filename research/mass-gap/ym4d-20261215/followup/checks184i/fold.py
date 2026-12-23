"""Signed Gram inheritance and a literal cylinder contraction for NF184i."""
from itertools import product

import numpy as np


def inherited():
    # Product atoms in the narrow list have factors of dimensions 3, 2 and 3.
    # Support on the smallest factor is a generic plane, not coordinate aligned.
    rng = np.random.default_rng(7123)
    defect = 0.0
    for _ in range(30):
        plane = np.linalg.qr(rng.standard_normal((3, 2)))[0]
        a = rng.normal(size=(7, 2, 2, 3))
        v = np.einsum("lqij,pq->lpij", a, plane).reshape(7, 18)
        v /= np.linalg.norm(v)
        top = np.linalg.svd(v, compute_uv=False)[0]
        folded = (v.T @ v).reshape(3, 2, 3, 18) / top
        for k in (3, 6):
            x = v.T.reshape(k, -1)
            y = folded.reshape(k, -1)
            slack = x @ x.T - y @ y.T
            assert np.linalg.eigvalsh(slack)[0] > -1e-12
            assert np.linalg.matrix_rank(y) <= np.linalg.matrix_rank(x)
        signed = folded.reshape(3, -1)
        reject = np.eye(3) - plane @ plane.T
        assert np.linalg.norm(reject @ signed) < 1e-12
        defect = max(defect, np.linalg.norm(reject @ abs(signed)))
    assert defect > 0.05
    print("30 signed Gram tests, largest absolute-value leakage", defect)


def cylinder():
    # A two-spin model, cuts at fixed columns, product counting measure.
    width = 3
    duration = 4
    c = 0.23
    arc = np.array(list(product([-1, 1], repeat=width)))
    paths = np.array(list(product(range(len(arc)), repeat=duration+1)))
    rows = arc[paths]
    ring = np.array(list(product([-1, 1], repeat=2*width)))
    one = np.sum(ring * np.roll(ring, 1, axis=1), axis=1)
    transfer = np.exp(c * (ring @ ring.T + (one[:, None] + one[None, :]) / 2))
    # Split each join by the two values of the endpoint spin itself.
    # Half at top and bottom time, unit weight in the middle.
    symbol = np.array([-1, 1])
    def factor(t):
        beta = c / 2 if t in (0, duration) else c
        return np.linalg.cholesky(np.exp(beta * np.outer(symbol, symbol)))
    def outer(side):
        y = np.ones((len(paths), 1))
        for t in range(duration+1):
            v = factor(t)[(rows[:, t, side]+1)//2]
            y = (y[:, :, None] * v[:, None, :]).reshape(len(paths), -1)
        return y
    first, last = outer(0), outer(-1)
    time = (rows[:, 1:] * rows[:, :-1]).sum((1, 2))
    space = (rows[:, :, 1:] * rows[:, :, :-1]).sum(2)
    weight = np.exp(c * (time + space.sum(1) - (space[:, 0] + space[:, -1])/2))
    rng = np.random.default_rng(172)
    w, z = [rng.standard_normal((2, len(arc))) / 5 for _ in range(2)]
    direct = 0.0
    for i, k in product(range(2), repeat=2):
        factor_ik = weight * w[i, paths[:, 0]] * z[k, paths[:, -1]]
        amplitude = first.T @ (factor_ik[:, None] * last)
        direct += np.linalg.norm(amplitude)**2
    def as_end(mat, mirror):
        gram = mat.T @ mat
        rev = [np.flatnonzero((arc == x[::-1]).all(1))[0] for x in arc]
        return (gram[:, rev] if mirror else gram).reshape(-1)
    left, right = as_end(w, True), as_end(z, True)
    full = np.linalg.matrix_power(transfer, duration)
    folded = left @ full @ right
    bad = as_end(w, False) @ full @ as_end(z, False)
    shortened = np.linalg.matrix_power(transfer, duration-1)
    limit = np.linalg.eigvalsh(transfer)[-1] * max(
        end @ shortened @ end for end in (left, right))
    assert abs(folded / direct - 1) < 1e-11
    assert abs(bad / direct - 1) > 1e-4
    assert 0 <= folded <= limit
    print("fold residual", abs(folded/direct-1), "no mirror", abs(bad/direct-1),
          "fraction after shortening", folded/limit)


if __name__ == "__main__":
    inherited()
    cylinder()
