"""Finite tests for OS283. No Wilson simulation or estimate of its gap."""
from itertools import product
from math import cos, pi
import numpy as np


def word_probabilities(size, step, prior, emission):
    """Rows index observed binary words, columns the final hidden bit."""
    rows = np.asarray([prior])
    for i in range(size):
        if i:
            rows = rows @ step
        rows = (rows[:, None, :] * emission.T[None, :, :]).reshape(-1, 2)
    return rows


def hidden_observation_test():
    # A non-Markov observed process. The larger record matters even when
    # the near observation is retained. Use independent endpoint summation
    # for the norm problem and path summation for conditional variances.
    p, u = 0.19, 0.73
    mu = np.array([p, 1 - p])
    step = u * np.eye(2) + (1 - u) * np.ones((2, 1)) @ mu[None, :]
    emission = np.array([[0.81, 0.19], [0.24, 0.76]])
    n, length = 4, 4
    words = word_probabilities(length, step, mu, emission)
    large = word_probabilities(length + 2, step, mu, emission)
    gap = np.linalg.matrix_power(step, n)

    def solve(record):
        prob = record.sum(axis=1)
        joint = (record @ gap / mu) @ record.T
        assert np.allclose(joint.sum(axis=1), prob)
        sq = np.sqrt(prob)
        centered = (joint - np.outer(prob, prob)) / np.outer(sq, sq)
        values, vectors = np.linalg.eigh(centered)
        assert values[0] > -1e-13 and values[-1] > 0
        return values[-1], vectors[:, -1] / sq

    lam, f = solve(words)
    lam_plus, _ = solve(large)
    # The indexing on the source runs from far to near, on the opposite
    # record from near to far. Reverse each binary word to implement this.
    rev = lambda a: np.array([int(format(j, "0%db" % a)[::-1], 2)
                              for j in range(2**a)])
    # Fresh path sums. Source reading conditional on source near state.
    src = (words.T @ f) / mu
    pri = (src * mu) @ gap
    weighted = word_probabilities(length + 2, step, pri, emission).sum(axis=1)
    prob = large.sum(axis=1)
    pred = weighted / prob
    d = np.sqrt(prob @ pred**2)
    f0 = np.repeat(f[rev(length)], 4)
    f1 = np.tile(np.repeat(f[rev(length)], 2), 2)
    w = pred / d
    scalar = lambda x, y: (x * prob) @ y
    assert abs(scalar(pred, f0) - lam) < 1e-13
    assert abs(scalar(f0, f0) - 1) < 1e-13
    assert lam < d <= np.sqrt(lam * lam_plus) + 1e-13
    assert scalar(w - f0, w - f0) <= np.log(lam_plus / lam) + 1e-13
    alpha = lam / d
    def later(z):
        sums = lambda b: b.reshape(2, 2**length, 2).sum(axis=(0, 2))
        return sums(z * prob) / sums(prob)
    short_prob = prob.reshape(2, 2**length, 2).sum(axis=(0, 2))
    rms = np.sqrt(short_prob @ later(w)**2)
    assert alpha * lam**(1 / n) < scalar(w, f1) <= rms + 1e-13
    assert rms <= alpha * u + 1e-13
    # Including the earlier data in the later record spoils the upper.
    assert np.sqrt(scalar(w, w)) > alpha * u + 1e-4
    loss = 1 - short_prob @ later(f0)**2
    assert 0 < loss < 1
    return lam, d, scalar(w, f1), loss


def cycle_lift(second_step):
    # A finite one-label lift. Holding is deliberately appreciable here.
    # On the 13-cycle, distinct steps in the two fibers remove squares.
    s, p, u = 13, 0.2, 0.95
    mu = np.array([p, 1 - p])
    B = u * np.eye(2) + (1 - u) * np.ones((2, 1)) @ mu[None, :]
    eye = np.eye(s)
    perm = lambda j: np.roll(eye, j, axis=1)
    cyc = lambda j: (perm(j) + perm(-j)) / 2
    H = np.block([[B[0, 0] * cyc(1), B[0, 1] * eye],
                  [B[1, 0] * eye, B[1, 1] * cyc(second_step)]])
    nu = np.repeat(mu / s, s)
    eta, rho = 0.5, 0.01
    R = (1 - eta - rho) * H + eta * np.eye(2 * s) + rho * nu[None, :]
    for mat in H, R:
        assert np.allclose(mat.sum(axis=1), 1)
        assert np.allclose(nu[:, None] * mat, nu[None, :] * mat.T)
    sq = np.sqrt(nu)
    spectrum = lambda a: np.linalg.eigvalsh(sq[:, None] * a / sq[None, :])
    assert spectrum(H)[0] < -0.1  # omission of holding breaks positivity
    eig = spectrum(R)
    assert np.min(R) > 0 and eig[0] > 0
    hit = np.repeat(np.array([1., 0.]), s)
    f = (hit - p) / np.sqrt(p * (1 - p))
    v = np.dot(nu * f, R @ f)
    assert abs(v - eig[-2]) < 1e-13
    assert abs(v - ((1 - eta - rho) * u + eta)) < 1e-13
    assert eig[-3] < v - 1e-3
    assert cos(2 * pi / s) < u
    pair = nu[:, None] * R
    direct = np.sum(pair * (f[:, None] - f[None, :])**2) / 2
    later = (pair.T @ f) / pair.sum(axis=0)
    cond = np.sum(pair * (f[:, None] - later[None, :])**2)
    assert abs(direct - (1 - v)) < 1e-13
    assert abs(cond - (1 - v**2)) < 1e-13
    # Using independent conditional copies costs twice the variance.
    copies = np.einsum('ij,kj,j->ik', pair, pair, 1 / nu)
    redraw = np.sum(copies * (f[:, None] - f[None, :])**2)
    assert abs(redraw - 2 * cond) < 1e-13 and abs(redraw - cond) > 1e-3

    def bridge(transition, simple):
        joint = np.einsum('i,ij,jk->ijk', nu, transition, transition)
        if simple:
            joint *= (1 - np.eye(2 * s))[:, None, :]
        endpoints = joint.sum(axis=1)
        predictor = np.einsum('ijk,j->ik', joint, f)
        predictor /= np.where(endpoints > 0, endpoints, 1)
        err = np.sum(joint * (f[None, :, None] - predictor[:, None, :])**2)
        return err / joint.sum(), np.max((joint > 0).sum(axis=1))

    full, _ = bridge(R, False)
    simple, paths = bridge(H, True)
    assert full > 0  # no exact freezing for a finite strictly positive R
    return v, direct, cond, full, simple, paths


def support_test():
    # Brute force with fixed coefficients on the boundary of a small box.
    support = {p for p in product(range(4), repeat=4) if min(p) == 0 or max(p) == 3}
    values = {p: 1 + p[0] + 2*p[1] - p[2] for p in support}
    mass = sum(v*v for v in values.values())
    missing = []
    for z in product(range(1, 5), range(-2, 3), range(-2, 3), range(-2, 3)):
        moved = {tuple(i+j for i, j in zip(p, z)): v for p, v in values.items()}
        out = sum(v*v for p, v in values.items() if p not in moved)
        diff = sum((values.get(p, 0) - moved.get(p, 0))**2
                   for p in support.union(moved))
        assert diff >= out
        missing.append(out)
    assert sum(missing) >= mass * (len(missing) - len(support))
    assert max(missing) == mass


if __name__ == "__main__":
    print("hidden observation", hidden_observation_test())
    unique, square = cycle_lift(5), cycle_lift(1)
    print("distinct steps", unique)
    print("square control", square)
    assert unique[-1] == 1 and unique[-2] < 1e-25
    assert square[-1] >= 2 and square[-2] > 1e-5
    support_test()
    print("finite surface controls passed")
