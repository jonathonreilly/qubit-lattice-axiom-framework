"""Finite checks for RC103i and SQ103i. No sampling of an interacting Wilson law."""

import itertools as it
import math
import os
import resource
import sys

import numpy as np
from scipy.special import ive, roots_genlaguerre


def check(a, b, tol=1e-10):
    err = float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert err < tol, err


def curl_test():
    side = 4
    points = list(it.product(range(side), repeat=3))
    edges = {(x, i): k for k, (x, i) in enumerate(it.product(points, range(3)))}
    faces = list(it.product(points, it.combinations(range(3), 2)))
    matrix = np.zeros((len(faces), len(edges)))
    keep = np.zeros(len(faces), dtype=bool)
    for p, (x, (i, j)) in enumerate(faces):
        def shift(n):
            return x[:n]+((x[n]+1) % side,)+x[n+1:]
        matrix[p, [edges[x, i], edges[shift(i), j], edges[shift(j), i], edges[x, j]]] = [1, 1, -1, -1]
        keep[p] = x[i] % 2 == x[j] % 2 == 0
    projected = matrix @ np.linalg.pinv(matrix)
    cut = matrix.copy()
    cut[~keep] = 0
    block = cut @ np.linalg.pinv(cut)
    sigma = 2*(1-side**-3)/3
    check(np.diag(projected), sigma)
    check(block @ projected, keep[:, None]*projected)
    check(np.sum((projected/sigma)**2, axis=1), 1/sigma)
    check(np.trace(block), 8*(12-8+1))
    check(np.linalg.norm(block-projected)**2,
          np.trace(block)+np.trace(projected)-2*keep.sum()*sigma)
    print("Periodic and cut curl ranks", round(np.trace(projected)), round(np.trace(block)),
          "squared correlation sum", f"{1/sigma:.9f}")


def gaussian_test():
    # Radial quadrature with two independent Gaussian radii and uniform relative angle.
    x, weights = roots_genlaguerre(35, 0.5)
    weights /= weights.sum()
    r = np.sqrt(4*x/3)
    z, w = np.polynomial.legendre.leggauss(40)
    gram = sum(t*np.exp(-(r[:, None]**2 + r**2 - 2*u*np.outer(r, r))/8)/2
               for u, t in zip(z, w))
    v = weights @ np.diag(gram) - weights @ gram @ weights
    check(v, 3*(1-math.sqrt(3/5)) - (3/4)**1.5)
    assert 1.5*v < 1/16 and math.exp(-0.5) > 0.5
    # The unaveraged Gaussian kernel would retain linear functions.
    assert 1.5*(1-weights @ gram @ weights) > 1/8
    print("Angularly averaged variance and limiting row bound", f"{v:.10f}", f"{1.5*v:.10f}")


def kernel_test():
    # SU(2) class expansion from the sine integral, independent of the local log limit.
    r = np.array([0., 0.25, 1., 1.75, 3., 5.])
    z, w = np.polynomial.legendre.leggauss(64)
    target = sum(t*np.exp(-(r[:, None]**2+r**2-2*u*np.outer(r, r))/8)/2
                 for u, t in zip(z, w))
    errors = []
    for beta in [40, 160, 640, 2560, 10240]:
        n = np.arange(1, int(15*math.sqrt(beta))+1)
        theta = r[:, None]/math.sqrt(beta)
        characters = n*np.sinc(n*theta/np.pi)/np.sinc(theta/np.pi)
        coeff = (ive(n, beta)/ive(1, beta))**4
        kernel = (characters*coeff) @ characters.T / (coeff @ n**2)
        assert np.linalg.eigvalsh(kernel).min() > -1e-12
        check(kernel[0, 0], 1)
        errors.append(np.max(abs(kernel-target)))
    print("Character kernel errors", *(f"{x:.8f}" for x in errors))
    # The 0.0002 target had not been reached at beta 2560. Keep that miss visible.
    assert errors[-2] > 0.0002
    assert errors[-1] < 0.0002 and max(np.array(errors[1:])/errors[:-1]) < 0.3


def trace_test():
    # Four-row product with no common singular basis. Sum row states directly.
    rng = np.random.default_rng(407)
    phi = rng.uniform(0.02, 0.4, (4, 3, 4))
    assert np.max(np.linalg.norm(phi, axis=2)) <= 1
    prob = np.array([0.2, 0.3, 0.5])
    mean = np.einsum("x,pxj->pj", prob, phi)
    matrices = np.einsum("x,pxa,qxb->pqab", prob, phi, phi)
    cov = matrices-np.einsum("pa,qb->pqab", mean, mean)
    edges = list(it.combinations(range(4), 2))

    def wedge(m):
        return np.array([[m[i, k]*m[j, l]-m[i, l]*m[j, k] for k, l in edges]
                         for i, j in edges])

    def direct(labels):
        kernels = [phi[p] @ phi[p].T for p in labels]
        return math.fsum(math.prod(prob[i]*k[i, j]
                                   for k, i, j in zip(kernels, state, state[1:]+state[:1]))
                         for state in it.product(range(3), repeat=len(labels)))

    for word in [(0, 1, 2, 3), (1, 3, 1, 2), (2, 2, 2, 2), (0, 0, 1, 3)]:
        prod = np.eye(4)
        exterior = np.eye(6)
        bound = 2.
        for p, q in zip(word[-1:]+word[:-1], word):
            m = matrices[p, q]
            prod = prod @ m
            ext = wedge(m)
            exterior = exterior @ ext
            assert np.linalg.norm(ext) <= np.linalg.norm(cov[p, q]) + 1e-15
            bound *= np.linalg.norm(cov[p, q])
        single = direct(word)
        double = direct(word*2)
        check(single, np.trace(prod), 1e-14)
        check(double, np.trace(prod @ prod), 1e-14)
        check(single**2-double, 2*np.trace(exterior), 1e-14)
        assert abs(single**2-double) <= bound + 1e-15
    print("Direct cyclic sums and all exterior traces passed")


if __name__ == "__main__":
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
        assert os.environ[key] == "1"
    curl_test()
    gaussian_test()
    kernel_test()
    trace_test()
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss*(1 if sys.platform == "darwin" else 1024) < 1_500_000_000
    print("Finite matrix and quadrature tests only")
