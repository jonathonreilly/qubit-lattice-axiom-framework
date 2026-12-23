"""Finite controls of TR, AD and IR. These tests cannot check a continuum limit."""
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt
import numpy as np
from scipy.integrate import quad


def powers():
    a, h, m = F(849, 100), F(201, 100), F(14, 5)
    h0, m0 = F(5, 2), F(49, 10)
    x = F(9, 17)
    assert 2*a*(x-F(1, 2)) == F(849, 1700)
    assert x + F(1, 40000) < F(1, 2) + 1/(4*a)
    assert 2*a/(a+F(1, 2)) > F(15, 8)
    short = [3*h0/4-m0+3*h/2, 4*h0-a-m0+3*h/2,
             m0/2+h0+3*h/2-a, m0/2+h0+h-a, m0/2+3*h-a,
             7*h/2-a, 3*h/2+2*h0-a]
    assert max(short) == F(-1, 100)
    c = m/2+h/2-a
    assert c+4 < -2 and c+6 < 0 and c+8 < 2
    assert m/2+h-a+4 > -2  # counting every swap individually loses the comparison
    smoothed = F(3, 4)-m+2-m/2
    interp = F(3, 7)*smoothed + F(4, 7)
    assert interp == -F(1, 20)
    assert F(3, 7)/4+F(4, 7)/32 == F(1, 8)
    eta = -a/4+F(3, 8)
    assert eta < -F(17, 10)
    assert eta+F(1, 2) < -1 and -F(1, 2)+eta/2+F(1, 4) < -1
    assert 2-9*a/10+2*h < -1
    r0 = F(451, 100)
    assert -a+2+r0 < -1
    schur = 1+r0-a+F(5, 2)
    assert schur < 0 and schur+F(1, 2) > 0
    print('short, contact, interpolated, Schur, old cap', max(short), 4+c,
          interp, schur, schur+F(1, 2))


def angle():
    # Equal-component and off-axis measurements. Check the
    # translated radial integral against a nonnegative periodic test.
    min_arc = 50.
    min_mass = 100.
    for scale, shape in product([0., .1, 1., 14., 500.],
                                [[1., 1., 1.], [0., -1., 0.], [.4, .2, -.37]]):
        q = scale * np.array(shape)
        axis = np.argmax(abs(q))
        direction = np.eye(3)[axis] * (1 if q[axis] >= 0 else -1)
        def phi(t):
            point = q+t*direction
            return sqrt(1 + point @ point)
        length = phi(20) - phi(0)
        mass = quad(lambda t: (1+np.cos(3*phi(t)))**2, 0., 20.,
                    epsabs=1e-9, limit=200)[0]
        assert length >= 20/sqrt(3)-1 and mass >= 3*pi
        min_arc, min_mass = min(min_arc, length), min(min_mass, mass)
    print('minimum angular span and test integral', min_arc, min_mass)
    # Three-dimensional Gaussian translation, with the singular test in AD.
    # Compare the score pairing with the radial divergence by quadrature.
    errors = []
    for delta in [1., .04, .0001]:
        def density(r):
            return sqrt(2/pi)*r*r*np.exp(-r*r/2)
        def b(r):
            return r*np.sqrt(1+r*r)/(r*r+delta)*np.cos(np.sqrt(1+r*r))
        lhs = quad(lambda r: density(r)*(2*b(r)/r + b(r+1j*1e-16).imag/1e-16),
                   0, 14, epsabs=1e-12, epsrel=1e-12)[0]
        rhs = quad(lambda r: density(r)*r*b(r), 0, 14,
                   epsabs=1e-12, epsrel=1e-12)[0]
        errors.append(abs(lhs-rhs))
    assert max(errors) < 1e-10
    print('radial divergence residual', max(errors))


def lower_rank():
    n = 36
    q, _ = np.linalg.qr(np.random.default_rng(117).normal(size=(n, n)))
    weights = np.linspace(.5, .9, n)
    # Nonorthogonal observations, with five low and five high directions.
    p = q @ np.diag(np.sqrt(weights)) @ q.T
    basis = np.eye(n)
    pieces = [p @ basis[:, s] for s in [slice(5), slice(5, -5), slice(-5, None)]]
    small, middle, high = [x @ x.T for x in pieces]
    floor = np.linalg.eigvalsh(p @ p.T)[0]
    forced = n - np.trace(small + high)/floor
    actual = np.linalg.matrix_rank(middle, tol=1e-10)
    assert n/3 < forced <= actual == n-10
    # Diagonal lower alone would not justify a rank conclusion.
    fake = np.ones((n, n)) * floor
    assert np.diag(fake).min() >= floor and np.linalg.matrix_rank(fake) == 1
    print('rank lower, actual, diagonal-only example', forced, actual, 1)


if __name__ == '__main__':
    powers()
    angle()
    lower_rank()
