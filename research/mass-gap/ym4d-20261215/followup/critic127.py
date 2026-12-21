"""Finite algebra checks for CR127. Run with Python 3 and NumPy."""

from fractions import Fraction

import numpy as np


def norm2(a):
    return np.linalg.svd(a, compute_uv=False)[0] ** 2


def compare(k, xi, mu, sigma):
    """Counting measure, raw lambda absorbed in h for both cross terms."""
    x_count, w_count, _ = k.shape
    f = np.einsum("xwc,bc->xwb", k, xi)
    divisor = np.sqrt((f**2).sum(axis=(0, 1)))
    xi = xi / divisor[:, None]
    f = f / divisor
    np.testing.assert_allclose(np.einsum("xwc,bc->xwb", k, xi), f)
    h = np.einsum("xwb,b,bc->xwc", f, mu, xi)
    p = (k * h).sum(axis=1)
    np.testing.assert_allclose(p.sum(), 1.0)
    shape = (x_count, w_count, len(mu))
    px = (f**2).sum(axis=1)[:, None, :]
    q = np.divide(f**2, px, where=px > 0, out=np.zeros(shape))
    price = (q / sigma[None, :, None]).max()
    mean = ((f**2) * mu * q / sigma[None, :, None]).sum()
    root = np.sqrt(sigma)

    def contract(a):
        return np.einsum("xwi,w->xi", a, root)

    kc, hc, fc = map(contract, (k, h, f))
    cross = kc @ hc.T
    np.testing.assert_allclose(cross, (fc * mu) @ fc.T, atol=1e-13)
    assert (p <= price * kc * hc + 1e-12).all()
    assert (np.sqrt(p) @ np.sqrt(p).T <= price * cross + 1e-12).all()
    full = norm2((f * np.sqrt(mu)).reshape(x_count * w_count, -1))
    reduced = norm2(np.sqrt(p))
    assert reduced <= price * full + 1e-12
    return reduced / full, mean, price


def counterexample(m):
    n = m**3
    rare = Fraction(1, m)
    maximum = max(rare / m, (1 - rare) / n)
    assert rare / maximum == m
    assert rare * m + 1 - rare == 2 - rare
    k = np.zeros((n + 1, m, m + n))
    for w in range(m):
        k[0, w, w] = 1
    for x in range(1, n + 1):
        k[x, :, m + x - 1] = m ** (-0.5)
    xi = np.eye(n + m)
    mu = np.array([float(rare / m)] * m + [float((1 - rare) / n)] * n)
    sigma = np.ones(m) / m
    expected = [m, 2 - 1 / m, m]
    np.testing.assert_allclose(compare(k, xi, mu, sigma), expected, atol=1e-12)
    delta = 1e-11
    ratio, mean, _ = compare(k + delta, xi + delta, mu, sigma)
    assert ratio > mean
    np.testing.assert_allclose([ratio, mean], expected[:2], rtol=1e-6)


def six_rectangles(rng):
    p = rng.lognormal(sigma=2.0, size=(3, 4) + (2,) * 6)
    p /= p.sum()
    joint = p.sum(axis=tuple(range(2, p.ndim)))
    u, s, vh = np.linalg.svd(np.sqrt(joint), full_matrices=False)
    test = np.abs(np.outer(u[:, 0], vh[0]))
    j = (test / np.sqrt(joint)).reshape((3, 4) + (1,) * 6)
    np.testing.assert_allclose((p * j**2).sum(), 1)
    np.testing.assert_allclose((p * j).sum(), s[0])
    nu = np.ones(p.shape)
    chain = np.ones(p.shape)
    moments = []
    for i in range(6):
        marginal = p.sum(axis=tuple(range(i + 3, p.ndim)))
        cond = marginal / marginal.sum(axis=-1, keepdims=True)
        cond = cond.reshape(cond.shape + (1,) * (5 - i))
        ref = rng.dirichlet([1, 1]).reshape((1,) * (2 + i) + (2,) + (1,) * (5 - i))
        nu *= ref
        chain *= cond / ref
        moments.append((p * cond / ref).sum())
    np.testing.assert_allclose(joint.reshape((3, 4) + (1,) * 6) * chain * nu, p)
    overlap = (p * j / np.sqrt(chain)).sum()
    np.testing.assert_allclose(overlap, (np.sqrt(p * nu) * test.reshape(j.shape)).sum())
    assert overlap**2 <= norm2(np.sqrt(p).reshape(3, -1)) + 1e-12
    assert s[0] ** 14 <= overlap**2 * np.prod(moments) + 1e-12


if __name__ == "__main__":
    generator = np.random.default_rng(127)
    for size in (2, 3, 4, 5):
        counterexample(size)
    for _ in range(100):
        compare(
            generator.lognormal(size=(4, 3, 5)),
            generator.lognormal(size=(6, 5)),
            generator.dirichlet(np.ones(6)),
            generator.dirichlet(np.ones(3)),
        )
        six_rectangles(generator)
    print("CR127 passed 4 sharp controls, 100 positive kernels and 100 six-face tests")
