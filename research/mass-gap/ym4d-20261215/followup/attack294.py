"""RP294 finite diagnostics. Run with Python 3, numpy and scipy.

No Wilson samples or physical calibration. The conditional kernel quadrature
and finite Gaussian comparisons are floating-point checks only.
"""
from fractions import Fraction as F
from math import cos, exp, log, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import i1e


def fixed_pin_constants():
    field, chord, alignment = F(71, 20), F(6, 5), F(4, 5)
    assert 1 - (2 / field) ** 2 > alignment ** 2
    one = field - 1 + alignment - chord
    two = field + 2 * (alignment - chord)
    speed = 2 / (field - 2) * max(1 / one, 2 / two)
    assert (one, two) == (F(43, 20), F(11, 4))
    assert speed == F(320, 341) < F(19, 20)
    assert chord**2 / (2 * (1 + 2 / field)) > 4 - field == F(9, 20)
    # Ignoring the initial opposing spins in the second update would remove
    # the need to use the alignment event. The actual worst-case product fails.
    assert (2 / (field - 2)) ** 2 > 1
    print("fixed-pin speed bound before o(1)", speed)


def polar_law(a):
    def w(theta):
        return exp(-a * (1 - cos(theta))) * sin(theta)**2
    def integral(f, upper):
        return quad(f, 0, upper, epsabs=1e-15, epsrel=1e-12)[0]
    z = integral(w, pi)
    et = integral(lambda t: (1 - cos(t)) * w(t), pi) / z
    assert 0 < et <= 1.5 / a

    def quantile(q):
        return brentq(lambda t: integral(w, t) / z - q, 0, pi, xtol=1e-14)
    def derivative(t, normalize=True):
        shift = et if normalize else 0.
        return integral(lambda s: (1 - cos(s) - shift) * w(s), t) / w(t)
    return quantile, derivative


def polar_checks():
    # A conditional SU(2) spin with three aligned staples, a fourth oblique
    # staple, and two independent bond spins gives resultant norm in [1.55,6].
    for a in (8., 32., 128.):
        step = 1e-4 * a
        q, d = polar_law(a)
        qp, qm = (polar_law(a + sign * step)[0] for sign in (1, -1))
        for p in (.025, .25, .5, .75, .975):
            numeric = (qp(p) - qm(p)) / (2 * step)
            assert abs(d(q(p)) - numeric) < 3e-7 * abs(numeric)
            # Omitting the derivative of the conditional partition reverses sign.
            assert d(q(p), False) > 0 > numeric
    print("SU(2) polar derivative finite differences pass")


def mixed_derivative_check():
    # The two-bond Wilson conditional integral with all staples equal and
    # independently rotated pins has a closed Haar integral 2 I_1(a) / a.
    for beta in (1.5, 3., 8.):
        def log_kernel(t, s):
            r = sqrt((4 + cos(t) + cos(s))**2 + (sin(t) + sin(s))**2)
            a = beta*r
            return a + log(2*i1e(a)/a)

        step = 2e-4
        mixed = sum(i*j*log_kernel(i*step, j*step)
                    for i in (-1, 1) for j in (-1, 1)) / (4*step**2)
        def moment(n):
            return quad(lambda t: exp(6*beta*(cos(t) - 1))*sin(t)**n,
                        0., pi, epsabs=1e-14)[0]
        variance = moment(4) / (3*moment(2))
        assert abs(mixed - beta**2 * variance) < 5e-7
        assert abs(mixed - beta * variance) > 1e-2
    print("two-bond mixed log derivative passes")


def pin_monotonicity_control():
    # Independent spins x and y. Pin x, leave y coherent. f=xy is erased
    # by conditioning on x alone. Dropping y from the erased set lets the
    # smaller rough projection recover f. Raw exterior losses still order.
    x = np.array([1., 1., -1., -1.])
    y = np.array([1., -1., 1., -1.])
    f = x * y
    unit = np.ones(4)
    avg = np.outer(unit, unit) / 4
    px, py = (avg + np.outer(v, v) / 4 for v in (x, y))
    assert np.linalg.norm((px - avg) @ f) == 0
    assert np.array_equal((np.eye(4) - py) @ f, f)
    assert np.all(np.linalg.eigvalsh(py - avg) >= -1e-12)
    print("separate rough-projection monotonicity fails as required")


def gaussian_loss(m, rho, k):
    # Exact finite segment. Compute the averaged moment from the precision,
    # independently of the analytic upper from the time-average predictor.
    diag = np.full(m, 1. + rho**2)
    diag[0] = diag[-1] = 1.
    ev, vec = eigh_tridiagonal(diag, np.full(m - 1, -rho))
    assert min(ev) > 0
    weights = vec[0]**2 / ev
    assert abs((1 - rho**2) * weights.sum() - 1) < 1e-7
    loss = np.dot(weights, -np.expm1(-k * np.log1p(ev))) / weights.sum()
    if m == 16:
        cov = rho**np.abs(np.subtract.outer(np.arange(m), np.arange(m))) / (1 - rho**2)
        direct = np.linalg.matrix_power(np.linalg.solve(cov + np.eye(m), cov), k)
        assert abs(1 - (cov @ direct)[0, 0] / cov[0, 0] - loss) < 1e-10
    return loss


def controls():
    # An arbitrary diverging shortening factor o(M), chosen here as sqrt(M)
    # for finite tests. It is not a running-coupling model.
    previous = None
    for m in (16, 64, 256):
        h = int(sqrt(m))
        gap, soft = exp(-1 / m), exp(-1 / m**2)
        short = gaussian_loss(m, gap, m)
        full = gaussian_loss(m, gap, m * m)
        massless = gaussian_loss(m, soft, m * m)
        for value, rho, wait, length in ((short, gap, m, h),
                                         (massless, soft, m*m, m)):
            bound = (sqrt(2 * length * (1 - rho)) +
                     sqrt(2 * wait * (1 - rho**2) / length))**2
            assert 0 < value <= bound + 1e-9
        d = [(1 - gap)**2, (1 + gap)**2]
        correlation = max(abs((1 - x)/(1 + x)) for x in d)
        assert full >= 1 - ((1 + correlation)/2)**(m*m) - 1e-9
        if previous:
            assert short < previous[0] and massless < previous[1]
        previous = short, massless
        print("M, gapped short, gapped full, soft full", m,
              *(f"{x:.7f}" for x in (short, full, massless)))


if __name__ == "__main__":
    fixed_pin_constants()
    polar_checks()
    mixed_derivative_check()
    pin_monotonicity_control()
    controls()
