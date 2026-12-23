"""Round 179i finite identity checks. No Wilson spectral or scaling inference."""
from itertools import product
from math import comb

import numpy as np
from numpy.linalg import matrix_power as power


def kl(p, q):
    """Use the centered integrand also for nearly independent readings."""
    delta = (p - q) / q
    small = delta**2 * (1 / 2 - delta / 6 + delta**2 / 12 - delta**3 / 20)
    full = (1 + delta) * np.log1p(delta) - delta
    return np.sum(q * np.where(abs(delta) < 1e-3, small, full))


def information(p, i, j):
    """Information of axes i,j given all other axes."""
    q = p.sum(axis=i, keepdims=True) * p.sum(axis=j, keepdims=True)
    return kl(p, q / p.sum(axis=(i, j), keepdims=True))


def channel(p, kernel, *axes):
    for axis in axes:
        p = np.moveaxis(np.tensordot(p, kernel, axes=(axis, 0)), -1, axis)
    return p


def chain(eta):
    n, sign = np.array(list(product((-1., 1.), repeat=2))).T
    f = sign * (1 + eta * n) / np.sqrt(1 + eta**2)
    other = sign * (n - eta) / np.sqrt(1 + eta**2)
    modes = np.array([np.ones(4), f, n, other])
    eig = np.array([1., .8, .36, .27])
    kernel = (modes.T * eig) @ modes / 4
    proj = (n[:, None] == n).astype(float) / 2
    assert kernel.min() > 0 and np.max(abs(kernel.sum(axis=1) - 1)) < 1e-14
    return kernel, proj, f, n


def signs():
    kernel, proj, _, _ = chain(.12)
    j = 9
    norm = np.trace(power(kernel, 2 * j))
    norm0 = np.trace(proj @ power(kernel, 2 * j))
    c = 2 * norm0 / norm
    errors, forward, resolved, wrong = [], [], [], []
    for t in range(1, j + 1):
        open_path = np.einsum("xa,ay,yz->xayz", kernel, power(kernel, t - 1),
                              power(kernel, j - t))
        p = open_path * power(kernel, j)[:, None, None, :] / norm
        q = open_path * (proj @ power(kernel, j))[:, None, None, :] / norm0
        distances = []
        for law in (q, p):
            pair = law.sum(axis=(1, 3))
            distances.append(information(pair, 0, 1) -
                             information(channel(pair, proj, 1), 0, 1))
        if t > 1:
            for index, law in enumerate((q, p)):
                triple = law.sum(axis=3)
                cost = information(triple, 1, 2) - information(channel(triple, proj, 2), 1, 2)
                residual = abs(cost - previous[index] + distances[index])
                if index == 0:
                    forward.append(cost)
                    errors.append(residual)
                else:
                    wrong.append(residual)
            if t < j:
                resolved.append(information(p, 1, 2) - information(channel(p, proj, 2), 1, 2))
                assert resolved[-1] <= c * forward[-1] + 1e-14
                assert information(p, 1, 2) <= c * information(q, 1, 2) + 1e-14
                raw = information(q, 1, 2)
                orbit = information(channel(q, proj, 2, 3), 1, 2)
                errors.append(abs(raw - orbit - cost0(q, proj)))
        previous = distances
    assert max(errors) < 2e-14 and max(wrong) > 1e-5
    assert 0 < sum(resolved) <= c * sum(forward) <= 2 * np.log(2)
    print("signs: sum F, sum B, error, wrong closure", sum(forward), sum(resolved),
          max(errors), max(wrong))


def cost0(q, proj):
    def extra(p):
        return information(p, 1, 2) - information(channel(p, proj, 2), 1, 2)

    return extra(q.sum(axis=3)) - extra(q.sum(axis=2))


def displays():
    # The flat-sign amplitude varies on the neutral coordinate. Setting eta
    # to zero is the disconnected control in which its square is constant.
    axes = (0, 1, 2, 3)
    heat = .71 * np.eye(4) + .29 / 4
    for eta in (.12, 0.):
        kernel, proj, f, n = chain(eta)
        small = power(kernel, 2)
        u, p = circles(small)
        gap = kl(u, p) - kl(channel(u, proj, *axes), channel(p, proj, *axes))
        assert 0 < gap < 2 * np.log(2)
        d = 19
        k = power(kernel, d)
        u, p = circles(k)
        up, pp = circles(proj @ k)
        charged = np.outer(f, f)
        neutral = np.outer(n, n)
        c = charged**2 - 1
        square = -c[:, :, None, None] - c[None, None, :, :]
        estimates = []
        for a, b, h, rate in (
            (u, p, adjacent(charged), .8),
            (channel(u, proj, *axes), channel(p, proj, *axes),
             square if eta else adjacent(neutral), .8**2 if eta else .36),
            (up, pp, adjacent(neutral), .36),
        ):
            observed = kl(channel(a, heat, *axes), channel(b, heat, *axes))
            approx = np.mean(channel(h, heat, *axes)**2) * rate**(2 * d) / 2
            estimates.append(observed)
            assert abs(observed / approx - 1) < .01, (observed, approx)
        if eta:
            assert estimates[1] > 100 * estimates[2]
        else:
            assert abs(estimates[1] / estimates[2] - 1) < .01
        print("display entropy ordinary, hidden, projected", eta, *estimates)


def circles(k):
    u = np.einsum("ab,bc,cd,da->abcd", k, k, k, k)
    p = np.einsum("ab,cd->abcd", k**2, k**2)
    return u / u.sum(), p / p.sum()


def adjacent(f):
    return (f[None, :, :, None] + f[:, None, None, :] -
            f[:, :, None, None] - f[None, None, :, :])


def sphere(n):
    theta = np.pi * np.arange(1, n + 1) / (n + 1)
    return np.cos(theta), 2 * np.sin(theta)**2 / (n + 1)


def laplace():
    x, w = sphere(160)
    x = x[:, None, None]
    a = np.array([-1., 1.])[None, :, None]
    label = np.array([-1., 1.])[None, None, :]
    v = 3.2 * a + .9
    d = (1 + .73 * a * label) / 2
    p = w[:, None, None] * np.exp(v * x) * d
    p /= p.sum()
    b = p.sum(axis=1, keepdims=True) / p.sum(axis=(1, 2), keepdims=True)
    u = np.log(d / b)
    dv = ((p * v).sum(axis=1, keepdims=True) / p.sum(axis=1, keepdims=True)
          - (p * v).sum(axis=(1, 2), keepdims=True) / p.sum(axis=(1, 2), keepdims=True))
    fisher = (p * (1 - x**2) * dv**2).sum()
    wrong = (p * v**2 * (1 - x**2) * u).sum()
    lap = wrong - 3 * (p * v * x * u).sum()
    assert abs(fisher - lap) < 1e-13 and abs(wrong - lap) > .05
    print("sphere: Fisher, Laplace, omitted curvature", fisher, lap, wrong)


def delayed():
    # A positive continuous transition on S^3. Only the first coordinate x
    # enters. The eigenfunction 2x has squared gradient mean 3.
    x, w = sphere(16)
    r, shift, u, noise = .23, 1, 7, .87
    d = u + shift + 1
    k = (1 + 4 * r * np.outer(x, x)) * w
    reading = (1 + noise * np.outer(x, [-1., 1.])) / 2
    score = 4 * r * x[None, :] / (1 + 4 * r * np.outer(x, x))
    # Contract a closed path directly, keeping start, step one, pin and reports.
    p = np.einsum("xa,ay,yb,yh,hc,hz,zx->xazbc", k, power(k, u - 1), reading,
                  power(k, shift), reading, power(k, 2 * d - u - shift),
                  power(k, 2 * d), optimize=True)
    p /= p.sum()
    # Independent stationary calculation on just the marked segment.
    yz = np.einsum("y,yb,yh,hc->ybc", w, reading, power(k, shift), reading)
    values = []
    for axes in ((4,), (3,), ()):
        q = p.sum(axis=axes).reshape(len(x), len(x), len(x), -1)
        info = information(q, 1, 3)
        v = (q * score[:, :, None, None]).sum(axis=1)
        base = q.sum(axis=1)
        gradient = v / base - v.sum(axis=-1, keepdims=True) / base.sum(axis=-1, keepdims=True)
        force = np.sum(base * gradient**2 * (1 - x[:, None, None]**2))
        obs = yz.sum(axis=tuple(i - 2 for i in axes)).reshape(len(x), -1)
        visibility = np.sum(((2 * x) @ obs)**2 / obs.sum(axis=0))
        expected = visibility * np.array([.5 * (1 - r**2) * r**(2*u - 2), 3 * r**(2*u)])
        values.append((info, force, visibility))
        assert np.max(abs(np.array([info, force]) / expected - 1)) < 1e-5
    first, second, joint = np.array(values)
    loss = (joint - second) / first
    reverse = (joint - first) / first
    assert min(reverse) > .01 and np.ptp(loss) < 1e-6
    assert abs(loss[2] - reverse[2] - (1 - r**(2 * shift))) < 1e-13
    print("shift: loss information, force, prediction", *loss, "reverse", reverse[2])

def paths():
    # All m=8 paths with the endpoint schedules coupled by reflection.
    for h2, h4, jump in product(range(2), range(4), (2, 3)):
        y = 0
        edges = []
        for x in range(8):
            target = {1: h2, jump: h4, 8 - jump: h2, 7: 0}.get(x, y)
            step = 1 if target > y else -1
            for height in range(y, target, step):
                edges.append(((1, x, min(height, height + step)), step))
            y = target
            edges.append(((0, x, y), 1))
        assert y == 0 and len(set(e for e, _ in edges)) == len(edges)
        yield edges


def multiply(a, b):
    return np.r_[a[0] * b[0] - a[1:] @ b[1:],
                 a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:])]


def winding():
    trials = list(paths())
    support = sorted({e for word in trials for e, _ in word})
    counts = [sum(e in dict(word) for word in trials) for e in support]
    # Compare squared loads with explicit pair intersections.
    count = sum(len(set(dict(v)) & set(dict(w))) for v, w in product(trials, repeat=2))
    assert count == sum(k*k for k in counts)
    rng = np.random.default_rng(179)
    base = rng.normal(size=(len(support), 4))
    base[:, 0] += 18
    base /= np.linalg.norm(base, axis=1)[:, None]
    tangent = rng.normal(size=base.shape) / 4
    links = dict(zip(support, base))
    dirs = dict(zip(support, tangent))
    conj = np.array([1, -1, -1, -1])
    unit = np.array([1., 0., 0., 0.])
    order = 5
    coeffs = [comb(2*k, k) / 4**k for k in range(order)]

    def block(t):
        words = []
        for path in trials:
            word = unit
            for e, orientation in path:
                link = links[e] + t * dirs[e]
                word = multiply(word, link if orientation == 1 else conj * link)
            words.append(word)
        y = np.mean(words, axis=0)
        q = 1 - y @ y
        return y, q, y * np.polynomial.polynomial.polyval(q, coeffs)

    y, q, value = block(0.)
    assert 0 < q < .25 and np.linalg.norm(value - y / np.linalg.norm(y)) <= q**order
    # First two ambient derivatives from insertions on distinct edges.
    derivatives = np.zeros((2, 4))
    for word in trials:
        v0, v1, v2 = unit, np.zeros(4), np.zeros(4)
        for e, orientation in word:
            mask = conj if orientation < 0 else 1
            a, b = links[e] * mask, dirs[e] * mask
            v2 = multiply(v2, a) + 2 * multiply(v1, b)
            v1 = multiply(v1, a) + multiply(v0, b)
            v0 = multiply(v0, a)
        derivatives += np.array([v1, v2]) / len(trials)
    v1, v2 = derivatives
    t1, t2 = -2 * (y @ v1), -2 * (y @ v2 + v1 @ v1)
    p = np.polynomial.Polynomial(coeffs)
    expected = np.array([v1 * p(q) + y * p.deriv()(q) * t1,
                         v2 * p(q) + 2 * v1 * p.deriv()(q) * t1 +
                         y * (p.deriv(2)(q) * t1**2 + p.deriv()(q) * t2)])
    # Fourier extraction on a complex circle above the total polynomial degree.
    n, radius = 160, .1
    assert n > (2 * order - 1) * max(map(len, trials))
    values = [block(radius * np.exp(2j * np.pi * i / n))[2] for i in range(n)]
    actual = np.fft.fft(values, axis=0)[1:3] / n * np.array([[1/radius], [2/radius**2]])
    error = abs(actual - expected).max()
    assert error < 2e-11
    print("paths: squared loads, radial defect, derivative error", count / len(trials)**2, q, error)


if __name__ == "__main__":
    signs()
    laplace()
    delayed()
    displays()
    winding()
