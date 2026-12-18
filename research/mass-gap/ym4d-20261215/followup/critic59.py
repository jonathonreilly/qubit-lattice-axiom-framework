"""CR59. Wilson configuration checks and finite comparison chains. Python 3 and NumPy."""
from math import cosh, log, sqrt, tanh
import numpy as np


def check(K):
    """Use raw symmetric matrices and an independent diagonalization."""
    vals = np.linalg.eigvalsh(K)
    assert vals[0] >= -1e-10 and K.min() > 0
    x = sum((vals[:-1] / vals[-1]) ** 2)
    P = K ** 2 / np.trace(K @ K)
    D = np.max(np.log(np.outer(K.diagonal(), K.diagonal()) / K ** 2))
    assert vals[-2] / vals[-1] <= tanh(D / 4) + 1e-12
    A = []
    for r in (1, 2, 4):
        B = np.linalg.matrix_power(K, r)
        eta = B.diagonal() / np.trace(B)
        Q = np.outer(eta, eta)
        om = np.log(np.outer(B.diagonal(), B.diagonal()) / K ** 2)
        affinity = np.sqrt(P * Q).sum()
        A.append(affinity)
        xr = sum((vals[:-1] / vals[-1]) ** r)
        assert 1 / (1 + xr) - 1e-11 <= affinity * sqrt(1 + x) <= 1 + 1e-11
        for b in np.quantile(om, [0, .35, .7, 1]):
            for t in (0., .2, .6, 1.):
                lower = P[om >= b - t].sum()
                upper = Q[om <= b + t].sum()
                assert lower * upper <= (affinity * cosh(t / 2)) ** 2 + 1e-11
    return x, D, *A


def bit(p, a):
    v = np.sqrt([p, 1 - p])
    return a * np.eye(2) + (1 - a) * np.outer(v, v)


def wave(d, n):
    """Direct commuting SU(2) products, using translations along axes 1 and 3."""
    h = 100 * d
    up = np.arange(h)
    block = np.r_[up, h - up]
    levels = np.r_[np.tile(block, n // (2*h)), np.zeros(n % (2*h))]
    links = np.exp(1j * np.pi * levels / h**2)
    plaquettes = links * np.roll(links.conjugate(), -1)
    Y = n**2 * np.sum(np.abs(1 - plaquettes)**2 / 2)
    # Form the two long sides as repeated products. The other sides are identity.
    sides = np.ones(n, dtype=complex)
    for _ in range(h):
        sides *= links
    chords = abs(1 - sides * np.roll(sides.conjugate(), -h))
    selected = np.flatnonzero(chords**2 >= 2 - 1e-10)
    assert len(selected) * 16 >= n
    # Number of uses of each vertical and horizontal edge, summing over bases.
    vertical = np.zeros(n, dtype=int)
    horizontal = np.zeros(n, dtype=int)
    for j in selected:
        vertical[(j + up) % n] += 2
        horizontal[[j, (j + h) % n]] += h
    count = max(vertical.max(), horizontal.max())
    assert count <= 2 * h
    paid = len(selected) * n**2 / (4 * h * d * count)
    assert paid > 2 * d * Y
    print('wave d n bases/n^2 multiplicity margin', d, n, len(selected), count,
          f'{paid - 2*d*Y:.8g}')


def main():
    for d, n in ((1, 200), (2, 799), (3, 1257)):
        wave(d, n)
    F = np.array([[8., 1., 4.], [1., 2., 5.], [.5, 3., 6.], [9., 2., 1.]])
    print('x2d diameter A1 A2 A4')
    for K in (F @ F.T, bit(1e-9, .999), bit(1e-9, 1 / 16), bit(.5, .3)):
        print(' '.join(f'{v:.9g}' for v in check(K)))
    # Wrong control. Weight the left tail by stationary independent mass.
    K = bit(1e-9, .999)
    P = K ** 2 / np.trace(K @ K)
    Qwrong = np.outer([1e-9, 1 - 1e-9], [1e-9, 1 - 1e-9])
    print('rare diagonal thermal and stationary', f'{P[0, 0]:.8g}', Qwrong[0, 0])
    assert np.sqrt(P * Qwrong).sum() < .8
    print('sufficient upper', f'{(cosh(.1) / .994)**2 - 1:.10g}')
    print('N diameter true_lower_tail x2d information')
    # Count the two symmetry classes directly without forming N by N arrays.
    for N in (10**4, 10**12, 10**48):
        a = 1 / (16 * sqrt(N))
        off = (1 - a) / N
        diag = a + off
        z = N * diag**2 + N * (N - 1) * off**2
        p = N * diag**2 / z
        info = p * log(p * N) + (1 - p) * log((1 - p) / (1 - 1 / N))
        print(N, ' '.join(f'{v:.8g}' for v in (2 * log(diag / off), p, z - 1, info)))
        assert abs(z - 1 - (N - 1) * a**2) < 1e-11


if __name__ == '__main__':
    main()
