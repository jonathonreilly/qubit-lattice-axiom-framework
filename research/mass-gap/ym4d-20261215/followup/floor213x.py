"""FL213x finite controls. Python 3 with NumPy and SciPy. No Wilson floor assumed."""
from fractions import Fraction as F
from math import exp, floor, log, pi

import numpy as np
from scipy.special import ive, kv, roots_legendre


def bad_length(points, weights, threshold):
    # A strict violation containing a first and last atom gives this open
    # interval of possible observation points. Take their exact union.
    intervals = []
    for i, x in enumerate(points):
        mass = F(0)
        for j in range(i, len(points)):
            mass += weights[j]
            y = points[j]
            width = mass/threshold
            if width > y-x:
                intervals.append((y-width, x+width))
    total, edge = F(0), None
    for a, b in sorted(intervals):
        if edge is None or a > edge:
            edge = a
        if b > edge:
            total += b-edge
            edge = b
    return total


def covering():
    for n in (1, 3, 7, 11):
        x = [F((i+1)**2, n*n) for i in range(n)]
        weights = [F(2*(i+1), n*(n+1)) for i in range(n)]
        for k in [F(1, 4), F(2), F(7, 3), F(16), F(67)]:
            size = bad_length(x, weights, k)
            assert k*size <= 2
            if n == 1:
                assert k*size > 1  # a one-sided constant would be false


def increments():
    # Finite positive return sequences. Find the maximal density independently
    # over all consecutive blocks of atoms, including the observation point.
    beta, stop = 5., 60
    lag = np.arange(stop + 1)
    laws = [0.2*np.exp(-lag/40) + 0.8*np.exp(-lag/3),
            np.exp(-lag/8), (1+lag)**(-2.0)]
    D = np.array([-log(c[-1])/beta for c in laws])
    weights = 2.**(-np.arange(1, 4))/(1 + D)
    logc = np.log(laws)
    atom_mass = weights @ (-np.diff(logc[:, 1:], axis=1))/beta
    x = np.log(np.arange(2, stop+1))/beta
    csum = np.r_[0., np.cumsum(atom_mass)]
    assert np.all(atom_mass > 0) and csum[-1] < 1
    i, j = np.triu_indices(len(x))
    for m in (5, 17, 32, 58):
        for frac in (0.02, 0.5, 0.999):
            t = log(m+frac)/beta
            assert floor(exp(beta*t)) == m
            K = np.max((csum[j+1]-csum[i])/(np.maximum(x[j], t)-np.minimum(x[i], t)))
            for k in range(1, stop+1):
                cost = weights * np.abs(logc[:, k]-logc[:, m])
                assert np.all(cost <= K*abs(log(k/m)) + 2e-14)
                if k < m:
                    assert np.all(cost <= K*log((m+frac)/(k+1)) + 2e-14)
                    assert log((m+frac)/(k+1)) <= log(m/k)
    # A jump held at a selected point has unbounded maximal density there.
    assert bad_length([F(1, 3)], [F(1, 2)], F(100)) == F(1, 100)


def lattice_scaled(k, delta):
    # 4D lattice Green function via the heat integral on all four axes.
    # t=k^2/(4v). Numerical quadrature only, truncating v at 80.
    x, w = roots_legendre(192)
    v = 40*(x+1.)
    b = k*k/(2*v)
    return 40*np.dot(w, b*b * np.exp(-(k*delta)**2/(4*v))
                     *ive(k, b)*ive(0, b)**3)


def y(z):
    return z*kv(1, z) if z else 1.


def scalar_controls():
    for mu in (0., 1.3):
        target = y(mu)/(4*pi*pi)
        approx = [lattice_scaled(k, mu/k) for k in (16, 32, 64, 128)]
        errors = np.abs(np.array(approx)/target - 1)
        assert max(errors[1:]/errors[:-1]) < 0.4 and errors[-1] < 4e-4
        print("Lattice k^2 G at 128", mu, f"{approx[-1]:.9g}")
    # Exact continuum covariance controls with a mixture of mass exponents.
    mu, A, T = 1.3, 0.8, 1.
    def ratio(beta, t, exponents, u=2.):
        def covariance(v):
            return (sum(exp(A*x)*y(v*mu*exp(x))
                        for x in ((t-s)*beta for s in exponents))
                    + exp((t-T)*A*beta))/v**2
        return covariance(u)/covariance(1.)
    massive = y(2*mu)/y(mu)/4
    assert 0 < massive < 0.25
    exceptional = [0.2, 0.5, 0.8]
    for t in exceptional:
        assert abs(ratio(180., t, exceptional)-massive) < 1e-9
    selected = np.sqrt(2.)/3
    for r in (100, 200, 400):
        nearest = round(selected*r*r)/(r*r)
        assert abs(ratio(r, selected, [nearest])-massive) < 0.2/r
        assert abs(ratio(r, selected, [(selected+T)/2])-0.25) < 1e-8
    print("Two continuum control ratios", f"{massive:.9g}", 0.25)


if __name__ == "__main__":
    covering()
    increments()
    scalar_controls()
