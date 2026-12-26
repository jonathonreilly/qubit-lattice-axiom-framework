"""Finite diagnostics for MT198. Run with Python 3 and NumPy."""
from itertools import product
from math import ceil, erf, exp, log, sqrt
import numpy as np


def free_forms():
    # All scalar vertices, edges and faces of the open four-dimensional 2-cube.
    v = list(product((0, 1), repeat=4))
    e = [(x, j) for x in v for j in range(4) if not x[j]]
    p = [(x, i, j) for (x, i) in e for j in range(i+1, 4) if not x[j]]

    def step(x, j):
        return x[:j] + (1,) + x[j+1:]

    d = np.zeros((len(e), len(v)))
    c = np.zeros((len(p), len(e)))
    for i, (x, j) in enumerate(e):
        d[i, v.index(x)], d[i, v.index(step(x, j))] = -1, 1
    for h, (x, i, j) in enumerate(p):
        for a, b, t in ((x, i, 1), (step(x, i), j, 1),
                        (step(x, j), i, -1), (x, j, -1)):
            c[h, e.index((a, b))] = t
    assert not np.any(c @ d)
    g = np.linalg.pinv(d.T @ d)
    proj = np.eye(len(e)) - d @ g @ d.T
    const = np.array([1.0 + j for _, j in e])
    assert np.linalg.norm(proj @ const) < 1.e-11
    assert np.linalg.norm(c @ const) == 0 and np.linalg.norm(const) > 1
    assert np.linalg.norm(c @ proj - c) < 1.e-11
    hodge = d @ d.T + c.T @ c
    assert abs(np.linalg.eigvalsh(hodge).min() - 2) < 1.e-11
    # Free random divergence normal and curl control for every one-form.
    eta = np.arange(len(v)) - (len(v)-1)/2
    assert np.linalg.norm(d.T @ d @ g @ eta - eta) < 1.e-11
    assert np.linalg.eigvalsh(c.T @ c - 2*proj.T @ proj).min() > -1.e-11
    print("free box: 16 vertices, 32 edges, 24 faces, minimum 2")


def boundary_tilt():
    # Exact joint law of exterior context and an interior binary record.
    p = np.array([.2, .5, .3])
    q = np.array([.13, .8, .25])
    base = p[:, None] * np.stack([q, 1-q], axis=1)
    ref = base.sum(axis=0)
    cond = base / p[:, None]
    mark = .5*np.abs(cond-ref).sum(axis=1)
    a = 5.
    weights = np.exp(a * mark[:, None])
    z = (base * weights).sum()
    tilted = base * weights / z
    assert np.allclose(tilted/tilted.sum(axis=1)[:, None], cond)
    bad = tilted * np.array([2., 1.])
    assert np.max(np.abs(bad/bad.sum(axis=1)[:, None]-cond)) > .08
    ent = (tilted*np.log(tilted/base)).sum()
    paid = a * (tilted.sum(axis=1) @ mark)
    assert abs(ent - (paid-log(z))) < 1.e-13 and 0 < ent < paid
    test = np.array([1.1, .2, 2.3])
    assert tilted.sum(axis=1) @ test <= ent + log(p @ np.exp(test))
    # Arbitrary endpoint norms and a joint, exterior-dependent optimal sign.
    left, right = np.array([2., -1., 0.]), np.array([-.5, 2., .25])
    for v in (left, right):
        v /= np.sqrt(p @ (v*v))
    signed = left*right
    phi = np.sign(signed[:, None]*(cond-ref))
    pair = (signed[:, None]*(base-p[:, None]*ref)*phi).sum()
    assert abs(pair-2*(p @ (np.abs(signed)*mark))) < 1.e-13
    assert pair <= (2/a)*(p @ (np.abs(signed)*weights[:, 0]))
    print("boundary tilt: conditional law preserved, interior tilt rejected")


def translation():
    # Gaussian Dirichlet bridge. Translation fixes its central cell.
    n = 17
    q = 2*np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    h = np.linspace(1., 3., n+2)[1:-1]
    assert np.max(np.abs((q @ h)[1:-1])) < 1.e-12
    j = n//2
    chi = np.clip((7-np.abs(np.arange(n)-j))/4., 0., 1.)
    k = (1-chi)*h
    assert np.all(k[j-1:j+2] == 0)
    diff = k-h
    score = q @ diff
    full = sqrt(score @ np.linalg.solve(q, score))
    std = sqrt(np.linalg.inv(q)[j, j])
    center_tv = erf(abs(h[j])/(2*sqrt(2)*std))
    full_tv = erf(full/(2*sqrt(2)))
    assert 0 < center_tv <= full_tv <= full
    # Taking the whole harmonic translation forces zero full error yet
    # cannot preserve the central variable.
    assert np.linalg.norm(q @ (h-h)) == 0 and h[j] > 0
    print("fixed center: bridge TV bounded, full translation fails")


def rare_and_hidden():
    # Local record identifies a rare static sector. Ordinary mean TV vanishes.
    for j in (8, 16, 24):
        p = 2.**(-j)
        probs = np.array([p, 1-p])
        g = np.array([sqrt((1-p)/p), -sqrt(p/(1-p))])
        tv = np.array([1-p, p])
        unweighted = probs @ tv
        weighted = probs @ (g*g*tv)
        overlap = probs @ (g*g)
        assert abs(overlap-1) < 1.e-13 and weighted > .99
        assert 2*sqrt(unweighted) < overlap <= 2*sqrt(weighted)
    # An independent hidden sign doubles the constant eigenspace.
    t = np.array([[.75, .25], [.25, .75]])
    big = np.kron(np.eye(2), t)
    assert sum(np.linalg.eigvalsh(big) > .999) == 2
    mark = np.diag([1., -1.])
    pi = np.kron(np.eye(2), .5*np.ones((2, 2)))
    assert np.linalg.norm(pi @ np.kron(np.eye(2), mark) @ pi) == 0
    # Bounded conditional norm does not bound raw second norm.
    raw = np.array([1.e6+1., -1.e6+1.])
    assert raw.mean() == 1 and (raw**2).mean() > 1.e11
    print("rare word: unweighted TV fails, invisible sign doubles vacuum")


def scale_and_rates():
    for eps in (.01, .1, .5, 1., 3.):
        d = min(eps/16, 1/16)
        assert 1+6*d < 1+eps/2
        assert 3*d*ceil(2/d) > 1 and d*ceil(4/d) > 2
    assert 12*3*(.01/16) < 1
    for side in (10, 100, 1000):
        lo = 16*np.sin(np.pi/(2*(side+1)))**2
        hi = 16-lo
        poisson = hi**2/lo**2
        assert poisson > 4*side
    n = 10**5
    assert ((1+n)/(2+n))**4 > .9999
    assert exp(-.25) < .8
    print("scale: variable depth passes, fixed depth fails, rates separate")


if __name__ == "__main__":
    free_forms()
    boundary_tilt()
    translation()
    rare_and_hidden()
    scale_and_rates()
