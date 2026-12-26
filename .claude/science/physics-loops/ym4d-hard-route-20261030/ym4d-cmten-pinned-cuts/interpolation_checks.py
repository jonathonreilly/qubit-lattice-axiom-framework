"""Supplementary numerical checks of sheet weights and the slab projection identity."""
import itertools
import math
import resource
import sys

import numpy as np

from sheet_controls import circle_log, close, edges, gaussian_matrix, mixed


def four_dimensional_gaussian():
    sides = (5, 2, 3, 2)
    mass_sq = 1.25
    sites = list(itertools.product(*(range(s) for s in sides)))
    site_id = {x: i for i, x in enumerate(sites)}
    volume = len(sites)
    logs = []
    for cut0, cut1 in ((0, 0), (1, 0), (0, 1), (1, 1)):
        bonds = []
        for sheet in range(2):
            for x in sites:
                for axis, length in enumerate(sides):
                    y = list(x)
                    y[axis] = (y[axis] + 1) % length
                    swap = 0
                    if axis == 0:
                        swap = {length - 1: cut0, length // 2 - 1: cut1}.get(x[0], 0)
                    bonds.append((sheet * volume + site_id[x],
                                  (sheet ^ swap) * volume + site_id[tuple(y)]))
        matrix = gaussian_matrix(bonds, volume, mass_sq)
        logs.append(-np.sum(np.log(np.diag(np.linalg.cholesky(matrix)))))
    reference = []
    for time_length in (sides[0], 2 * sides[0]):
        terms = []
        for mode in itertools.product(*(range(s) for s in sides[1:])):
            shift = sum(4 * math.sin(math.pi * k / size)**2
                        for k, size in zip(mode, sides[1:]))
            terms.append(circle_log(time_length, mass_sq + shift))
        reference.append(math.fsum(terms))
    small, large = reference
    for actual, expected in zip(logs, [2 * small, large, large, 2 * small]):
        close(actual, expected)
    close(mixed(logs), 2 * (2 * small - large))
    print(f"4D massive sides={sides} fold log={2*small-large:.12g} mixed={mixed(logs):.12g}")


def spin_square():
    length, ratio = 5, 0.999
    same = math.log((1 + ratio) / 2)
    different = math.log((1 - ratio) / 2)
    states = np.array(list(itertools.product((0, 1), repeat=2 * length)))
    logs = []
    for bits in [(0, 0), (1, 0), (0, 1), (1, 1)]:
        value = np.zeros(len(states))
        for a, b in edges(length, *bits):
            value += np.where(states[:, a] == states[:, b], same, different)
        logs.append(value)
    v0, v1 = logs[1] - logs[0], logs[2] - logs[0]
    close(float(np.max(abs(logs[3] - logs[0] - v0 - v1))), 0)
    nodes, weights = np.polynomial.legendre.leggauss(36)
    result = 0.0
    for s, u in zip((nodes + 1) / 2, weights / 2):
        for t, v in zip((nodes + 1) / 2, weights / 2):
            tilted = logs[0] + s * v0 + t * v1
            prob = np.exp(tilted - tilted.max())
            prob /= prob.sum()
            result += u * v * (prob @ (v0*v1) - (prob @ v0)*(prob @ v1))
    x = ratio**length
    reference = 2 * math.log((1 + x)**2 / (1 + x*x))
    close(result, reference)
    print(f"slow spin integrated covariance={result:.12g} corner mixed={reference:.12g}")


def slab_spectrum():
    # An inhomogeneous positive spin ring. The odd-slab marginal spans the
    # range of P0. Its symmetric matrix for P0 P1 P0 is B^T B.
    half = 8
    assignments = np.array(list(itertools.product((-1., 1.), repeat=half)))
    log_weight = np.zeros((len(assignments), len(assignments)))
    for site in range(half):
        even = assignments[:, site, None]
        left = assignments[None, :, (site - 1) % half]
        right = assignments[None, :, site]
        log_weight += even * ((1.35 + 0.02 * site) * left + 1.3 * right)
        log_weight += 0.012 * (site - 3) * even + 0.01 * right
    weight = np.exp(log_weight - log_weight.max())
    weight /= weight.sum()
    odd, even = weight.sum(axis=0), weight.sum(axis=1)
    normalized = weight / np.sqrt(even[:, None] * odd[None, :])
    eigenvalues, eigenvectors = np.linalg.eigh(normalized.T @ normalized)
    f = assignments[:, 0] - odd @ assignments[:, 0]
    g = assignments[:, 4] - odd @ assignments[:, 4]
    covariance = odd @ (f*g)
    coefficients = (eigenvectors.T @ (np.sqrt(odd)*f)) * (
        eigenvectors.T @ (np.sqrt(odd)*g))
    for power in (0, 1, 2):
        close(float((eigenvalues**power) @ coefficients), covariance)
    eta = 0.2
    mapped = 2*eigenvalues / (1-eta) - 1
    normalization = 2*((1+eta)/(1-eta))**2 - 1
    polynomial = (2*mapped**2 - 1) / normalization
    slow = eigenvalues > 1-eta
    slow_pair = polynomial[slow] @ coefficients[slow]
    fast_pair = polynomial[~slow] @ coefficients[~slow]
    close(float(fast_pair + slow_pair), covariance)
    bound = math.sqrt((odd @ (f*f)) * (odd @ (g*g))) / normalization
    if abs(fast_pair) > bound + 1e-10:
        raise AssertionError((fast_pair, bound))
    print(f"slab degree=2 covariance={covariance:.12g} slow={slow_pair:.12g} "
          f"filtered fast={fast_pair:.12g} fast bound={bound:.12g}")


if __name__ == "__main__":
    four_dimensional_gaussian()
    spin_square()
    slab_spectrum()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak if sys.platform == "darwin" else peak * 1024
    print(f"peak resident bytes {peak_bytes}")
    if peak_bytes >= 2_000_000_000:
        raise MemoryError("2 GB budget exceeded")

