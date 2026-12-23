"""Check GH184i on noncommuting Wilson fields in 2 by 2 matrix form."""
import numpy as np
from numpy.linalg import norm


rng = np.random.default_rng(7124)
vertices = np.arange(4**3).reshape((4, 4, 4))
end = np.stack([np.roll(vertices, -1, axis=i).ravel() for i in range(3)], axis=1)


def adj(x):
    return x.conj().swapaxes(-2, -1)


def su(q):
    a, b, c, d = np.moveaxis(q, -1, 0)
    return np.stack([a+1j*b, c+1j*d, -c+1j*d, a-1j*b], axis=-1).reshape(q.shape[:-1]+(2, 2))


def field(*shape):
    q = rng.normal(size=shape+(4,))
    return su(q / norm(q, axis=-1, keepdims=True))


def act(g, x):
    return g[:, None] @ x @ adj(g[end])


def pair(x, y):
    return np.trace(x @ adj(y), axis1=-2, axis2=-1).real / 2


def periodic():
    z, u = field(64, 3), field(64)
    x = [z, *field(5, 64, 3), act(u, z)]
    a = [np.broadcast_to(np.eye(2), u.shape), *field(5, 64), adj(u)]
    y = [act(g, row) for g, row in zip(a, x)]
    links = [l @ adj(r) for l, r in zip(a, a[1:])]
    total = links[0]
    for edge in links[1:]:
        total = total @ edge
    assert np.allclose(total, u) and np.allclose(y[-1], z)
    error = 0.0
    for j, edge in enumerate(links):
        plaq = pair(y[j] @ edge[end], edge[:, None] @ y[j+1])
        target = pair(x[j], x[j+1])
        error = max(error, abs(plaq-target).max())
    bad = a[-2] @ adj(u)
    wrong = abs(pair(y[-2] @ bad[end], bad[:, None] @ z) - target).max()
    print("temporal plaquettes", error, "reversed twist", wrong)
    assert error < 1e-13 and wrong > 0.1


def hessian():
    x, z, u = field(64, 3), field(64, 3), field(64)
    v = rng.normal(size=(64, 3))
    v /= norm(v)
    a = su(np.column_stack([np.zeros(64), v]))
    b = u @ a @ adj(u)
    y = act(u, z)
    dx = -b[:, None] @ x + x @ b[end]
    dy = b[:, None] @ y - y @ b[end]
    d2y = b[:, None] @ dy - dy @ b[end]
    err = abs(pair(x, d2y) - pair(dx, dy)).max()
    wrong = abs(pair(x, d2y) + pair(dx, dy)).max()
    assert err < 1e-13 and wrong > 0.01
    assert abs(pair(x, d2y).sum()) <= 12
    print("per-link second derivatives", err, "wrong generator sign", wrong)


if __name__ == "__main__":
    periodic()
    hessian()
