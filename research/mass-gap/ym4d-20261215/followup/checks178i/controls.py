"""Finite algebra checks for 178i. No test establishes the estimates or a gap."""

from itertools import product
from math import log

import numpy as np


def normed(p):
    return p / p.sum()


def kl(p, q):
    return float(np.sum(p * np.log(p / q)))


def mutual(p):
    p = normed(p)
    return kl(p, p.sum(1)[:, None] * p.sum(0))


def given_first(p):
    p = normed(p)
    return sum(row.sum() * mutual(row) for row in p)


def orientation():
    # Simultaneous inversion acts at the end of two parallel binary edges.
    x = np.array(list(product([-1, 1], repeat=2)))
    d = np.exp(0.19 * x.prod(1))
    h = d[:, None] * np.exp(0.86 * x @ x.T) * d
    proj = (np.eye(4) + np.eye(4)[::-1]) / 2
    t = h @ proj
    power = np.linalg.matrix_power
    lag, period = 3, 6
    assert np.max(abs(h @ proj - proj @ h)) < 1e-13

    def law(kernel, i, end):
        return normed(power(kernel, i) * power(end, period - i).T)

    def triple(kernel, end):
        return normed(kernel[:, :, None] * power(kernel, lag - 1)[None, :, :]
                      * power(end, period - lag).T[:, None, :])

    def excess(i):
        r, p = law(h, i, t), law(t, i, t)
        assert abs(kl(r, p) - (mutual(r) - mutual(p))) < 1e-13
        return kl(r, p)

    u, raw = triple(h, t), triple(t, t)
    fwd = given_first(u) - given_first(raw)
    reverse = given_first(u.swapaxes(0, 1)) - given_first(raw.swapaxes(0, 1))
    wrong = given_first(triple(h, h).swapaxes(0, 1)) - given_first(raw.swapaxes(0, 1))
    identity = abs(fwd - excess(lag - 1) + excess(lag))
    heat = np.trace(power(h, period)) / np.trace(power(t, period))
    ratio = power(h, lag) / power(t, lag)
    error = abs(heat - np.sum(law(t, lag, t) * ratio**2))
    assert fwd > 0 and 0 < excess(lag) < log(heat)
    assert max(identity, abs(reverse), error) < 1e-12 and abs(wrong) > 1e-5
    print("RO forward, max error, reverse without projection",
          fwd, max(identity, abs(reverse), error), wrong)


def exchange():
    # Three time-inhomogeneous steps in one tube. Restriction and thinning differ.
    mats = [np.array([[3., 2.], [1., 5.]]), np.array([[7., 1.], [2., 3.]]),
            np.array([[5., 3.], [1., 4.]])]
    swap = [0, 2, 1, 3]
    bridge = np.linalg.multi_dot(mats)
    straight = np.kron(bridge, bridge)
    rest, wrong = np.eye(4), np.eye(4)
    pieces = []
    for k in mats:
        j = k * np.array([[0.82, 0.75], [0.57, 0.9]])
        pair, g = np.kron(k, k), np.kron(j, j)
        q = np.minimum(g, g[:, swap])
        rest = rest @ (pair - q)
        wrong = wrong @ (pair - g)
        pieces.append((pair, q))
    success, failed = straight - rest, straight - wrong
    assert np.all(success == success.clip(min=0))
    assert np.max(abs(success - success[:, swap])) < 1e-10
    bad = np.max(abs(failed - failed[:, swap]))
    assert bad > 1
    # Two-sided success cancels the center difference at fixed exterior caps.
    left = pieces[0][1]
    (k1, q1), (k2, q2) = pieces[1:]
    right = k1 @ k2 - (k1 - q1) @ (k2 - q2)
    center = np.diag([0., 1., -1., 0.])
    assert np.max(abs(left @ center @ right)) < 1e-10

    # Two coupled caps, each spanning two tubes. Enumerate four cap pairs.
    other = np.array([[4., 1.], [3., 6.]])
    p = normed(np.kron(bridge, other) * np.array([2., 1., 3., 7.])[:, None]
               * np.array([5., 1., 1., 4.]))
    prod = p.sum(1)[:, None] * p.sum(0)
    target = 2 * (kl(p, prod) + kl(prod, p))
    price = 0.
    for a, b, c, d in product(range(4), repeat=4):
        for r, mat in [(2, bridge), (1, other)]:
            i, j, k, l = ((z // r) % 2 for z in (a, b, c, d))
            price += p[a, b] * p[c, d] * log(
                mat[i, j] * mat[k, l] / (mat[i, l] * mat[k, j]))
    assert abs(price - target) < 1e-12 and kl(prod, p) > 0.01
    print("SC/VS cap error, missed reverse cost, unthinned asymmetry",
          abs(price - target), 2 * kl(prod, p), bad)


def grids():
    # Exact noisy observations, with a common left and right reading.
    path = np.zeros((2,) * 4)
    for x, y, z, w in product(range(2), repeat=4):
        for i, j in product(range(2), repeat=2):
            seq = np.array([x, i, j, w])
            path[x, y, z, w] += (0.5 * np.prod(np.where(np.diff(seq), 0.08, 0.92))
                                  * (0.998 if i == y else 0.002)
                                  * (0.995 if j == z else 0.005))
    assert abs(path.sum() - 1) < 1e-14
    signal = mutual(path.sum((1, 2)))
    first = given_first(path.sum(2).swapaxes(0, 1))
    second = given_first(path.sum(0).swapaxes(0, 1))
    shared = mutual(path.sum((0, 3)))
    assert shared >= signal - first - second > 0
    triple = path.sum(3)
    b, c = mutual(triple.sum(2)), mutual(triple.sum(1))
    loss = given_first(triple.transpose(2, 0, 1))
    extra = given_first(triple.swapaxes(0, 1))
    assert abs(loss - b + c - extra) < 1e-13 and extra > 1e-6
    print("GW signal, shared, omitted term in loss", signal, shared, extra)


def quaternion(a, b):
    return np.r_[a[0]*b[0] - a[1:] @ b[1:],
                 a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])]


def conjugate(a):
    return a * np.array([1., -1., -1., -1.])


def curl():
    rng = np.random.default_rng(1307)

    def unit():
        v = rng.standard_normal(4)
        return v / np.linalg.norm(v)

    errors, bounds = [], []
    for _ in range(40):
        g = [unit() for _ in range(4)]
        frames = [0.99 * x + 0.01 * unit() for x in g]
        edges = [quaternion(quaternion(conjugate(g[i]), g[(i+1) % 4]),
                            (q := np.r_[1., 0.02 * rng.standard_normal(3)])
                            / np.linalg.norm(q)) for i in range(4)]
        total = np.zeros(3)
        hol = np.array([1., 0., 0., 0.])
        ds = []
        for i, edge in enumerate(edges):
            nxt = frames[(i+1) % 4]
            m = quaternion(frames[i], edge)
            ds.append(np.linalg.norm(m - nxt))
            total += quaternion(m, conjugate(nxt))[1:]
            hol = quaternion(hol, edge)
        b = quaternion(quaternion(frames[0], hol), conjugate(frames[0]))[1:]
        errors.append(np.linalg.norm(b - total))
        bounds.append(sum(ds[i]*ds[j] for i in range(4) for j in range(i)))
    ratios = np.array(errors) / np.array(bounds)
    assert np.min(ratios) > 0 and np.max(ratios) <= 1 + 1e-12
    print("WK largest curl error / chord product bound", max(ratios))


def maxwell():
    # Direct four-dimensional Fourier inversion versus the time Green recurrence.
    n = 24
    p = 2 * np.pi * np.fft.fftfreq(n)
    q = np.exp(1j*p) - 1
    q0, q1, q2, q3 = [q.reshape((1,)*i + (n,) + (1,)*(3-i)) for i in range(4)]
    spatial = abs(q1)**2 + abs(q2)**2 + abs(q3)**2
    denom = abs(q0)**2 + spatial
    denom.flat[0] = 1.
    bb = np.fft.ifftn((abs(q1)**2 + abs(q2)**2) / denom).real
    dd = np.fft.ifftn(abs(2 + q0)**2 * (abs(q0)**2 + abs(q1)**2) / denom).real
    bd = np.fft.ifftn(-q2*q0.conj()*(2 + q0)*np.exp(1j*p)[None, None, :, None]
                      / denom).real
    assert abs(bd[0, 0, 0, 0]) < 1e-14
    om = np.arccosh(1 + spatial / 2)
    om.flat[0] = 1.

    def mag(t):
        periodic = (np.exp(-t*om) + np.exp(-(n-t)*om)) / (1-np.exp(-n*om))
        return np.mean((abs(q1)**2 + abs(q2)**2) * periodic / (2*np.sinh(om)))

    seq, err = [], 0.
    for t in range(2, 11):
        # The zero Fourier mode in the finite projection is absent.
        elec = -2*mag(t) - mag(t-1) - mag(t+1) - 4/n**4
        err = max(err, abs(mag(t) - bb[t, 0, 0, 0]), abs(elec - dd[t, 0, 0, 0]))
        seq.append(-3*(bb[t, 0, 0, 0]*dd[t, 0, 0, 0]
                       + bd[t, 0, 0, 0]*bd[-t, 0, 0, 0]))
    assert err < 1e-13 and min(seq) > 0 and np.min(np.diff(np.log(seq), 2)) > 0
    print("SH time inversion error, minimum signed Wick correlation", err, min(seq))


def shear():
    # Round S^3 reference with x density exp(h*x0) and iid neighbors given x
    # tilted by k*x. A binary mark has conditional mean eta*a1.
    k, h, eta, tau = 1.35, 0.69, 0.78, 0.02
    theta = np.pi * np.arange(1, 81) / 81
    u = np.cos(theta)
    haar = np.sin(theta)**2
    neighbor = normed(haar * np.exp(k*u))
    mu = neighbor @ u
    alpha = neighbor @ (1-u**2) / 3
    z, w = np.polynomial.legendre.leggauss(24)
    x = u[:, None]
    y = np.sin(theta)[:, None] * z
    prob = normed(haar[:, None] * np.exp(h*x) * w)
    ex, ey2 = np.sum(prob*x), np.sum(prob*y*y)
    null = k*eta*alpha*ex - h*eta*mu*ey2
    gain = 2*k*eta*alpha*ex - h*eta*mu*ey2
    exp_mean = 0.
    for sign in (-1., 1.):
        c, s = np.cos(tau), sign*np.sin(tau)
        xx, yy = c*x - s*y, s*x + c*y
        exp_mean += np.sum(prob * np.exp(h*(xx-x)) * (1+sign*eta*mu*yy)/2)
    log_change = (np.cos(tau)-1)*(2*k*mu + h*ex) + np.sin(tau)*gain
    assert abs(exp_mean-1) < 1e-13 and abs(null) < 1e-13
    assert abs(gain-k*eta*alpha*ex) < 1e-13 and log_change > 1e-4
    print("SH reference mean error, unpaired derivative, duplicate gain, log change",
          abs(exp_mean-1), null, gain, log_change)


if __name__ == "__main__":
    for check in (orientation, exchange, grids, curl, maxwell, shear):
        check()
