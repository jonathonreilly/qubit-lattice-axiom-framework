"""AH192, small deterministic lattice identities. Run python3 -B -W error."""
from itertools import combinations
import numpy as np


def product(a, b):
    r, u = a[..., :1], a[..., 1:]
    s, v = b[..., :1], b[..., 1:]
    return np.concatenate([r*s - (u*v).sum(-1, keepdims=True),
                           r*v + s*u + np.cross(u, v)], -1)


def inv(a):
    return a * np.array([1., -1., -1., -1.])


def unit(a):
    return a / np.linalg.norm(a, axis=-1, keepdims=True)


def near(z):
    return unit(np.concatenate([np.ones(z.shape[:-1] + (1,)), z], axis=-1))


def shift(x, i, h=1):
    return np.roll(x, -h, axis=i)


def smear(u, alpha):
    d = len(u)
    out = []
    for i in range(d):
        a = (1-2*(d-1)*alpha)*u[i]
        for j in range(d):
            if j == i:
                continue
            f = product(product(u[j], shift(u[i], j)), inv(shift(u[j], i)))
            b = product(product(inv(u[j]), u[i]), shift(u[j], i))
            a += alpha*(f + shift(b, j, -1))
        out.append(unit(a))
    return np.stack(out)


def linear(d):
    sizes = (4,)*d
    angles = np.arange(d*4**d*3).reshape((d,)+sizes+(3,))
    x = np.sin(angles * .379)
    curl_grad = np.zeros_like(x)
    for i, j in combinations(range(d), 2):
        p = x[i] + shift(x[j], i) - shift(x[i], j) - x[j]
        curl_grad[i] += p - shift(p, j, -1)
        curl_grad[j] += shift(p, i, -1) - p
    eps = 1e-6
    alpha = 1/(2*d)

    def numerical(v, a):
        u = smear(near(eps*v), a) - smear(near(-eps*v), a)
        return u[..., 1:]/(2*eps)

    y = numerical(x, alpha)
    assert np.max(abs(y-x+alpha*curl_grad)) < 1e-9
    assert np.linalg.norm(y) < np.linalg.norm(x)
    z = np.zeros_like(x)
    z[0, ..., 0] = (-1.)**np.indices(sizes).sum(0)
    z[1] = -z[0]
    assert np.max(abs(numerical(z, alpha)+z)) < 1e-9
    excessive = .5*(alpha + 1/(2*(d-1)))
    excess = np.linalg.norm(numerical(z, excessive))/np.linalg.norm(z)
    assert excess > 1.1
    print("dimension", d, "alternating norm above threshold", round(excess, 6))


def cut():
    sizes = (12, 3, 3)
    eps = .0001
    x = np.sin(.263*np.arange(9*np.prod(sizes))).reshape((3,)+sizes+(3,))
    u0 = near(eps*x)
    eye = np.array([1., 0., 0., 0.])

    def path(u):
        p = eye
        for k in range(12):
            p = product(p, u[0, k, 1, 1])
        return p

    def segment(a, flat=False):
        u = np.broadcast_to(eye, u0.shape).copy() if flat else u0.copy()
        u[0, 5] = product(u[0, 5], inv(a))
        for _ in range(2):
            u = smear(u, .16)
        return path(u)

    a = unit(np.array([1., -2., 4., 3.]))
    assert np.linalg.norm(segment(a, True)-inv(a)) < 1e-11
    h = 1e-5
    jac = []
    for v in np.eye(4)[1:]:
        t = product(a, v)
        jac.append((segment(unit(a+h*t))-segment(unit(a-h*t)))/(2*h))
    sv = np.linalg.svd(np.array(jac), compute_uv=False)
    assert np.max(abs(sv-1)) < .01
    # Two readings sharing the rotation do not yield two Haar factors.
    z = unit(np.array([-2., 1., -1., 3.]))
    for b in [a, inv(a), -a, eye]:
        w = segment(b)
        assert np.linalg.norm(product(product(z, w), inv(w))-z) < 1e-11
    print("two-round seam singular values", np.round(sv, 6), "shared factor cancels")


if __name__ == "__main__":
    linear(3)
    linear(4)
    cut()
