"""Small controls for MK, GC, FC, PT and VM. Run with -B -W error."""
from itertools import product
import os
import sys

from check156i import Box, memory, expq, mul, inv, np, scipy, lsmr


def spin():
    # Two consecutive diagonal layers with spin weight 2 for equality as in OD155i.
    # Every marked bond and all matrix operations through the powers are integral.
    x = np.array(list(product((-1, 1), repeat=4)))
    y = x[:, None, :]
    same = (y == x).sum(2) + (y == np.roll(x, 1, axis=1)).sum(2)
    c = np.left_shift(1, same).astype(object)
    d = c @ c.T
    i = np.eye(len(x), dtype=int).astype(object)
    u = (y == np.roll(x, 1, axis=1)).all(axis=2).astype(object)
    v = u @ u
    odd = i - v
    assert np.array_equal(v @ v, i) and np.array_equal(d @ u, u @ d)
    m = (c * ((x[:, 0] - x[:, 2]) // 2)[None, :]) @ c.T
    assert np.array_equal(v @ m @ v, -m)
    powers = [i]
    for _ in range(32):
        powers.append(powers[-1] @ d)

    def tr(a):
        return int(np.trace(a))

    h = 16
    delta, long = tr(odd @ powers[h//2]), tr(powers[2*h])
    costs = []
    for a in (7, 8, 9):
        left, right = powers[a-1], powers[h-a-1]
        e1 = tr(odd @ left @ m @ right @ m.T)
        e2 = tr(left @ m @ odd @ right @ m.T)
        assert 0 < e1**3 <= 2 * delta**2 * long
        assert 0 < e2**3 <= 2 * delta**2 * long
        assert e1 + e2 == 2*tr(left @ m @ right @ m.T)
        assert (e1 == e2) == (a == 8)
        assert tr(odd @ left @ m @ right @ (-m.T)) == -e1
        costs.append(e1 / e2)
    n, gap = 16, 2
    z, zodd = tr(powers[n]), tr(odd @ powers[n]) // 2
    kernels = [m]
    for _ in range(3):
        kernels.append(u @ kernels[-1] @ u.T)
    gram = np.array([[tr(powers[gap] @ a @ powers[n-2-gap] @ b.T)
                      for b in kernels] for a in kernels], dtype=object)
    value = gram[0, 0]
    assert 0 < value**n <= 2**n * zodd**gap * z**(n-gap)
    assert value > 2*zodd  # charging the full thermal exponent is false
    assert np.array_equal(gram, value*(np.eye(4, dtype=int).astype(object)
                                       - np.roll(np.eye(4, dtype=int), 2, axis=1)))
    print("cut ratios", costs, "odd fraction", zodd / z, "short return", value / z)
    spectrum = np.fft.fft((gram[0]/value).astype(float))
    assert np.allclose(spectrum, [0., 2., 0., 2.])
    print("translation spectrum", spectrum.tolist())
    memory()


def relative(rng):
    box = Box(2)
    free = ~box.wall
    d = box.d[:, free]
    sites = list(product(range(-1, 2), repeat=4))
    grad = np.zeros((len(free), len(sites)))
    for col, x in enumerate(sites):
        for k in range(4):
            left = tuple(z - (j == k) for j, z in enumerate(x))
            grad[box.idx[x, k], col] = -1
            grad[box.idx[left, k], col] = 1
    grad = grad[free]
    assert not (d @ grad).any()
    laplace = (d.T @ d).toarray() + grad @ grad.T
    green = np.linalg.inv(laplace)
    cov = green - (green @ grad) @ (green @ grad).T
    assert np.linalg.norm(cov @ grad) < 1.e-12
    assert np.max((cov*cov - green*green).sum(1)) < 1.e-12
    assert np.linalg.norm((d @ cov) - (d @ green)) < 1.e-12
    test = rng.normal(size=d.shape[0])
    rhs = d.T @ test
    proj = d @ (cov @ rhs)
    ls = lsmr(d, test, atol=1.e-14, btol=1.e-14, maxiter=1000)
    err = np.linalg.norm(proj - d @ ls[0])
    assert err < 1.e-10 and np.linalg.norm(proj - test) > 1.
    assert abs(proj @ (proj-test)) < 1.e-10
    print("relative dimensions", d.shape, "curl error", err,
          "largest squared row", float((cov*cov).sum(1).max()))

    def cubic(logs):
        a, b, c, e = (logs[idx] for idx in box.loop.T)
        q = np.cross(a, b) - np.cross(a+b, c) - np.cross(a+b-c, e)
        return float((q * (a+b-c-e)).sum())

    def mixed(t, z):
        return (cubic(t+z)+cubic(t-z)-2*cubic(t))/2

    t = rng.normal(size=(len(free), 3))
    eta = rng.normal(size=(len(free), 3))
    zero = max(abs(mixed(t, col[None, :] * eta[:, :1])) for col in np.eye(3))
    full = abs(mixed(t, eta))
    assert zero < 1.e-9 and full > .001
    print("one-color contraction", zero, "mixed", full)
    memory()


def two_faces(rng):
    # Two neighboring 23 plaquettes, the second transported back along axis 2.
    edges = [(0, 1), (1, 2), (3, 2), (0, 3), (1, 4), (4, 5), (2, 5)]
    u = expq(rng.normal(size=(7, 3)))
    g = expq(rng.normal(size=(6, 3)))
    transformed = np.array([mul(mul(g[i], h), inv(g[j])) for h, (i, j) in zip(u, edges)])

    def value(f, wrong=False):
        a, b, c, d, e, l, k = f
        p = mul(mul(a, b), inv(mul(d, c)))
        q = mul(mul(e, l), inv(mul(b, k)))
        if not wrong:
            q = mul(mul(a, q), inv(a))
        return np.sinc(np.linalg.norm((p-q)[1:])/np.pi)

    error = abs(value(u)-value(transformed))
    fail = abs(value(u, True)-value(transformed, True))
    assert error < 2.e-14 and fail > 1.e-4
    print("transported error", float(error), "untransported", float(fail))


def diagonal_covariance(size):
    # Second difference of a single face along axis 2. Evaluate the full 4D
    # Fourier sum and sum out its normal frequency by a signed image series.
    p = 2*np.pi*np.arange(size)/size
    sym = 4*np.sin(p/2)**2
    nu = sym[:, None]+sym[None, :]
    weight = nu * sym[:, None]**2
    denom = nu[:, :, None, None] + nu[None, None, :, :]
    denom[0, 0, 0, 0] = 1.
    symbol = weight[None, None, :, :] / denom
    phases = p[:, None]+p[None, :]
    result = []
    for q in (1, 2, 3):
        actual = (symbol * np.cos(q*phases)[:, :, None, None]).mean()
        other = 0.
        missing = 0.
        for j, theta in enumerate(p):
            a, b = 4+nu, 4*np.cos(theta/2)
            disc = np.sqrt((a-b)*(a+b))
            disc[0, 0] = 1.
            z = b/(a+disc)
            sign = (-1)**j
            right = (z**(2*q)+sign*z**(size-2*q))/(1-sign*z**size)
            wrong = (z**(2*q)+z**(size-2*q))/(1-z**size)
            other += (weight*right/disc).mean()/size
            missing += (weight*wrong/disc).mean()/size
        assert 0 < actual and abs(actual-other) < 2.e-14
        assert missing-other > 1.e-13
        result.append([float(actual), float(abs(actual-other)), float(missing-other)])
    print("Fourier size", size, "value, error, missing sign", result)
    memory()


if __name__ == "__main__":
    print("versions", sys.version.split()[0], np.__version__, scipy.__version__,
          "nice", os.getpriority(os.PRIO_PROCESS, 0))
    random = np.random.default_rng(1561)
    spin()
    relative(random)
    two_faces(random)
    for length in (16, 24, 32):
        diagonal_covariance(length)
    print("peak bytes", memory())
