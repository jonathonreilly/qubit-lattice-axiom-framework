"""Finite controls for DG, DP and PT165i. No continuum or proof verification."""
from itertools import product
from math import cos, exp, log1p, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import expit
from scipy.linalg import hadamard


def interval_check():
    # Integrate the interval characteristic function using log odds of the seed.
    errors = []
    for frequency in (0, 0.25, 1, 2, 6):
        def integrand(t):
            a = sqrt(2 * log1p(exp(-t)))
            b = sqrt(2 * log1p(exp(t)))
            value = ((sin(frequency * a) + sin(frequency * b)) / frequency
                     if frequency else a + b)
            return value * expit(t) * expit(-t) / sqrt(2 * pi)
        got = quad(integrand, -64, 64, epsabs=1e-13, epsrel=1e-13)[0]
        errors.append(abs(got - exp(-frequency**2 / 2)))
    assert max(errors) < 1e-11
    print("Grid noise, maximum characteristic error", f"{max(errors):.3g}")


def collar_check():
    # Exact finite reflected chain with scalar mixed action beta*x*v.
    beta = 3.
    x, v = np.array(list(product((-1., 1.), repeat=2))).T
    weight = np.exp(beta * x * v - 3.1 * x - 2.4 * v)
    mu = weight / weight.sum()
    embedding = np.column_stack((x < 0, x > 0)).astype(float)
    surface = np.column_stack((v < 0, v > 0)).astype(float)

    def adjoint(j):
        return j.T * mu / (mu @ j)[:, None]

    project = adjoint(embedding)
    h = .78 * surface @ adjoint(surface) + .22 * mu[None, :]
    k = project @ h @ embedding
    f = embedding[:, 1]
    means = sqrt(beta) * (x + v)
    posterior = lambda z: expit(2 * (sqrt(beta) * z - 3.1))
    g = np.array([quad(lambda u: posterior(m + u) * exp(-u*u/2) / sqrt(2*pi),
                       -13, 13, epsabs=1e-15, epsrel=2e-13)[0] for m in means])
    assert np.max(abs(adjoint(surface) @ (f - g))) < 1e-12
    # The fine grid separates the three means. Compare all its rare subsets.
    masks = [(j >> np.searchsorted(np.unique(means), means)) & 1 for j in range(1, 8)]
    p = mu @ f
    r = .02
    assert p < r
    for lag in (1, 2, 4):
        transition = h @ np.linalg.matrix_power(embedding @ project @ h, lag - 1)
        assert np.max(abs(project @ transition @ embedding -
                          np.linalg.matrix_power(k, lag))) < 1e-12
        if lag == 2:
            assert np.max(abs(project @ h @ h @ embedding - k @ k)) > .001
        rate = (mu * f) @ transition @ f / p
        assert abs((mu * g) @ transition @ f / p - rate) < 1e-10
        best = max((mu * e) @ transition @ e / (mu @ e) for e in masks if mu @ e <= r)
        assert rate <= best + 2 * p / r
        print("Grid lag", lag, "event mass, return, grid maximum",
              *(f"{z:.7g}" for z in (p, rate, best)))


def multiply(u, v):
    # SU(2) matrix with first row (z,w) and second (-conj(w),conj(z)).
    z, w = u
    a, b = v
    return z*a - w*b.conj(), z*b + w*a.conj()


def inverse(u):
    return u[0].conj(), -u[1]


def wilson_check():
    # Four active edges of a square with all other links identity. Extend the
    # right edge by a collinear partner and pin their product in the paired test.
    size = 19
    grid = np.indices((size,) * 4, sparse=True)
    links = [(sqrt(.67) * np.exp(2j*pi*g/size),
              np.complex128(sqrt(.33) * np.exp(.37j*(j+1))))
             for j, g in enumerate(grid)]
    bottom, top, left, right = links
    boundary = multiply(multiply(bottom, right), inverse(multiply(left, top)))
    # The partner above the right edge shares a face with the top edge.
    t = (np.complex128(cos(.41)), np.complex128(1j*sin(.41)))
    partner = multiply(inverse(right), t)
    assert max(np.max(abs(u-v)) for u, v in zip(multiply(right, partner), t)) < 1e-14
    y0 = (grid[0] + grid[2] + grid[3]) % size
    y1 = (grid[1] + grid[2] - grid[3]) % size
    idx = (size * y0 + y1).ravel()
    for paired in (False, True):
        # Each square edge also meets five one-active-edge plaquettes.
        action = boundary[0].real + 5*sum(u[0].real for u in links)
        if paired:
            # The face above the square used to contribute the top edge alone.
            action = (action - top[0].real + multiply(top, partner)[0].real
                      + 5*partner[0].real)
        beta = .19
        weights = np.exp(beta * action)
        prob = weights / weights.sum()
        law = np.bincount(idx, prob.ravel()).reshape(size, size)
        # Compare direct pushes against the transpose frequency map.
        spectrum = np.fft.fftn(prob)
        predicted = np.array([[spectrum[a, b, (a+b) % size, (a-b) % size]
                               for b in range(size)] for a in range(size)])
        assert np.max(abs(predicted - np.fft.fft2(law))) < 2e-13
        harmonics = np.fft.fftn(action) / action.size
        for axis in range(4):
            assert np.max(abs(np.take(harmonics, range(2, size-1), axis))) < 1e-12
        fixed = prob[:, :, 0, 0]
        contrast = np.log(fixed.max()/fixed.min())
        assert contrast > beta
        print("Paired" if paired else "Single", "grid law relative range, pinned log contrast",
              *(f"{z:.6g}" for z in (law.min()*size**2, law.max()*size**2, contrast)))


def block_check():
    # Simultaneous cancellation on successive blocks. Choose h2 to cancel h1,
    # then h3 to cancel h2. Both are charged again in the next block.
    b = 16
    mat = hadamard(b)
    psi = lambda u: u * np.log1p(u / 12.)
    ratios = []
    for seed in (np.eye(b, dtype=int)[0], np.ones(b, dtype=int), np.arange(-8, 8)):
        for scale in (-1, 0, 1):
            h = np.stack((seed, scale * mat.T @ seed, b*seed))
            k = h @ mat + np.vstack((h[1:], np.zeros(b, dtype=int)))
            cost = psi(abs(k)).sum()
            target = psi(sqrt(b) * np.linalg.norm(h, axis=1)).sum()
            ratios.append(cost / target)
            assert cost >= target/4
    print("Block charge, smallest sampled ratio", f"{min(ratios):.6g}")


if __name__ == "__main__":
    interval_check()
    collar_check()
    wilson_check()
    block_check()
