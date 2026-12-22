"""Finite controls for round 158i. Run under the lane numeric lock."""
import itertools
import math
import os
import resource
import sys

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
            "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    if os.environ.get(key) != "1":
        raise RuntimeError(f"set {key}=1")
priority = os.getpriority(os.PRIO_PROCESS, 0)
if priority < 10:
    priority = os.nice(10 - priority)
if priority < 10 or not __debug__:
    raise RuntimeError("require nice at least 10 and enabled assertions")

import numpy as np


def peak():
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    size = rss if sys.platform == "darwin" else rss * 1024
    if size >= 2_000_000_000:
        raise MemoryError(size)
    return size


def pinned(theta):
    """CT (6),(8) from dense site matrices, one complex channel."""
    n = 4
    vol = n**4
    unit = np.eye(vol)
    shift = [np.roll(unit.reshape((n,)*4 + (vol,)), -1, axis=i)
             .reshape(vol, vol) for i in range(4)]
    const = np.kron(np.eye(4), np.ones((vol, 1))) / math.sqrt(vol)
    grad = np.vstack([p - unit for p in shift])
    full, _ = np.linalg.qr(np.column_stack([grad[:, 1:], const]), mode="complete")
    basis = full[:, vol + 3:]
    diff = [np.exp(1j * a / n) * p - unit for a, p in zip(theta, shift)]
    matrix = np.column_stack([np.vstack(diff)[:, 1:], const, basis])
    singular = np.linalg.svd(matrix, compute_uv=False)
    print("volume matrix", matrix.shape, "extremal singular values", singular[[0, -1]])
    assert singular[-1] > 1e-4
    log_j = np.log(singular).sum()
    blocks = np.split(basis, 4)
    curl = np.vstack([diff[i] @ blocks[j] - diff[j] @ blocks[i]
                      for i, j in itertools.combinations(range(4), 2)])
    values = np.linalg.eigvalsh(curl.conj().T @ curl)
    assert values[0] > 1e-4
    log_l = 0.5 * np.log(values).sum()
    product = math.fsum(math.log(sum(4*math.sin((2*math.pi*i + a)/(2*n))**2
                                      for i, a in zip(k, theta)))
                        for k in itertools.product(range(n), repeat=4) if any(k))
    residual = log_j + 0.5 * math.log(vol) - log_l + product
    assert abs(residual) < 2e-9
    print("pinned", theta, "residual", residual,
          "without pin volume", residual - 0.5 * math.log(vol), "peak", peak())


def rot(v):
    """Rotate the first axis along the vector v in its tangent plane."""
    a = np.zeros((len(v)+1,)*2)
    a[1:, 0], a[0, 1:] = v, -v
    r = np.linalg.norm(v)
    if r == 0:
        return np.eye(len(a))
    return np.eye(len(a)) + a * (math.sin(r)/r) + a @ a * (2*math.sin(r/2)**2/r**2)


def svd_map(t):
    out = np.zeros((3, 4))
    out[0, 0] = t[0]
    out[1:, 1:] = t[6:].reshape(2, 3) / t[0]
    return (rot(t[1:3]) @ out @ rot(t[3:6]).T).ravel()


def check_svd():
    t = np.array([1.7, 0, 0, 0, 0, 0, 0.1, 0.4, -0.7, 0.5, 1.3, 0.9])
    step = 1e-5
    mat = np.array([(svd_map(t+step*v)-svd_map(t-step*v))/(2*step)
                    for v in np.eye(12)])
    z = t[6:].reshape(2, 3)
    formula = np.linalg.det(np.eye(2) - z @ z.T/t[0]**4) / t[0]
    err = abs(abs(np.linalg.det(mat)) - formula)
    assert err < 1e-9
    # Direct quadrature on the four longest-column sectors, versus LC (2).
    points, weights = np.polynomial.legendre.leggauss(32)
    sector = math.fsum(wi * wj * wk / (1 + i*i + j*j + k*k)**2
                       for (i, wi), (j, wj), (k, wk) in
                       itertools.product(zip(points, weights), repeat=3))
    coeff = 4 * 4*math.pi * (math.pi/2)**3 * sector
    assert abs(coeff/(math.pi**6/2)-1) < 1e-12
    print("local singular Jacobian error", err, "log coefficient", coeff,
          "Wilson normalized", 16 * coeff/4/(2*math.pi**2)**4)


def mul(a, b):
    x, y = a[..., 1:], b[..., 1:]
    return np.concatenate([a[..., :1]*b[..., :1] - (x*y).sum(-1, keepdims=True),
                           a[..., :1]*y + b[..., :1]*x + np.cross(x, y)], axis=-1)


def action_test():
    """Direct quaternion products against the action through cubic order."""
    rng = np.random.default_rng(158)
    n = 4
    y = rng.standard_normal((4, n, n, n, n, 3))
    y -= y.mean(axis=(1, 2, 3, 4), keepdims=True)
    # This Taylor identity holds on arbitrary variations, even off the slice.
    q = rng.standard_normal((4, 1, 1, 1, 1, 4))
    q[..., 0] += 5
    q /= np.linalg.norm(q, axis=-1, keepdims=True)
    r = np.linalg.norm(y, axis=-1, keepdims=True)
    pure = np.concatenate((np.zeros_like(r), y), axis=-1)
    u = [np.broadcast_to(q, pure.shape), mul(pure, q), -0.5*r*r*q,
         -r*r*mul(pure, q)/6]

    def two_paths(a, b):
        return np.stack([mul(a[i], np.roll(b[j], -1, axis=i))
                         - mul(a[j], np.roll(b[i], -1, axis=j))
                         for i, j in itertools.combinations(range(4), 2)])

    terms = [sum(two_paths(u[j], u[k-j]) for j in range(k+1)) for k in range(4)]
    assert abs(np.sum(terms[0]*terms[1])) < 1e-10
    coef = [0.5 * sum(np.sum(terms[j] * terms[k-j]) for j in range(k+1))
            for k in range(4)]
    assert abs(coef[-1]) > 1e-5
    errors = []
    for h in (0.02, 0.01, 0.005):
        links = mul(np.concatenate([np.cos(h*r), y*np.sin(h*r)/r], axis=-1), q)
        exact = 0.5 * np.sum(two_paths(links, links)**2)
        errors.append(abs(exact - sum(c*h**j for j, c in enumerate(coef))))
    ratios = [a/b for a, b in zip(errors, errors[1:])]
    assert all(15.5 < k < 16.5 for k in ratios)
    print("noncommuting expansion cubic", coef[-1], "quartic error ratios", ratios)


def logdet(t, x, s):
    # Raw four-dimensional product, summed in slices.
    def mu(n):
        return 4*np.sin(math.pi*np.arange(n)/n)**2
    a = mu(x)[:, None, None] + mu(s)[None, :, None] + mu(s)[None, None, :]
    return math.fsum(float(np.log((a+v).ravel()[int(v == 0):]).sum()) for v in mu(t))


def thermal(t, x, s):
    def half(n):
        return np.sin(math.pi*np.arange(n)/n)**2
    a = half(x)[:, None, None] + half(s)[None, :, None] + half(s)[None, None, :]
    return -np.log1p(-np.exp(-2*t*np.arcsinh(np.sqrt(a.ravel()[1:])))).sum()


def shape(f):
    return (21*math.log(2)-4.5*math.log(3)
            + 6*(f(3, 0.5)-3*f(1, 0.5)+4*f(0.5, 1)-2*f(1, 1)))


def check_shape():
    p = np.arange(-20, 21, dtype=float)**2

    def limit(t, a):
        r = np.sqrt(p[:, None, None]/a**2 + p[None, :, None] + p[None, None, :])
        return -np.log1p(-np.exp(-2*math.pi*t*r[r > 0])).sum()

    target = shape(limit)
    print("shape continuum cube radius 20", target)
    last = math.inf
    for s in (8, 16, 32, 64):
        h = s//2
        direct = (1.5*math.log(0.75)
                  - 3*(logdet(h, s, s)+logdet(h, 3*s, s)-2*logdet(s, s, s)))
        modes = shape(lambda t, a: thermal(int(t*s), int(a*s), s))
        assert abs(direct - modes) < 1e-6
        assert abs(modes - target) < last
        last = abs(modes - target)
        print("side", s, "shape", modes, "direct error", direct - modes)


if __name__ == "__main__":
    print("nice", priority, "numpy", np.__version__)
    pinned((0.,)*4)
    pinned((3.31, -3.25, 0.75, -0.1))
    check_svd()
    action_test()
    check_shape()
    print("peak bytes", peak())
