"""HM188i. Relative boundary and patch bookkeeping on finite cochains."""
import itertools
import numpy as np


def derivative(a, axis):
    return np.roll(a, -1, axis) - a


def adjoint(a, axis):
    return np.roll(a, 1, axis) - a


def test():
    rng = np.random.default_rng(18801)
    shape = (8, 5, 6, 7)
    # Time is 0..7. The last time step below is padded with a zero.
    axes = range(4)
    planes = list(itertools.combinations(axes, 2))
    cubes = list(itertools.combinations(axes, 3))
    a = {ij: np.zeros(shape) for ij in planes}
    a[0, 1][:-1] = rng.normal(size=(7, *shape[1:]))
    # Direct incidence contraction, skip all tangent cells in the two pins.
    b = {i: np.zeros(shape) for i in axes}
    for (i, j), x in a.items():
        b[i] -= adjoint(x, j)
        b[j] += adjoint(x, i)
    unrestricted = b[1].copy()
    for i in (1, 2, 3):
        b[i][[0, -1]] = 0
    h = {(i, j): derivative(b[j], i) - derivative(b[i], j) for i, j in planes}
    for i, j, k in cubes:
        z = derivative(a[j, k], i) - derivative(a[i, k], j) + derivative(a[i, j], k)
        h[j, k] += adjoint(z, i)
        h[i, k] -= adjoint(z, j)
        h[i, j] += adjoint(z, k)
    # Path graph at time boundaries via a cosine transform, 3 circular factors.
    t = np.arange(7)
    q = np.cos(np.pi * (t[:, None]+.5) * t[None, :] / 7) * np.sqrt(2/7)
    q[:, 0] /= np.sqrt(2)
    ref = q @ np.diag(2-2*np.cos(np.pi*t/7)) @ q.T
    expected = np.einsum("ij,j...->i...", ref, a[0, 1][:-1])
    for j in (1, 2, 3):
        expected -= np.roll(a[0, 1][:-1], 1, j)+np.roll(a[0, 1][:-1], -1, j)-2*a[0, 1][:-1]
    err = np.max(abs(expected-h[0, 1][:-1]))
    leak = max(np.max(abs(x[:-1] if i == 0 else x[1:-1]))
               for (i, j), x in h.items() if (i, j) != (0, 1))
    wrong = np.max(abs((h[0, 1]+derivative(unrestricted-b[1], 0))[:-1]-expected))
    print("relative laplacian, mixed components, free instead of pinned", err, leak, wrong)
    assert err < 1e-12 and leak < 1e-12 and wrong > 1
    # Reframe both a face and its incident scores in the divergence identity.
    # One color component of a random rotation suffices for the check.
    shape += (3,)
    f = rng.normal(size=shape)
    s = rng.normal(size=shape)
    w = rng.normal(size=shape[:-1])
    u = rng.normal(size=shape)
    u /= np.linalg.norm(u, axis=-1, keepdims=True)
    v = np.array([1., 0., 0.])
    first = np.sum(w * (adjoint(f, 2)-s)[..., 0])
    new = np.sum(w[..., None]*(adjoint(u*f, 2)-u*s))
    partial = np.sum(derivative(w, 2)[..., None]*(v-u)*f)
    correction = -np.sum(w[..., None]*(v-u)*s)
    print("all terms, missing score", abs(first-new-partial-correction), abs(first-new-partial))
    assert abs(first-new-partial-correction) < 1e-11
    assert abs(first-new-partial) > 1


if __name__ == "__main__":
    test()
