"""Finite diagnostics for GC202. Run with Python 3, NumPy. Not a Wilson simulation."""
from itertools import product
from math import exp, log, sqrt
import numpy as np
from numpy.polynomial import Polynomial as P
from numpy.polynomial.hermite_e import hermegauss


def check():
    beta, j = 1.3, 2
    # One real coordinate of two unit vectors in a four-vector crossing.
    x = np.array([-1., 1.])
    v = np.array([.81, 1.19])
    T = np.outer(v, v) * np.exp(beta * (np.outer(x, x) - 1))
    top = np.linalg.eigvalsh(T)[-1]
    R = T / top
    A = np.linalg.matrix_power(R, j)
    z = lambda n: np.linalg.matrix_power(R, n).trace()
    u = 2 * j + 2
    heat = log(z(u - 1) * z(u + 1) / z(u)**2)
    M = P([0., 0., .2, .7])
    # The nonzero second and third derivatives test the Wick correction.
    W = M - M.deriv(2) / (2 * beta)
    points, weights = hermegauss(8)
    weights /= weights.sum()
    est = e2 = wrong = 0.
    for i, k, w in product(range(2), repeat=3):
        shifted = x[i] + x[k] + points / sqrt(beta)
        q = M(x[i]) - W(shifted - x[i])
        r = M(x[k]) - W(shifted - x[k])
        assert abs(weights @ (q + r)) < 1e-12
        wrong = max(wrong, abs(weights @ (M(x[i]) - M(shifted - x[i])
                                           - M(x[i]) + M(x[k]))))
        assert abs(weights @ q - (M(x[i]) - M(x[k]))) < 1e-12
        # Each term uses just the short arm and the actual opposite arm.
        for arm, denom in [(A, z(u - 1)), (A @ R, z(u))]:
            p = A[i, w] * R[i, k] * arm[k, w] / denom
            e2 += p * M(x[w])**2 * (weights @ (q*q))
            if denom == z(u):
                est += p * M(x[w]) * (weights @ q)
    r, U = np.linalg.eigh(R)
    mat = U.T @ np.diag(M(x)) @ U
    exact = (r[0]*r[1])**j * (r[0]-r[1])**2 * mat[0, 1]**2 / z(u)
    assert abs(est - exact) < 1e-12 and exact > 0
    assert wrong > .1 and est**2 <= 2 * e2 * heat
    # A separate non-product tilt. Conditional costs can use only marginals.
    ref = np.array([.1, .2, .7])
    q = np.array([[1., 7., 3.], [4., 1., 1.], [2., 5., 8.]]) / 32
    f = np.array([-2., 1., 0.])
    assert abs(f @ ref) < 1e-12 and abs(q.sum() - 1) < 1e-12
    marg = [q.sum(0), q.sum(1)]
    kl = np.sum(q * np.log(q/np.outer(ref, ref)))
    cost = sum(p @ np.log(p/ref) for p in marg)
    mean = sum(f @ p for p in marg)
    bound = 2 * cost * sum((p + ref) @ (f*f) for p in marg)
    assert cost < kl and mean**2 <= bound
    # Independent two-state spectrum, static multiplicity and small mass.
    for a in [.01, .5, 1.]:
        n = 8
        g = lambda k: log(1 + exp(-k*a))
        c = g(n-1) + g(n+1) - 2*g(n)
        b = lambda k: g(k) + log(13) - 2*k
        assert abs(c - b(n-1) - b(n+1) + 2*b(n)) < 1e-13
        assert abs(exp(c) - 1 - exp(-(n-1)*a)*(1-exp(-a))**2 /
                   (1+exp(-n*a))**2) < 1e-13
    print("GC202 Gaussian crossing, Wick defect, entropy and static controls OK")


if __name__ == "__main__":
    check()
