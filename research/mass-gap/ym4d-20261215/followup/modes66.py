"""Tree cancellation and numerical Haar Jacobian in left SU(2) frames."""
import numpy as np

rng = np.random.default_rng(6619)


def spatial():
    L = 7
    x = np.arange(L) + .5
    a, b = 2, 3

    def basis(j):
        v = np.cos(np.pi * j * x / L) * np.sqrt(2 / L)
        s = np.sin(np.pi * j / (2 * L))
        return v, np.diff(v) / (2 * s), s

    X, dx, sx = basis(a)
    Y, dy, sy = basis(b)
    cols = []
    for c in (1, 3, 5):
        Z = basis(c)[0]
        W = basis(c + 1)[0]
        z = Z * W[0] - W * Z[0]
        z /= np.linalg.norm(z)
        u = -sy * np.einsum("a,b,c->abc", dx, Y, z)
        v = sx * np.einsum("a,b,c->abc", X, dy, z)
        assert np.max(abs(u[:, 0, 0])) + np.max(abs(v[:, :, 0])) < 1e-14
        div = np.diff(np.pad(u, ((1, 1), (0, 0), (0, 0))), axis=0)
        div += np.diff(np.pad(v, ((0, 0), (1, 1), (0, 0))), axis=1)
        assert np.max(abs(div)) < 1e-14
        cols.append(np.r_[u.ravel(), v.ravel()] / np.hypot(sx, sy))
    P = np.array(cols).T
    assert np.linalg.norm(P.T @ P - np.eye(3)) < 1e-13
    print("3 paired transverse modes vanish on the axial tree")


def mul(q, r):
    a, x = q[:, :1], q[:, 1:]
    b, y = r[:, :1], r[:, 1:]
    return np.column_stack((a * b - (x * y).sum(1, keepdims=True),
                            a * y + b * x + np.cross(x, y)))


def exp(v):
    a = np.linalg.norm(v, axis=1, keepdims=True)
    return np.column_stack((np.cos(a), np.sinc(a / np.pi) * v))


def jacobian(m, beta):
    n, k = 7, 4
    P = np.linalg.qr(rng.normal(size=(n, k)))[0]
    b = rng.uniform(-1, 1, (k, 1)) * np.sqrt(m)
    x = exp(rng.normal(size=(n, 3)))
    x[0] = [-1, 0, 0, 0]
    scale = np.sqrt(beta)
    t = .08
    eps = 1e-5

    def velocity(g):
        z = (P.T @ g[:, 1:]) * (scale / np.sqrt(m))
        return P @ (-2 * b * z * np.exp(-(z * z).sum(1, keepdims=True)))

    def change(g):
        return mul(exp(t * velocity(g) / scale), g)

    def differential(fn):
        cols = []
        for e in np.eye(3 * n):
            h = eps * e.reshape(n, 3) / scale
            cols.append(((fn(mul(exp(h), x)) - fn(mul(exp(-h), x))) / (2 * eps)).ravel())
        return np.array(cols).T

    dv = differential(velocity)
    yinv = change(x) * [1, -1, -1, -1]
    J = differential(lambda g: scale * mul(change(g), yinv)[:, 1:])
    # Independent quadrature in moving frames.
    Kdv = np.zeros_like(dv)
    for a, w in zip(*np.polynomial.legendre.leggauss(10)):
        q = exp(-.5 * (1 + a) * t * velocity(x) / scale)
        for j, col in enumerate(dv.T):
            u = np.column_stack((np.zeros(n), col.reshape(n, 3)))
            rot = mul(mul(q, u), q * [1, -1, -1, -1])
            Kdv[:, j] += .5 * w * rot[:, 1:].ravel()
    real = np.linalg.slogdet(J)
    pred = np.linalg.slogdet(np.eye(n * 3) + t * Kdv)
    assert real[0] == pred[0] == 1
    assert abs(real[1] - pred[1]) < 1e-7
    assert abs(real[1] - t * np.trace(dv)) < 20 * t ** 2 * (b ** 2).sum()
    assert np.linalg.norm(dv, 2) <= 2.01
    assert np.linalg.norm(Kdv - dv) > 1e-7
    print(f"m={m} beta={beta} log Jacobian {real[1]:.6f} matches")


if __name__ == "__main__":
    spatial()
    for size, coupling in ((2, 1), (4, 9), (32, 16)):
        jacobian(size, coupling)
