"""Checks of IM148i on six binary spins with a simultaneous flip projection."""

from functools import reduce
from itertools import product
import resource
import sys

import numpy as np


def power(a, exponent):
    eig, u = np.linalg.eigh(a)
    assert min(eig) > 0
    return (u * eig**exponent) @ u.T


def check(beta, rho):
    x = np.array(list(product((-1, 1), repeat=6)))
    y = x[::8, :3]
    z = x[:8, 3:]
    unit = np.eye(8)
    flip = unit[::-1]
    projection = (np.eye(64) + np.kron(flip, flip)) / 2
    basis = np.vstack((np.eye(32), np.eye(32)[::-1])) / np.sqrt(2)
    assert np.allclose(projection, basis @ basis.T)

    def phys(a):
        return basis.T @ a @ basis

    def half(t):
        return np.diag(np.exp(beta * (t - 1) / 2))

    c = (np.ones((2, 2))*(1-rho) + 2*rho*np.eye(2)) / 2
    cs = reduce(np.kron, [c]*3)
    ds = half(y[:, 0]*y[:, 1]) @ half(y[:, 1]*y[:, 2])
    do = half(z[:, 0]*z[:, 1]) @ half(z[:, 1]*z[:, 2])
    dl = np.kron(ds, unit) @ half(x[:, 2]*x[:, 3])
    d = dl @ np.kron(unit, do)
    outside = do @ cs @ do
    t = phys(d @ np.kron(cs, cs) @ d)
    a = phys(np.kron(cs, outside))
    left = phys(dl)
    fs = np.diag(y[:, 0]*y[:, 1])
    f = phys(np.kron(fs, unit))
    e = np.linalg.solve(ds @ ds, np.linalg.solve(cs, fs @ cs) @ ds @ ds)
    op = phys(np.kron(e, unit))
    assert np.allclose(t @ left @ op, f @ t @ left, atol=1e-12, rtol=1e-11)
    assert np.linalg.norm(a @ left - left @ a) > 1e-3
    assert np.linalg.norm(op - op.T) > 1e-3

    h = phys(np.kron(power(cs, 0.25), power(outside, 0.5)))
    evals, u = np.linalg.eigh(t)
    for duration in (1, 2, 7):
        out = np.linalg.matrix_power(outside, duration)
        for g in (unit, flip):
            assert np.trace(g @ out) > 0
        projected = np.trace(np.linalg.matrix_power(h, 2*duration))
        raw = np.trace(projection @ np.kron(power(cs, duration/2), out))
        assert np.isclose(projected, raw, atol=1e-13, rtol=1e-11)
        bound = np.trace(power(cs, 0.5)) * np.trace((unit+flip) @ out) / 2
        assert projected <= bound
        for alpha in (0, 0.125, 0.249):
            v = alpha + 0.5
            a1 = power(t, -alpha) @ left @ power(a, alpha)
            a2 = phys(np.kron(power(cs, -alpha) @ e @ power(cs, alpha+0.25), unit))
            a3 = power(a, -v) @ np.linalg.solve(left, power(t, v))
            b = a1 @ a2 @ h @ a3
            direct = power(t, -1-alpha) @ f @ power(t, 1+v)
            assert np.linalg.norm(direct-b) < 1e-8*np.linalg.norm(b)
            moment = np.linalg.norm(b @ power(t, (duration-1)/2))**2
            weight = (evals[None, :]/evals[:, None])**(2+2*alpha)*evals[None, :]**duration
            assert np.isclose(moment, np.sum(weight*(u.T @ f @ u)**2), rtol=1e-9, atol=1e-13)
            major = np.prod([np.linalg.norm(k, 2)**2 for k in (a1, a2, a3)])
            major *= projected**(1/duration) * np.sum(evals**duration)**(1-1/duration)
            assert moment <= major


if __name__ == "__main__":
    for params in product((0.1, 0.4, 0.7), (0.45, 0.68)):
        check(*params)
    print("54 noncommuting factorizations and thermal moments, 18 projected trace checks")
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss * (1 if sys.platform == "darwin" else 1024) < 2_000_000_000
