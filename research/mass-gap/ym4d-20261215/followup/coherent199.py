"""Finite diagnostics for CA199, no Wilson samples or large-volume fits."""

from itertools import product
from math import ceil, exp, expm1
import numpy as np


def trace_check():
    # A positive, nonconstant-row transfer.  Work in the original basis.
    T = np.array([[4., 1., .5], [1., 2., .25], [.5, .25, 1.]])
    lam, V = np.linalg.eigh(T)
    T /= lam[-1]
    s, d = 37, 2
    powers = [np.linalg.matrix_power(T, j) for j in range(s + 1)]
    Z = np.trace(powers[s])
    # Slab mark depends on endpoints only, making the contact form explicit.
    marks = [np.array([[0., 2., -1.], [1., 1., 3.], [1., -2., 0.]]),
             np.array([[2., 1., 0.], [-2., 1., 1.], [.5, -1., 1.]])]
    for parity in (-1, 1):
        f = [(g + parity * g.T)/2 for g in marks]
        B = [g * powers[d] for g in f]
        def gram(j):
            return np.array([[np.trace(a @ powers[j-d] @ b @ powers[s-d-j])/Z
                              for b in B] for a in B])
        diag = np.array([[np.trace((a * b * powers[d]) @ powers[s-d])/Z
                          for b in f] for a in f])
        def psd(M):
            assert np.max(abs(M - M.T)) < 1e-10
            assert np.linalg.eigvalsh(M).min() > -1e-10
        for j in range(d, s//2):
            psd(parity * gram(j))
            psd(parity * (gram(j)-gram(j+1)))
        # Varying marks on a nonperiodic segment of an arithmetic grid.
        k, D = 5, 4
        blocks = [[diag if j == l else gram(abs(j-l)*D)
                   for j in range(k)] for l in range(k)]
        G = np.block(blocks)
        psd(G)
        cap = diag + 2 * sum(parity * gram(j*D) for j in range(1, k))
        psd(np.kron(np.eye(k), cap)-G)
        if parity == -1:
            assert np.trace(gram(d)) < -.01  # wrong reversal sign fails
        else:
            assert np.trace(gram(d)) > .01
    a, b = [g * powers[d] for g in marks]
    A, B = V.T @ a @ V, V.T @ b @ V
    r = np.linalg.eigvalsh(T)
    for j in range(d+1, s-d):
        def corr(t):
            return np.trace(a @ powers[t-d] @ b @ powers[s-d-t])/Z
        got = 2*corr(j)-corr(j+1)-corr(j-1)
        u, v = j-d, s-d-j
        w = -(r[None, :]-r[:, None])**2*r[None, :]**(u-1)*r[:, None]**(v-1)
        assert abs(got - (A*B.T*w).sum()/Z) < 1e-12


def missing_sheet():
    # Spatial field constant in x,y, with transverse difference in z.
    n = 13
    D = (np.eye(n)-np.roll(np.eye(n), 1, axis=0))/np.sqrt(2.)
    a = np.tile(D, (n*n, 1))
    assert np.linalg.norm(a.sum(axis=0)) < 1e-12
    sheet = a[::n].sum(axis=0)/n
    np.testing.assert_allclose(sheet @ sheet, n*n)
    # A row odd in every axis need not sum to zero.
    r, s = 5, 23
    field = np.zeros((s,)*3)
    for axis in range(3):
        field[tuple(r if i == axis else 0 for i in range(3))] = 1.
    odd = np.prod([np.roll(field, -r, i)-np.roll(field, r, i)
                   for i in range(3)], axis=0)
    assert odd.sum() == 1.
    for i in range(3):
        reflected = np.roll(np.flip(odd, axis=i), 1, axis=i)
        # Reflection in the observable argument interchanges the two reads.
        f = np.roll(np.flip(field, axis=i), 1, axis=i)
        q = np.prod([np.roll(f, -r, j)-np.roll(f, r, j) for j in range(3)], axis=0)
        np.testing.assert_array_equal(q, -reflected)


def dynamics():
    for M, d, T in product((27, 101), (2, 5), (1., 3.)):
        n = ceil(M*T/d)
        for E in (.001, 1., 5.):
            rho = exp(-E*d/M)
            times = np.arange(n)
            C = rho**abs(times[:, None]-times)
            a = np.mean(rho**times)
            assert exp(-E*T) <= a + 1e-14 and a*a <= C.mean()+1e-14
            assert C.mean() <= 1/n + 2/(E*T) + 1e-14
            # A time-odd difference in a reversible one-mode path.
            j = np.arange(n+1)
            R = rho**abs(j[:, None]-j)
            X = np.diff(np.eye(n+1), axis=0)
            V = X @ R @ X.T / (2*(1-rho))
            np.testing.assert_allclose(V.mean(), (1-rho**n)/(n*n*(1-rho)))
            assert (1-rho**n)/(n*n*(1-rho)) <= 1/n + 1e-13
    for t in (2., 10., 100.):
        massless = -expm1(-t)/t
        ratio = (-expm1(-t-1)/(t+1))/massless
        assert ratio > t/(t+1)-1e-14 and ratio > exp(-1.)
        assert abs(exp(-t-1)/exp(-t) - exp(-1.)) < 1e-13


if __name__ == '__main__':
    trace_check()
    missing_sheet()
    dynamics()
    print("CA199 finite signed trace, grid, difference, sheet, odd row and band controls passed")
