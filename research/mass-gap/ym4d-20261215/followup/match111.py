"""Finite controls for RM111, using Python 3 and NumPy. No Wilson simulation."""
from itertools import product
from math import comb, exp, log, sqrt
import numpy as np


def law(p, refresh):
    pi = np.array([1 - p, p])
    return pi, (1 - refresh) * np.eye(2) + refresh * np.tile(pi, (2, 1))


def path(pi, trans, xs):
    return pi[xs[0]] * np.prod([trans[x, y] for x, y in zip(xs, xs[1:])])


def path_test():
    # Different stationary probabilities make the two endpoint factors nonconstant.
    pi, P = law(0.15, 0.7)
    qi, Q = law(0.07, 0.6)
    d = (qi[:, None] * Q * np.log(Q / P)).sum()
    ell = np.sqrt(qi / pi)
    marks = np.array([[[1, 1j, 2], [1j, 5, 8 - 1j]],
                      [[3, 2j, 0], [11, 2, 14j]]], dtype=complex)
    N = marks.shape[-1]
    Y = np.mean(abs(marks)**2, axis=-1)
    prob = qi[:, None] * Q
    b2 = (prob * Y).sum()
    var = (prob * (Y - b2)**2).sum()
    L = 2 * b2
    tail = (prob * Y * (Y > L)).sum()
    assert 0 < tail <= 4 * var / L
    clipped = marks * (Y <= L)[:, :, None]
    V = np.einsum('xy,xyz,y->xz', P, clipped, ell)
    max_miss = 0.0
    for j in (0, 1, 2, 4, 6):
        t = 2 + j
        A = np.zeros((N, N), dtype=complex)
        C = np.zeros_like(A)
        h0 = ht = 0.0
        for xs in product(range(2), repeat=t + 1):
            p, q = path(pi, P, xs), path(qi, Q, xs)
            left = (xs[1], xs[0])
            right = (xs[-2], xs[-1])
            A += q * np.outer(marks[left].conj(), marks[right])
            C += (p * ell[xs[0]] * ell[xs[-1]]
                  * np.outer(clipped[left].conj(), clipped[right]))
            h0 += (sqrt(q) - ell[xs[0]] * sqrt(p))**2
            ht += (sqrt(q) - ell[xs[-1]] * sqrt(p))**2
        assert max(h0, ht) <= t * d + 1e-12
        aux = V.conj().T @ np.diag(pi) @ np.linalg.matrix_power(P, j) @ V
        miss = np.max(abs(C - aux))
        max_miss = max(max_miss, miss)
        assert miss < 1e-11
        err = sqrt(tail) + sqrt(L * t * d)
        assert np.linalg.norm(A - C, ord='nuc') / N <= (2 * sqrt(b2) + err) * err
        assert np.linalg.eigvalsh(A).min() > -1e-10
    print('Endpoint products at 5 gaps, maximum error < 1e-11:', max_miss < 1e-11)


def spatial_test():
    # Midpoint DFT grids avoid exactly zero momentum. A full convolution has
    # these eigenvalues, so sorting them tests the largest rank-k trace.
    count = 0
    for J in (4, 8, 16, 32, 64):
        N = J**3
        q = abs((np.arange(J) + 0.5) / J - 0.5)
        r = np.maximum(np.maximum(q[:, None, None], q[None, :, None]), q[None, None, :])
        spectrum = np.sort((1 / r).ravel())[::-1]
        k = np.arange(1, N + 1)
        ratio = np.cumsum(spectrum) / N / (k / N)**(2 / 3)
        # Discrete radius count <= (4 J r)^3, hence the k-th term
        # <=4 J k^(-1/3), with integral sum <=(3/2) k^(2/3).
        assert ratio.max() <= 6
        assert abs(spectrum[0] / N - 2 / J**2) < 1e-14
        count += N
    print('Spatial projection bounds checked at', count, 'ranks')


def phase_test():
    # Conditional signs with means +1/2 and -1/2 after dividing by amplitude.
    # A rare phase can make any fixed absolute truncation ineffective.
    for p in (0.1, 1e-5, 1e-12):
        amp = 1 / sqrt(p)
        second = p * amp**2
        var_means = p * (1-p) * (amp/2)**2
        clipped = p * (1-p) * (min(amp, 10)/2)**2
        assert abs(second - 1) < 1e-12
        assert var_means > 0.2
        if p < 1e-10:
            assert clipped < 1e-8
    # Independent copies, common amplitude, two opposite biases.
    n = 3**3
    error = sum(comb(n, k) * 0.75**k * 0.25**(n-k) for k in range(n // 2 + 1))
    assert 1 - 2 * error > 0.5
    print('Static rare-phase and majority controls passed')


def scale_test():
    for S in (16, 64, 256, 1024):
        p = S**(-2.5)
        sigma = sqrt(1 / p - 1)
        assert sqrt(1/S) * sigma / S < S**(-0.25)
        # A free massless spectrum has many momenta in a thermal window.
        T = log(S)
        cutoff = int(S / (4 * T))
        count = (2 * cutoff + 1)**3 - 1
        assert count >= (S / T)**3 / 64
        # A single disappearing energy can hide outside the tested span.
        assert exp(-T/S**2) > 0.98
    print('Rare amplitude, massless and hidden-state controls passed')


if __name__ == '__main__':
    path_test()
    spatial_test()
    phase_test()
    scale_test()
