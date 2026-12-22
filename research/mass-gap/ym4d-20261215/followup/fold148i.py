"""Check FO148i (3) in two dimensions by different transfer directions."""

import itertools
import resource
import sys

import numpy as np


def states(side):
    return ((np.arange(2**side)[:, None] >> np.arange(side)) & 1).astype(bool)


def contract(v, weights):
    # Independent bond matrices, followed by one tangential multiplication outside.
    for i, weight in enumerate(weights):
        u = v.reshape(-1, 2, 2**i)
        a, b = u[:, 0], u[:, 1]
        v = np.stack((weight * a + b, a + weight * b), axis=1).reshape(-1)
    return v


def stationary(side, strength, columns):
    x = states(side)
    same = (x == np.roll(x, -1, axis=1)).sum(axis=1)
    half = strength ** (0.5 * same)

    def apply(v, z):
        weights = np.full(side, strength, dtype=float)
        weights[columns] *= np.exp(z)
        return half * contract(half * v, weights)

    v = np.ones(len(x)) / np.sqrt(len(x))
    for _ in range(1000):
        u = apply(v, 0)
        u /= np.linalg.norm(u)
        if np.linalg.norm(u - v) < 2e-14:
            break
        v = u
    else:
        raise ArithmeticError("positive iteration failed")
    lam = v @ apply(v, 0)
    assert np.linalg.norm(apply(v, 0) / lam - v) < 1e-12
    return np.log(lam), lambda z: np.log((v @ apply(v, z)) / lam)


def spatial(s, strength, rows):
    # Transfer across columns of height s. The inserted bonds are tangential.
    x = states(s)
    same = x == np.roll(x, -1, axis=1)
    vertical = strength ** same.sum(axis=1)
    active = same[:, rows].sum(axis=1)
    horizontal = strength ** (x[:, None, :] == x[None, :, :]).sum(axis=2)
    ordinary = vertical[:, None] * horizontal

    def logz(side, columns, z):
        a = np.eye(len(x))
        tilted = np.exp(z * active)[:, None] * ordinary
        for j in range(side):
            a = a @ (tilted if j in columns else ordinary)
        return np.log(np.trace(a))
    return logz


def direct(strength, z):
    # Exhaust the four by four torus without slicing or an eigenvector.
    x = states(16).reshape(-1, 4, 4)
    a = x == np.roll(x, -1, axis=1)
    b = x == np.roll(x, -1, axis=2)
    count = (a.astype(int) + b).sum(axis=(1, 2))
    mark = a[:, :, [1, 3]].sum(axis=(1, 2))
    return np.log((strength**count * np.exp(z * mark)).sum())


def check():
    trials = missing = 0
    tilts = (-0.8, -0.01, 0.01, 0.8)
    for s, strength in itertools.product((4, 6), (1.6, 2.5)):
        h = s // 2
        d = 2
        rows = [0, 1, 2 * h - 2, 2 * h - 1]
        cols = [1, s - 1]
        logz = spatial(s, strength, rows)
        raw = logz(s, cols, 0)
        for side in (s, s + 1, 2 * s - 1, 2 * s, 2 * s + 1):
            m = side // s
            columns = [s * j + i for j in range(m) for i in cols]
            root, moment = stationary(side, strength, columns)
            q = raw - s * s / side * root
            assert q > 0
            for z in tilts:
                marked = logz(s, cols, z)
                if s == 4:
                    assert abs(marked - direct(strength, z)) < 2e-12
                large = logz(side, columns, z)
                lhs = 2 * d * moment(z)
                middle = large - s * root
                rhs = m * (marked - raw) + side / s * q
                assert lhs <= middle + 2e-11 and middle <= rhs + 2e-11
                if side == s:
                    assert abs(middle - rhs) < 2e-11
                missing += lhs > m * (marked - raw) + 1e-8
                trials += 1
    assert 0 < missing < trials
    print(f"{trials} tests of the stationary and crossed inequalities")
    print(f"{missing} failures when deleting the surplus")
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss * (1 if sys.platform == "darwin" else 1024) < 2_000_000_000


if __name__ == "__main__":
    check()
