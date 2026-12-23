"""Finite normalization and sign tests for PB178i in the free comparison."""

from math import factorial, pi

import numpy as np


nodes, weights = np.polynomial.legendre.leggauss(40)


def symmetric_basis():
    for i in range(3):
        for j in range(i, 3):
            m = np.zeros((3, 3))
            m[i, j] = m[j, i] = 1.
            yield m / np.linalg.norm(m)


basis = np.array(list(symmetric_basis()))
# After time reflection the 01 entries use the complementary 23 multiplier.
angular = np.stack([(1+nodes**2)/2, (1+nodes**2)/2, 1-nodes**2])


def gram(d):
    # Explicit color sum and both pairings on the six plaquette bilinears.
    g = np.zeros((6, 6))
    for i, a in enumerate(basis):
        for j, b in enumerate(basis):
            for color in range(3):
                g[i, j] += np.sum(a * (b + b.T) * d[:, None] * d[None, :]) / 6
    return g


def green(t, h):
    # Negative second derivatives of 1/(4*pi^2 |x|^2) at x=(t,0,0,h).
    x = np.array([t, 0., 0., h])
    r2 = x @ x
    diag = (2/r2**2 - 8*x**2/r2**3) / (4*pi**2)
    return np.array([diag[0]+diag[1], diag[0]+diag[2], diag[1]+diag[2]])


def one_energy(e, h):
    return e**3 / (8*pi**2) * (angular @ (weights*np.cos(h*e*nodes)))


def integral(a, b):
    return zip((b+a)/2 + (b-a)*nodes/2, (b-a)*weights/2)


def band(a, b, h):
    # Convolve the one-particle energy shells before integrating the total.
    g = np.zeros((6, 6))
    for e, we in integral(a, b):
        for p, wp in integral(0, e):
            d = one_energy(p, h)
            f = one_energy(e-p, h)
            g += we*wp * np.einsum("aij,bij,i,j->ab", basis, basis, d, f)
    return g


def main():
    errors = []
    for t, h in [(1., 0.), (1., 0.37), (1.8, 0.4)]:
        radial = (6/(t - 1j*h*nodes)**4).real
        direct = angular @ (weights*radial) / (8*pi**2)
        errors.append(np.max(abs(green(t, h) * [-1, -1, 1] - direct)))
    exact = np.eye(6) / pi**4
    wick = gram(green(1., 0.) * [-1, -1, 1])
    errors.append(np.max(abs(wick-exact)))
    adverse = np.linalg.eigvalsh(gram(green(1., 0.)))
    assert np.sum(adverse < 0) == 2
    assert max(errors) < 1e-14
    a, b = 0.4, 2.7
    target = np.eye(6) * (b**8-a**8) / (factorial(8)*pi**4)
    same = band(a, b, 0.)
    assert np.linalg.norm(same-target) < 1e-14
    delta = []
    for h in [0.08, 0.04, 0.02]:
        cross = band(a, b, h)
        joint = np.block([[same, cross], [cross.T, same]])
        assert np.linalg.eigvalsh(joint)[0] > 0
        delta.append(np.linalg.norm(same-cross, 2) / target[0, 0])
    assert min(np.array(delta[:-1])/delta[1:]) > 3.98
    print("PB Green and pairing error, smallest unsigned eigenvalue",
          max(errors), adverse[0])
    print("PB band error and relative cross deficits", np.linalg.norm(same-target), delta)


if __name__ == "__main__":
    main()
