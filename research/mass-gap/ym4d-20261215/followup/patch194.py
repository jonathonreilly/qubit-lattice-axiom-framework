"""Finite controls for NP194. Python 3, NumPy. No continuum extrapolation."""
from itertools import product
from math import pi
import numpy as np


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-10, rtol=2e-10)


def sphere():
    # Haar S^3. In Hopf coordinates q0+i*q1=sqrt(u)*exp(i*theta),
    # u is uniform on [0,1]. The unused second circle integrates to one.
    v, w = np.polynomial.legendre.leggauss(64)
    r = np.sqrt((v[:, None] + 1)/2)
    theta = np.arange(256)*(2*pi/256)
    q0 = r * np.cos(theta)
    q1 = r * np.sin(theta)
    for beta in (.5, 3., 25.):
        p = w[:, None] * np.exp(beta*(q0-1))
        p /= np.sum(p)
        # V=1-q0, left multiplication by exp(i t). XV=q1, XXV=q0.
        g = np.exp(.3*q0 + .7*q1) * (1 + .2*q1*q1)
        dx = g*(-.3*q1 + .7*q0) + np.exp(.3*q0 + .7*q1)*.4*q1*q0
        adj = -dx + beta*q1*g
        energy = np.sum(p*dx**2)
        cost = beta*np.sum(p*q0*g*g)
        close(energy, np.sum(p*adj**2)-cost)
        assert abs(energy-(np.sum(p*adj**2)+cost)) > .05


def directions(rng):
    # Use two adverse directions in the witness even when an extra, more
    # negative direction sits outside that block. Also test zero and one.
    for n in (6, 21):
        for values in ((-2., -.5, 1.), (-2., 0., 1.), (1., 2., 3.)):
            d = rng.normal(size=(n, n))
            d = .1*(d+d.T)
            d[:3, :3] = np.diag(values)
            d[-1, -1] = -3.
            delta = rng.normal(size=(n, n))
            delta = (.01/n)*(delta+delta.T)
            frozen, vecs = np.linalg.eigh(d + delta)
            cur = np.linalg.eigvalsh(d)
            width = np.linalg.norm(delta, ord=2)
            q = vecs[:, :2][:, frozen[:2] < 0]
            lower = -np.trace(q.T @ d @ q)
            assert lower >= np.maximum(-cur[:2], 0).sum() - 4*width - 1e-12
            assert lower + cur[0] >= max(0., -values[1]) - 4*width - 1e-12
    d = np.diag([-4., -2., 0.])
    # Freezing only one direction cannot pay the second negative mode.
    assert -d[0, 0] + np.linalg.eigvalsh(d)[0] < -d[1, 1]


def boxes(rng):
    sizes = np.array([4, 5, 6, 7])
    sites = np.array(list(product(*(range(int(x)) for x in sizes))))
    n = len(sites)
    # A sample of link components at the four bases of neighboring pairs.
    x = rng.integers(sizes, size=(28, 4))
    x[1::2] = (x[::2] + np.array([1, -1, 0, 0])) % sizes
    dist = abs(x[:, None, :] - sites[None, :, :])
    dist = np.minimum(dist, sizes-dist)
    for radius in (2, 4, 15):
        p = np.prod(np.maximum(0., 1.-dist/radius), axis=2)
        p /= np.linalg.norm(p, axis=1, keepdims=True)
        assert p.shape == (28, n)
        close(np.sum(p*p, axis=1), 1.)
        vals = rng.normal(size=28)
        diagonal = rng.normal(size=28)
        cross = rng.normal(size=14)
        base = diagonal @ (vals**2) + 2*cross @ (vals[::2]*vals[1::2])
        proj = vals[:, None]*p
        split = np.sum(diagonal @ (proj**2)
                       + 2*cross @ (proj[::2]*proj[1::2]))
        squared = np.sum((p[::2]-p[1::2])**2, axis=1)
        loss = cross @ (squared*vals[::2]*vals[1::2])
        close(base-split, loss)
        assert abs(loss) > 1e-7
        assert np.max(squared) <= 12/radius**2


def compression(rng):
    ortho, _ = np.linalg.qr(rng.normal(size=(12, 12)))
    spec = np.linspace(.001, 1.5, 12)
    h = (ortho*spec) @ ortho.T
    weights = np.exp(rng.normal(size=(5, 12)))
    w2 = np.sum(weights**2, axis=0)
    assert np.linalg.norm(h*w2 - w2[:, None]*h) > .1
    basis = ortho[:, :5]
    eigen, vectors = np.linalg.eigh(basis.T @ (w2[:, None]*basis))
    v = basis @ vectors[:, -1]
    lhs = np.sum((weights*v)*(weights*(h @ v)))
    close(lhs, eigen[-1] * (v @ h @ v))
    assert lhs <= spec[4]*eigen[-1] + 1e-12


if __name__ == "__main__":
    rng = np.random.default_rng(194)
    sphere()
    directions(rng)
    boxes(rng)
    compression(rng)
    print("NP194 scalar adjoint, frozen directions, box splitting and band compression passed")
