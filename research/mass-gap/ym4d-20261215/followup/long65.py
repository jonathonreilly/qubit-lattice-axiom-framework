"""LP65. Synthetic packet covariance and exact finite transfer controls."""

from itertools import product
from math import exp, log
import resource

import numpy as np


def images(count, h=12):
    # One real colour with winding phase pi. Time is in units of the packet scale.
    offsets = np.array([0, 1, 2, 4, 6])
    turns = count*h + 1
    times = np.concatenate([offsets + j*h for j in range(count)])
    lag = abs(times[:, None] - times)
    full = (np.exp(-lag)-np.exp(lag-turns))/(1+exp(-turns))
    line = np.exp(-abs(offsets[:, None]-offsets))
    block = np.kron(np.eye(count), line)
    chol = np.linalg.cholesky(block)
    whitened = np.linalg.solve(chol, full)
    whitened = np.linalg.solve(chol, whitened.T).T
    error = max(abs(np.linalg.eigvalsh(whitened)-1))
    assert error < 10*exp(6-h)
    upper = np.log(np.diag(np.linalg.cholesky((1+error)*block))).sum()
    actual = np.log(np.diag(np.linalg.cholesky(full))).sum()
    assert np.isfinite([upper, actual]).all() and upper >= actual
    print("packets", count, "relative covariance deviation", round(error, 7))


def transfer():
    # Three binary readings. Dependence between them makes subtraction active.
    states = np.array(list(product((-1., 1.), repeat=3)))
    field = np.exp(.35*states[:, 0]*states[:, 1] - .23*states[:, 1]*states[:, 2])
    matrix = np.exp(1.7*(states @ states.T))*np.outer(field, field)
    matrix /= np.linalg.eigvalsh(matrix)[-1]
    m, b = 8, 72
    powers = [np.linalg.matrix_power(matrix, j) for j in range(2*b+1)]
    z = np.trace(powers[-1])
    pi = np.diag(powers[-1])/z
    joint = powers[b]**2/z
    info = (joint*np.log(joint/np.outer(pi, pi))).sum()
    pressure = 2*log(np.trace(powers[b]))-log(z)
    f = (1+states)/2
    g = f.copy()
    for i in range(3):
        for a, row in enumerate(states):
            same = np.all(states[:, :i] == row[:i], axis=1)
            g[a, i] -= (pi[same] @ f[same, i])/pi[same].sum()
    assert np.linalg.norm(pi @ g) < 1e-10
    assert np.ptp(f[:, 1] - g[:, 1]) > .1

    def moment(t, mark):
        pair = powers[t]*powers[2*b-t].T/z
        return np.trace(mark.T @ pair @ mark)/mark.shape[1]

    values = np.array([moment(t, f) for t in range(2*b+1)])
    c = [moment(t, g) for t in range(b+1)]
    assert 0 < 6*c[b]**2 <= info <= pressure
    assert c[b] >= c[m]**(b/m)
    odd = {i: values[i-2] - 2*values[i] + values[i+2] for i in range(2, 2*b-1)}
    for center, n in ((4*m, m), (m//2, m//8)):
        total = sum(odd[center+2*(j-k)] for j in range(n) for k in range(n))
        diff = values[center-2*n] - 2*values[center] + values[center+2*n]
        assert abs(total-diff) < 1e-12 and total > 0
    assert odd[b] >= odd[2*m]*(odd[2*m]/odd[m])**((b-2*m)/m) > 0
    print("predictor lower, information, doubled pressure",
          *(round(x, 9) for x in (6*c[b]**2, info, pressure)))
    print("odd correlations", *(round(odd[i], 10) for i in (m, 2*m, b)))


if __name__ == "__main__":
    for length in (1, 2, 7, 32):
        images(length)
    transfer()
    print("packet, entropy, telescope and convexity controls passed, floating only")
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 1_900_000_000
