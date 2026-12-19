"""Finite controls for round 67. These do not check the infinite-volume arguments."""
import os
import resource
from itertools import combinations, product
from math import log, sqrt

assert __debug__
assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS"):
    assert os.environ[key] == "1"
import numpy as np


def memory():
    # ru_maxrss on this Mac is in bytes.
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 1_500_000_000


def check(ok, message):
    memory()
    assert ok, message
    print("pass", message)


def moments(rng):
    # A step has 7 outcomes. Its label is sampled by a noisy 3-way channel.
    a = rng.normal(size=(7, 6))
    law = rng.uniform(size=7)
    law /= law.sum()
    kernel = rng.uniform(size=(7, 3))
    kernel /= kernel.sum(1, keepdims=True)
    post = law[:, None] * kernel
    weights = post.sum(0)
    post /= weights
    m = law @ a
    cov = (a - m).T @ (law[:, None] * (a - m))
    pred = post.T @ a - m
    raw = rng.normal(size=(7, 1)) + a @ a.T
    centered = raw - (raw @ law)[:, None] - law @ raw + law @ raw @ law
    mixed = law @ (centered**2) @ law
    price = (post.T @ centered)**2 @ law
    check(abs(mixed - np.trace(cov @ cov)) < 1e-12
          and np.max(abs(price - ((pred @ cov) * pred).sum(1))) < 1e-12
          and abs(law @ (raw**2) @ law - mixed) > .01,
          "VA67 both conditional projections and failure without centering")
    joint = (post * weights) @ post.T
    gain = (joint * raw).sum() - law @ raw @ law
    check(abs(gain - weights @ (pred**2).sum(1)) < 1e-12,
          "LT67 true duplicate step changes the cross term by prediction energy")


def torus():
    # Flat two-torus weighted divergence. The derivative is nonsymmetric.
    x, y = np.meshgrid(np.arange(64) * (2*np.pi/64), np.arange(64) * (2*np.pi/64))
    w = np.exp(.4*np.cos(x-y) + .7*np.sin(x))
    v, u = np.sin(x)+np.cos(y), .3*np.cos(x+y)
    a, b, c = np.cos(x), -np.sin(y), -.3*np.sin(x+y)
    div = a + c - .4*np.sin(x-y)*(v-u) + .7*np.cos(x)*v
    curv = .4*np.cos(x-y)*(v-u)**2 + .7*np.sin(x)*v**2
    true = a*a + 2*b*c + c*c + curv
    wrong = a*a + b*b + 2*c*c + curv
    check(abs((w*(div**2-true)).mean()) < 1e-12
          and (w*(wrong-div**2)).mean() > .1,
          "WA67 divergence identity uses the trace of the square")
    t = .08
    jac = (1+t*a)*(1+t*c)-t*t*b*c
    moved = np.exp(.4*np.cos(x-y+t*(v-u)) + .7*np.sin(x+t*v))
    check(jac.min() > 0 and abs((moved*jac-w).mean()) < 1e-12
          and abs((moved*((1+t*a)*(1+t*c))-w).mean()) > 1e-7,
          "LT67 substitution with both off-diagonal derivatives")


def mul(a, b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],
                 a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:], b[1:])]


def inv(a):
    return a * [1, -1, -1, -1]


def rotation(x):
    return np.r_[np.cos(np.linalg.norm(x)), np.sinc(np.linalg.norm(x)/np.pi)*x]


def unit(rng):
    v = rng.normal(size=4)
    return v / np.linalg.norm(v)


def signs(rng):
    x, a, g, prev = (unit(rng) for _ in range(4))
    e = mul(a, inv(x))[1:]
    old = mul(mul(mul(g, x), inv(g)), inv(prev))
    old_e = mul(mul(inv(g), old), g)[1:]

    def odd(z):
        return mul(a, inv(z))[0] - mul(mul(mul(g, z), inv(g)), inv(prev))[0]

    h = 1e-5
    fd = np.array([(odd(mul(rotation(h*v), x))-odd(mul(rotation(-h*v), x)))/(2*h)
                   for v in np.eye(3)])
    check(np.linalg.norm(fd-e-old_e) < 1e-9 and np.linalg.norm(fd-e+old_e) > .1
          and np.linalg.norm(fd-e-old[1:]) > .1,
          "SH67 reversed temporal link needs its sign and adjoint")
    # The two large insertions share a generator up to a bounded difference.
    v = np.array([0., 1., 0.])
    u = np.array([1., 0., 0.])
    ratios = []
    for size in (8, 16, 32, 64):
        eps = size**-3
        y = mul(rotation(eps*size*u), rotation(-eps*(size*u-v)))
        ratios.append(np.linalg.norm(y[1:]/eps-v)/(size*eps))
    check(min(ratios) > .9 and max(ratios) < 1.1,
          "HT67 paired long insertions leave a mixed quadratic term")


def hodge(rng):
    # Difference operators constructed by incidence, on a small periodic grid.
    n = 12
    shape = (n,)*4

    def forms(rank):
        return list(combinations(range(4), rank))

    def d(f, rank):
        return {q: sum((-1)**i * (np.roll(f[key], -1, j)-f[key])
                       for i, j in enumerate(q) for key in [q[:i]+q[i+1:]])
                for q in forms(rank+1)}

    def adj(f, rank):
        out = {q: np.zeros(shape) for q in forms(rank-1)}
        for q, v in f.items():
            for i, j in enumerate(q):
                out[q[:i]+q[i+1:]] += (-1)**i*(np.roll(v, 1, j)-v)
        return out

    g = np.zeros(shape)
    g[:3] = rng.normal(size=(3, n, n, n))
    g[-2:] = g[1:3][::-1]
    g[0] += 1
    pair = g+np.roll(g, -1, 0)
    H = {q: np.zeros(shape) for q in forms(2)}
    H[0, 2] = pair
    h, l = adj(H, 2), d(H, 2)
    check(all(np.max(abs(h[j,][0])) == 0 for j in (1, 2, 3))
          and np.max(abs(g[-1]-g[0])) > .1,
          "SH67 paired Green sources remove all pinned variations")
    for f in (h, l):
        for v in f.values():
            v[n//2:] = 0
    x, y = d(h, 1), adj(l, 3)
    got = {q: x[q]+y[q] for q in x}
    want = {q: np.zeros(shape) for q in x}
    want[0, 2][:n//2] = sum(2*pair-np.roll(pair, 1, j)-np.roll(pair, -1, j)
                             for j in range(4))[:n//2]
    spatial = {(j,): np.zeros(shape) for j in range(4)}
    spatial[2,][0] = pair[0]
    curl = d(spatial, 1)
    for q in forms(2):
        if 0 not in q:
            want[q][0] = curl[q][0]
    check(max(np.max(abs(got[q]-want[q])) for q in x) < 1e-12
          and np.max(abs(got[1, 2][0]+curl[1, 2][0])) > 1.,
          "KL67 half-space identity retains the positive bottom curl")

def precision(rng):
    n, width = 32, 12
    rows = np.arange(n)
    dist = abs(rows[:, None]-rows)
    dist = np.minimum(dist, n-dist)
    a = 2.*np.eye(n)-.35*(dist == 1)-.1*(dist == 2)
    weight = np.maximum(0, 1-dist/width)
    pre = a / np.where(weight > 0, weight, 1.)
    good, wrong, rotated = (np.zeros_like(a) for _ in range(3))
    for i in rows:
        take = np.ix_((i+rows[:width]) % n, (i+rows[:width]) % n)
        signs = rng.choice([-1., 1.], size=width)
        good[take] += pre[take]/width
        wrong[take] += a[take]/width
        rotated[take] += pre[take]*np.outer(signs, signs)/width
    check(np.max(abs(good-a)) < 1e-12 and np.max(abs(wrong-a)) > .01
          and np.linalg.eigvalsh(rotated).min() >= np.linalg.eigvalsh(pre).min()-1e-12,
          "KL67 window compensation and rotated precision lower bound")


def tree():
    for n in (2, 4, 8, 16):
        par = {}
        levels = [1 << j for j in reversed(range(n.bit_length()-1))]
        for point in product(range(n), repeat=3):
            x = [0]*3
            for level in levels:
                for j in range(3):
                    if point[j] & level:
                        for _ in range(level):
                            old = tuple(x)
                            x[j] += 1
                            if par.setdefault(tuple(x), old) != old:
                                raise AssertionError("inconsistent ancestors")
            assert tuple(x) == point
        assert len(par) == n**3-1
        scale = np.array([min(n, 2*((j+1) & -(j+1))) for j in range(n)])
        for shift in range(n):
            repeated = (scale*np.roll(scale, shift)).mean()*scale.mean()
            assert repeated <= 4*n*(1+log(n, 2))
    check(True, "HT67 dyadic paths are a tree and shifted seam counts obey the bound")


def logdet(a):
    return 2*np.log(np.diag(np.linalg.cholesky(a))).sum()


def inverse(a):
    values, basis = np.linalg.eigh(a)
    assert values.min() > 0
    return (basis / values) @ basis.T


def entropy(rng):
    n = 8
    root = rng.normal(size=(n, n))
    noise = np.diag(np.arange(1, n+1))
    cov = root@root.T + noise
    exact = .5*(logdet(cov)-logdet(noise))
    trial = inverse(cov) + .01*rng.normal(size=(n, n))
    error = inverse(noise)-trial-trial.T+trial@cov@trial.T
    check(0 < exact < np.sqrt(cov.diagonal()*error.diagonal()).sum(),
          "HT67 Gaussian information with nonsymmetric affine trial")
    for n in (8, 32, 128):
        v = np.ones(n)/sqrt(n)
        cov = np.eye(n)+(n-1)*np.outer(v, v)
        noise = cov - n/2*np.outer(v, v)
        exact = .5*(logdet(cov)-logdet(noise))
        residual = inverse(noise) @ (cov-noise) @ inverse(cov)
        assert abs(exact-.5*log(2)) < 1e-11
        assert np.max(abs(n*n*residual.diagonal()-1)) < 1e-9
    check(True, "one shared Gaussian mode saturates the square-root power")


if __name__ == "__main__":
    rand = np.random.default_rng(671219)
    moments(rand)
    torus()
    signs(rand)
    hodge(rand)
    precision(rand)
    tree()
    entropy(rand)
    memory()
    print("finite controls only")
