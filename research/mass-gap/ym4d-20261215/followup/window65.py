"""WG65. Open and compressed torus projections, plus stable radial decay."""

from itertools import combinations, product
from math import exp, expm1, log1p, pi
import resource

import numpy as np


def projections(side, period):
    pairs = list(combinations(range(4), 2))
    sites = list(product(range(side), repeat=4))
    edges = [(x, i) for x in sites for i in range(4) if x[i]+1 < side]
    faces = [(x, k) for x in sites for k, (i, j) in enumerate(pairs)
             if x[i]+1 < side and x[j]+1 < side]

    def inc(x, i):
        return tuple(v+(i == j) for j, v in enumerate(x))

    matrix = np.zeros((len(faces), len(edges)))
    for row, (x, k) in enumerate(faces):
        i, j = pairs[k]
        for e, sign in (((x, i), 1), ((inc(x, i), j), 1),
                        ((inc(x, j), i), -1), ((x, j), -1)):
            matrix[row, edges.index(e)] = sign
    free = [n for n, (x, i) in enumerate(edges) if any(x[i+1:])]
    assert len(free) == len(edges) - len(sites) + 1
    q, r = np.linalg.qr(matrix[:, free])
    assert np.min(abs(np.diag(r))) > 1e-6
    opened = q @ q.T
    assert np.max(abs(opened @ matrix - matrix)) < 1e-10

    # Different construction for the second projection, by discrete Fourier modes.
    symbol = np.zeros((period,)*4 + (6, 6), dtype=complex)
    basis = np.eye(4)
    for index in product(range(period), repeat=4):
        if any(index):
            d = np.exp((2j*pi/period)*np.array(index))-1
            wedge = np.array([d[i]*basis[j] - d[j]*basis[i] for i, j in pairs])
            symbol[index] = (wedge @ wedge.conj().T)/np.vdot(d, d)
    kernel = np.fft.ifftn(symbol, axes=(0, 1, 2, 3))
    assert np.max(abs(kernel.imag)) < 1e-12
    gamma = np.array([[kernel[tuple(a-b for a, b in zip(x, y))+(i, j)].real
                       for y, j in faces] for x, i in faces])
    interior = [n for n, (x, i) in enumerate(edges)
                if all(0 < v < side-1 for j, v in enumerate(x) if j != i)]
    assert np.max(abs(gamma @ matrix[:, interior] - matrix[:, interior])) < 1e-10
    assert np.max(abs(opened @ gamma - gamma)) < 1e-10
    delta = np.linalg.eigvalsh(opened-gamma)
    assert delta.min() > -1e-10 and delta.max() < 1+1e-10
    rank = np.sum(delta > 1e-9)
    assert rank <= len(edges)-len(interior)
    print("open side, torus period, faces", side, period, len(faces),
          "interior columns", len(interior), "difference rank", int(rank),
          "coupling cost per colour", round(delta.sum(), 7))


def scaled(t):
    # |bhat(k)|^2=exp(-|k|^2), time average on [1,2], trial variance one.
    width = .002
    integral = 0
    for j in range(25_000):
        q = width*(j+0.5)
        r = q/t
        laplace = exp(-r)*(-expm1(-r))/r
        integral += width*q**3*exp(-q-r*r)*laplace**2/(6*pi*pi)
    covariance = integral/t**4
    centered = expm1(-1.5*log1p(-4*covariance**2/9))/27
    return integral, t**8*centered


if __name__ == "__main__":
    projections(3, 5)
    for gap in (32, 1024, 65536):
        f, g = scaled(gap)
        print("gap, scaled linear and radial correlations", gap, round(f, 9), round(g, 10))
    assert abs(f*pi*pi-1) < .001 and abs(g*81*pi**4/2-1) < .001
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 1_900_000_000
    print("range, covariance and decay controls passed, floating only")
