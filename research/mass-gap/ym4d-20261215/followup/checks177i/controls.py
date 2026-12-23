"""Finite algebra and quadrature controls. No gap or uniform-bound verification."""

from itertools import combinations_with_replacement, product
from math import exp, factorial, pi, sqrt

import numpy as np
from numpy.polynomial.hermite import hermgauss


def character_and_normal():
    # Unweighted midpoint rule in the polar angle with the Haar sine factors.
    beta = 2.75
    angles = pi * (np.arange(256) + 0.5) / 256
    x = np.cos(angles)
    first = np.exp(beta * x)
    data = first / exp(beta) - np.exp(beta * (1 - x))
    derivative = 0.
    err = 0.
    for ell in range(18):
        terms = np.array([(ell + 1) * (beta / 2)**(ell + 2*k) /
                          (factorial(k) * factorial(ell + k + 1)) for k in range(36)])
        deg = ell + 2 * np.arange(len(terms))
        factor = 2 * np.sin(angles) * np.sin((ell + 1) * angles)
        a = sum(terms)
        a2 = sum(terms * deg * (deg - 1)) / beta**2
        err = max(err, abs(np.mean(factor * first) - a),
                  abs(np.mean(factor * x**2 * first) - a2))
        if ell == 4:
            ratio = a2 / a
            assert ratio >= 4 * 3 / beta**2 > 1
        # Regular ball solution in degree ell has a radial power series.
        # Its normal multiplier is the power-weighted mean degree at radius 1.
        derivative += (ell + 1) * np.mean(factor * data) * (terms @ deg) / a
    print("character error, degree-four signed ratio, pole error",
          err, ratio, abs(derivative - 2 * beta))
    assert err < 5e-14 and abs(derivative - 2 * beta) < 2e-9


def covariance_and_tiles():
    # A conditional product mixture on four circles, with two separated blocks.
    rng = np.random.default_rng(901)
    beta = 1.65
    cells = np.array(list(product(range(5), range(3), range(3))))
    g, left, right = cells.T
    q = np.column_stack([rng.uniform(-pi, pi, (5, 3, 2))[g, j]
                         for j in (left, right)])
    prior = (np.arange(1, 6)[g] * (1 + left) * (4 - right)).astype(float)
    x = np.array([.13, 1.17, -.43, .79])
    labels = g % 2
    eye = np.eye(4)

    def row(y, mask):
        angle = q - y
        w = mask * prior * np.exp(beta * np.cos(angle).sum(axis=1))
        w /= sum(w)
        force = sqrt(beta) * np.sin(angle)
        mean = w @ force
        centered = force - mean
        return mean, (w * centered.T) @ centered, w @ np.cos(angle), w

    def predictor(y):
        return row(y, labels == 0)[0] - row(y, True)[0]

    step = 2e-5
    jac = np.column_stack([(predictor(x + step * e) - predictor(x - step * e)) /
                           (2 * step * sqrt(beta)) for e in eye])
    mean, cov, radial, weights = row(x, True)
    m0, c0, r0, _ = row(x, labels == 0)
    diff = c0 - cov
    err = np.max(abs(jac - diff + np.diag(r0 - radial)))
    contact = np.max(abs(jac - diff))
    assert err < 2e-8 and contact > 1e-3
    groups = np.array([row(x, g == k)[0] for k in range(5)])
    gamma = weights @ ((groups[g] - mean)**2).sum(axis=1)
    cross = 0.
    for label in (0, 1):
        m, conditional, _, w = row(x, labels == label)
        block = conditional - ((groups[g] - m).T * w) @ (groups[g] - m)
        assert np.max(abs(block[:2, 2:])) < 1e-14
        change = conditional - cov
        change[:2, :2] = change[2:, 2:] = 0.
        cross += weights[labels == label].sum() * sum(abs(np.linalg.eigvalsh(change)))
    print("Jacobian error, contact omitted, off-block trace, bound", err, contact, cross, 4*gamma)
    assert 0. < cross <= 4*gamma


def weighted_square():
    for m in (2, 32, 512, 8192):
        prior = np.diag([float(m), 1.])
        for sign in (-1, 1):
            change = np.array([[0., sign * sqrt(m)], [sign * sqrt(m), 0.]])
            total = 2 * prior + change
            gain = change @ np.linalg.solve(np.eye(2) + total, change)
            assert np.min(np.linalg.eigvalsh(total - gain)) >= -1e-10
            first = gain[0, 0] / m**2
            assert abs(first - (1 + 2*m) / (m * (3 + 5*m))) < 1e-14
            eps = 2 * m**(-1.5)
    print("weighted first output over trace and over trace^(2/3)",
          first / eps, first / eps**(2/3))
    assert first / eps > 15 and first / eps**(2/3) > .24


def posterior(r):
    # Integrate against standard Gaussian reference, summing the four hidden states.
    t = .41
    nodes, masses = hermgauss(48)
    x, y = np.meshgrid(nodes * sqrt(2), nodes * sqrt(2))
    w = np.outer(masses, masses) / pi
    a, c = np.array(list(product((-1., 1.), repeat=2))).T[:, :, None, None]
    s, z = (a + c) / sqrt(2), (a - c) / sqrt(2)
    density = .25 * np.exp(sqrt(t) * s * x + sqrt(r) * z * y -
                           .5 * (t * s**2 + r * z**2))

    def moments(law):
        mass = law.sum(axis=0)
        mean = (law * z).sum(axis=0) / mass
        return mass, mean, (law * (z - mean)**2).sum(axis=0) / mass

    mass, mean, var = moments(density)
    assert abs((w * mass).sum() - 1.) < 1e-13
    signal = square = loss = 0.
    for label in (-1., 1.):
        p, b, v = moments(density * (a == label))
        signal += (w * p * (b - mean)**2).sum()
        square += (w * p * (v - var)**2).sum()
        loss += (w * p * 2 * var * (b - mean)**2).sum()
    return signal, square, loss


def channels():
    r, h = .32, 1e-5
    deriv = (posterior(r + h)[0] - posterior(r - h)[0]) / (2*h)
    _, square, loss = posterior(r)
    print("precision derivative, positive square, error", deriv, square, abs(deriv - square + loss))
    assert deriv < 0 < square and abs(deriv - square + loss) < 1e-7


def signs():
    # A finite version of OC. Use all nonzero four-bit tails once.
    tails = np.array(list(product((0, 1), repeat=4))[1:])
    front = (tails[:, 0] * tails[:, 1] + tails[:, 2] * tails[:, 3]) % 2
    columns = np.column_stack([front, tails])
    messages = np.array(list(product((0, 1), repeat=5)))
    words = 1 - 2 * ((messages @ columns.T) % 2)
    n = words.shape[1]
    for label in (0, 1):
        w = words[messages[:, 0] == label]
        assert not np.any(w.sum(axis=0))
        assert np.array_equal(w.T @ w, len(w) * np.eye(n))
    i, j = np.array(list(combinations_with_replacement(range(len(words)), 2))).T
    pairs = words[i] + words[j]
    gram = pairs @ pairs.T
    diag = np.diag(gram)
    dist = (diag[:, None] + diag - 2 * gram)[np.triu_indices(len(gram), 1)]
    read = {}
    for i, j in product(range(len(words)), repeat=2):
        key = (tuple(words[i] + words[j]), messages[i, 0])
        read.setdefault(key, []).append(words[i] - words[j])
    energy = sum(len(v) * sum(np.mean(v, axis=0)**2) for v in read.values())
    energy /= len(words)**2 * n
    print("unordered sums, minimum squared separation, decoded energy", len(gram), min(dist), energy)
    assert min(dist) >= n and energy == 1.


if __name__ == "__main__":
    assert __debug__
    character_and_normal()
    covariance_and_tiles()
    weighted_square()
    channels()
    signs()
