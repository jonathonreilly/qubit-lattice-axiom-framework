"""Ordinary circle analogue for OL188i. Finite identities, no Wilson inference."""
import numpy as np


def test():
    # Two circle links, nonproduct spatial weight and symmetric positive crossing.
    q = 17
    beta = 1.15
    theta = np.arange(q) * (2 * np.pi / q)
    x = np.stack(np.meshgrid(theta, theta, indexing="ij"), axis=-1).reshape(-1, 2)
    m = len(x)
    j = 4
    d = np.exp(.27 * np.cos(x[:, 0] - x[:, 1]) + .11 * np.sin(x[:, 1]))
    delta = x[:, None, :] - x[None, :, :]
    c = np.exp(beta * np.cos(delta).sum(axis=2))
    t = d[:, None] * c * d[None, :] / m
    t /= np.linalg.eigvalsh(t)[-1]
    k = np.linalg.matrix_power(t, j)
    z = np.sum(k**2)
    assert k.min() > 0
    w = .4 * np.sin(x[:, 0]) + .55 * np.cos(x[:, 1])
    dw = .4 * np.cos(x[:, 0])
    # Right and left actions differentiate only the terminal copies of a row.
    a = -.27 * np.sin(x[:, 0] - x[:, 1])[:, None] - beta * np.sin(delta[:, :, 0])
    dt = a * t
    dx = dt @ np.linalg.matrix_power(t, j - 1)
    dxz = dt @ np.linalg.matrix_power(t, j - 2) @ dt.T
    b = dxz / k - (dx / k) * (dx.T / k)
    form = (k**2 * b) / z
    e = np.linalg.eigvalsh(form)
    assert e[0] > -2e-14 and e[-1] > 1e-6
    direct = w @ form @ w
    # Sum over the actual middle row of two time steps for the odd insertion.
    h = t @ (w[:, None] * dt)
    insertion = h - h.T
    values = []
    for l in range(2, 2*j-1):
        values.append(-np.trace(insertion @ np.linalg.matrix_power(t, l - 2)
                                @ insertion @ np.linalg.matrix_power(t, 2*j-l-2))/z)
    assert min(values) > 0
    assert max(values[i]**2 - values[i-1]*values[i+1]
               for i in range(1, len(values)-1)) < 1e-14
    assert abs(values[j-2] - 2*direct) < 2e-13
    # Sum over both neighbors of the updated link, retaining all other links.
    # s labels z's other coordinate, r and t2 its nearest rows.
    score = dx/k
    weight = np.linalg.matrix_power(t, j-1)
    rhs = -np.sum((k**2/z)*w[:, None]*score*(dw[None,:]+2*w[None,:]*score.T))
    var = np.sum(dx**2)/z
    for s in range(q):
        ids = np.arange(s, m, q)
        layer = t[:,ids]
        aa = a[ids].T
        norm = layer @ layer.T
        div = layer @ (dw[ids,None]*layer.T)
        half = (aa*layer*w[ids]) @ layer.T
        mean_sig = (div+half+half.T)/norm
        # After summing old and new links, contract both copies of the
        # one-link likelihood against the Gram on the untouched arc.
        p = score[:,ids]
        for u in range(q):
            col = layer[:,u]
            joint = (weight.T * (p[:,u]*w)) @ weight
            rhs += (col @ (joint*mean_sig) @ col)/z
            for v in range(q):
                row = col * layer[:,v]
                second = (weight.T*(p[:,u]*p[:,v])) @ weight
                var -= (row @ (second/norm) @ row)/z
    assert var > 0 and abs(rhs - direct) < 2e-11
    assert abs(rhs - 2*direct) > 1e-6
    # At a single step, factor by each incident derivative. Include arbitrary
    # multipliers of the row via all the separate matrix rows in the stack.
    # Use a separate coarser odd grid for the rank test.
    theta = np.arange(9)*2*np.pi/9
    x = np.stack(np.meshgrid(theta, theta, indexing="ij"), axis=-1).reshape(-1, 2)
    m = len(x)
    d = np.exp(.27*np.cos(x[:,0]-x[:,1])+.11*np.sin(x[:,1]))
    delta = x[:, None, :] - x[None, :, :]
    t = np.exp(beta*np.cos(delta).sum(axis=2))*np.outer(d,d)
    t /= np.linalg.eigvalsh(t)[-1]
    perron = np.linalg.eigh(t)[1][:, -1]
    p = t * perron[None, :] / perron[:, None]
    mats = []
    for i in range(2):
        f = -beta*np.sin(delta[:, :, i])
        mats.append((f-(p*f).sum(axis=1, keepdims=True))*p)
    both = np.vstack(mats)
    singular = np.linalg.svd(both, compute_uv=False)
    print("signed, odd, full conditional, variance", direct, values[j-2], rhs, var)
    print("span residual, retained minimum", singular[-1], singular[-2])
    print("missing directions with one axis", m-np.linalg.matrix_rank(mats[0], tol=1e-13))
    assert singular[-1] < 1e-14 and singular[-2] > 1e-14
    assert np.linalg.norm(both @ np.ones(m)) < 1e-13
    assert np.linalg.matrix_rank(mats[0], tol=1e-13) < m-1


if __name__ == "__main__":
    test()
