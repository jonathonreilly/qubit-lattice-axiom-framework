"""Finite algebra checks for TD112. No Monte Carlo or limit certification."""
from itertools import product
from math import exp, log, log1p
import numpy as np


def mul(a, b):
    return np.concatenate((a[..., :1]*b[..., :1]
                           - (a[..., 1:]*b[..., 1:]).sum(-1, keepdims=True),
                           a[..., :1]*b[..., 1:] + b[..., :1]*a[..., 1:]
                           + np.cross(a[..., 1:], b[..., 1:])), axis=-1)


def inv(a):
    # Linear quaternion conjugation, also for complex-step derivatives.
    return a * [1., -1., -1., -1.]


def normed(a):
    return a / np.linalg.norm(a, axis=-1, keepdims=True)


def ad(a, b):
    return mul(mul(a, b), inv(a))


def rotation(a):
    return ad(a, np.eye(4)[1:])[:, 1:].T


def stencil_check():
    rng = np.random.default_rng(112)
    shape = (8, 8, 22)
    vertices = np.array(list(product(*(range(l) for l in shape))))
    V = len(vertices)

    def index(x):
        return np.ravel_multi_index(np.asarray(x).T, shape, mode="wrap")

    ends = index((vertices[:, None, :] + np.eye(3, dtype=int)).reshape(-1, 3))
    tails = np.repeat(np.arange(V), 3)
    to = ends.reshape(V, 3)
    faces = np.array([(3*x+i, 3*to[x, i]+j, 3*to[x, j]+i, 3*x+j)
                      for x in range(V) for i, j in ((0, 1), (0, 2), (1, 2))])
    root = np.array([3, 3, 3])
    o = index(root)
    marked = 3*index([[3, 3, 3+3*j] for j in range(6)])
    assert len(set(faces[marked].flat)) == 24
    free = faces[marked, 0]
    assert all(len(set(row) & set(free)) <= 1 for row in faces)

    def d(h):
        x = h[faces]
        return x[:, 0] + x[:, 1] - x[:, 2] - x[:, 3]

    def dst(f):
        y = np.zeros_like(f)
        for edge, sign in zip(faces.T, [1, 1, -1, -1]):
            np.add.at(y, edge, sign*f)
        return y

    eps = np.zeros((3*V, 6))
    eps[marked] = np.eye(6)
    h = dst(eps)
    M = d(h) + 2*eps
    q = dst(M)
    for stencil in (q, h):
        div = np.zeros((V, 6))
        np.add.at(div, tails, stencil)
        np.add.at(div, ends, -stencil)
        assert not np.any(div)
        active = np.flatnonzero(np.any(stencil, axis=1))
        assert np.max(abs(vertices[ends[active]] - vertices[tails[active]])) == 1

    def frame(row):
        G = np.tile([1., 0., 0., 0.], (V, 1))
        x = np.tile(root, (V, 1))
        for dim in range(3):
            while (x[:, dim] != vertices[:, dim]).any():
                step = np.sign(vertices[:, dim] - x[:, dim])
                for sign in [1, -1]:
                    ids = np.where(step == sign)[0]
                    if sign == -1:
                        x[ids, dim] -= 1
                    edges = 3*index(x[ids]) + dim
                    if len(set(ids) & set(marked//3)):
                        assert dim == 2
                    A = row[edges]
                    G[ids] = mul(G[ids], A if sign == 1 else inv(A))
                    if sign == 1:
                        x[ids, dim] += 1
        return G

    def plaquettes(row):
        a, b, c, e = (row[col] for col in faces.T)
        return mul(mul(a, b), inv(mul(e, c)))

    def gauge(row, g):
        return mul(mul(g[tails], row), inv(g[ends]))

    def cost(z, u, a, b):
        return ((1 - plaquettes(u)[:, 0]).sum()
                + sum((1 - (z*gauge(u, t)).sum(1)).sum() for t in (a, b)))

    noise = [rng.normal(size=(j, 4)) for j in [3*V, 3*V, V, V]]
    I = np.array([1., 0., 0., 0.])
    base = [normed(rng.normal(size=4)) for _ in range(2)]
    gz, gu = (normed(rng.normal(size=(V, 4))) for _ in range(2))
    def calc(scale, transformed):
        z, u, a, b = (normed(t + w/scale) for t, w in zip([I, I, *base], noise))
        if transformed:
            z, u = gauge(z, gz), gauge(u, gu)
            a, b = (mul(mul(gz, v), inv(gu)) for v in (a, b))
        Gz, Gu = frame(z), frame(u)
        C = rotation(a[o]) + rotation(b[o])
        assert np.trace(C@C.T) >= 4 - 1e-10

        def fields(x, G):
            f = scale*ad(G[tails], plaquettes(x))[:, 1:]
            return f[marked].T, f.T@M

        Fz, Yz = fields(z, Gz)
        _, Yu = fields(u, Gu)
        kern = np.linalg.svd(Yu, full_matrices=True)[2][-3:].T
        P = kern@kern.T
        assert abs(np.sum((Fz@P)*(C@Yu))) < 1e-10
        A = C@C.T
        positive = np.sum((Fz@P)*(A@Fz))
        assert positive >= 4*np.linalg.eigvalsh(Fz@P@Fz.T)[0] - 1e-9

        def shift(x, G, color, stencil):
            xi = ad(inv(G[tails]), np.eye(4)[color+1])
            return x + 1.e-24j * stencil[:, None] * mul(xi, x)

        du, dz = np.zeros((3, 6)), np.zeros((3, 6))
        for i in range(6):
            for j in range(3):
                du[j, i] = scale*cost(z, shift(u, Gu, j, h[:, i]), a, b).imag/1.e-24
                dz[j, i] = scale*cost(shift(z, Gz, j, q[:, i]), u, a, b).imag/1.e-24
        err = np.array([np.linalg.norm(du - (Yu-C.T@Fz)),
                        np.linalg.norm(dz - (2*Yz-C@Yu))])
        return err, du, dz, positive

    errors = []
    for scale in [64., 512., 4096.]:
        err, du, dz, val = calc(scale, False)
        gerr, gdu, gdz, gval = calc(scale, True)
        np.testing.assert_allclose(gdu, rotation(gu[o])@du, atol=1e-9)
        np.testing.assert_allclose(gdz, rotation(gz[o])@dz, atol=1e-9)
        np.testing.assert_allclose(gerr, err, atol=1e-9)
        assert abs(val-gval) < 1e-7
        errors.append(err)
        print("sqrt(beta)", int(scale), "bridge and row derivative errors",
              *(f"{x:.6f}" for x in err))
    ratios = np.array(errors[:-1])/np.array(errors[1:])
    assert np.min(ratios) > 6 and np.max(ratios) < 10
    assert np.trace((np.eye(3)+np.diag([-1., -1., 1.]))**2) == 4


def tilts():
    # Positive arrays with a small Hellinger overlap and correct mean by compensation.
    p = np.array([0.25, 0.75])
    l = np.array([3.85, 0.05])
    z = np.dot(p, l)
    m = np.dot(p, np.sqrt(l))
    q = p*np.sqrt(l)/m
    assert abs(z - 1) < 1e-14 and m < 0.8
    assert np.sum(q*np.log(q/p)) <= log(z/m**2)
    print("64 copies, exact mean 1, root overlap", f"{m**64:.6g}")
    # Hidden slow factor, gapped product, and a nonzero mode lower bound.
    S = 2**12
    tau = 5*log(S)
    def deficit(x):
        return 2*log1p(exp(-x))-log1p(exp(-2*x))
    assert abs(deficit(tau/S**2)-log(2)) < (tau/S**2)**2
    assert S**3*deficit(tau) < 1.e-6
    count = (2*int(S/(12*tau))+1)**3-1
    assert count*log((1+exp(-1))/(1-exp(-1))) > 100
    print("phase rotation, tilt and three spectral controls passed")


if __name__ == "__main__":
    stencil_check()
    tilts()

