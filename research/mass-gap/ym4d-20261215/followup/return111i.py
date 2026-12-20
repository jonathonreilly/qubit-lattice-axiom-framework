"""Checks of IR111i. Finite Fourier, quadrature and exact exponent tests."""

from fractions import Fraction
from itertools import combinations
from math import lgamma
import os

import numpy as np
from scipy.special import roots_genlaguerre, roots_hermitenorm

from check111i import close, memory


def current():
    # Compare the 4D curl projection at each frequency with the
    # current pairing through the scalar inverse Laplacian.
    size = 5
    point = np.indices((size,)*4)
    diff = np.moveaxis(np.exp(2j*np.pi*point/size)-1, 0, -1).reshape(-1, 4)
    matrix = np.zeros((len(diff), 6, 4), dtype=complex)
    for p, (i, j) in enumerate(combinations(range(4), 2)):
        matrix[:, p, j] = diff[:, i]
        matrix[:, p, i] = -diff[:, j]
    freq = matrix[1:]
    p = freq @ np.linalg.pinv(freq, rcond=1e-10)
    norms = np.sum(abs(diff[1:])**2, axis=1)
    close(p, (freq @ freq.conj().transpose(0, 2, 1))/norms[:, None, None])
    close(np.trace(p, axis1=1, axis2=2), 3)
    # Two opposite unit edges. Constant and linear terms cancel.
    x = np.array([[0., 0, 0, 0], [0., 1, 0, 0]])
    y = x + [1., 0, 0, 0]
    z = y[:, None, :] - x[None, :, :]
    j = np.array([1., -1.])
    close(j @ np.ones((2, 2)) @ j, 0)
    close(j @ z[:, :, 0] @ j, 0)
    assert j @ (4*z[:, :, 0]**2 - np.sum(z*z, axis=2)) @ j == 2
    assert np.array([1., 0]) @ np.ones((2, 2)) @ np.array([1., 0]) != 0
    print("Fourier currents, projection rank and inverse-time cancellations passed")


def gaussian():
    # Independent normal variables in one colour. Cube their expectation
    # to do all colours before centering.
    nodes, weights = roots_hermitenorm(64)
    weights /= weights.sum()
    variance = 0.46
    x = np.sqrt(variance)*nodes[:, None]
    for cross in (0.0, 0.08, 0.27, 0.45):
        y = cross/variance*x + np.sqrt(variance-cross**2/variance)*nodes[None, :]
        value = (weights @ np.exp(-x*x-y*y) @ weights)**3
        formula = ((1+2*variance)**2-4*cross**2)**(-1.5)
        close(value, formula)
    # Synthetic covariance c(t)=t^-4, V=1. Return expansion coefficients
    # give the density via factorials. Integrate this by Laguerre quadrature.
    t = 1.3
    r, mass = roots_genlaguerre(90, 0)
    density = np.zeros_like(r)
    a = 1/27
    for k in range(1, 19):
        a *= (4/9)*(k+0.5)/k
        density += a*np.exp((8*k-1)*np.log(r/t)-lgamma(8*k))
    close((mass @ density)/t, (9-4/t**8)**(-1.5)-1/27)
    assert density.min() > 0
    print("Three-colour radial formula and inverse spectral series passed")


def powers():
    m, u, r = Fraction(1, 300), Fraction(1, 70), Fraction(1, 36)
    assert 4*m < u
    assert max(2*u+r, 4*r+u)-Fraction(1, 2) < u-3*r/2
    assert max(16*r+3*u/2-Fraction(1, 2), u+6*m-4*r,
               3*m+3*u/2-3*r/2, 6*m+2*u-3*r) < Fraction(-1, 120)
    print("4D chart and rare-mass exponents passed")


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
        assert os.environ[name] == "1"
    for test in (current, gaussian, powers):
        test()
        memory()
    print("Finite diagnostics, peak RSS below 1.5 GB. No Wilson sampling.")
