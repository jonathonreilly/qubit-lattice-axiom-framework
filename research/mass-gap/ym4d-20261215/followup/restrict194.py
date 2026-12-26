"""RP194. Finite Gaussian and single-link controls. Python 3 with NumPy."""
from math import cos, cosh, exp, pi, sinh
import numpy as np


def covariance(n, a, beta):
    t = np.arange(n)
    return np.exp(-a * abs(t[:, None] - t)) / (2.0 * beta * sinh(a))


def precision(n, a, beta):
    # Assemble from the stationary first row and all regression innovations.
    r = exp(-a)
    factor = np.eye(n) - r * np.eye(n, k=-1)
    factor[0, 0] = (1.0 - r*r)**0.5
    return (beta / r) * (factor.T @ factor)


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=3e-9, atol=2e-10)


def interval(b, a, beta):
    n = b + 1
    cov = covariance(n, a, beta)
    p = precision(n, a, beta)
    full = np.linalg.inv(covariance(n + 2, a, beta))
    padded = full[1:-1, 1:-1]
    close(cov @ p, np.eye(n))
    ends = np.zeros(n)
    ends[[0, -1]] = 1
    correction = beta * exp(-a) * np.diag(ends)
    close(padded - p, correction)
    for broken in (p, p + 2.0 * correction, p + np.triu(correction) * (np.arange(n) > 0)):
        assert np.linalg.norm(padded - broken) > 0.2 * np.linalg.norm(correction)
    close(np.linalg.eigvalsh(padded)[0], 2*beta*(cosh(a) - cos(pi/(n+1))))

    # Both linear and quadratic midpoint sums, with the quadratic term centered.
    mid = (np.eye(n)[:-1] + np.eye(n)[1:]) / 2.0
    for linear, quad in ((1., 0.), (0., 1.), (-0.7, 0.3)):
        h = 2 * quad * mid.T @ mid
        c = linear * mid.sum(axis=0)
        gram = np.outer(c, c) + h @ cov @ h
        d = np.trace(gram)
        var = c @ cov @ c + np.trace(h @ cov @ h @ cov) / 2
        q = np.sum(h*h) + np.trace(p @ gram)
        # Compute E(LF)^2 again using the symmetric quadratic part of the drift.
        drift = (h @ p + p @ h) / 2
        close(q, c @ p @ cov @ p @ c + 2 * np.trace(drift @ cov @ drift @ cov))
        assert q >= d * beta / (2*b-1) - 1e-10
        if quad == 0.:
            # The all-row linear Poisson solution witnesses the dual formula.
            cf = covariance(n+2, a, beta)
            rhs = np.pad(c, 1)
            potential = cf @ rhs
            close(full @ potential, rhs)
            close(2*rhs @ potential - potential @ full @ potential, var)
            assert np.min(potential[[0, -1]]) > 0.
            assert var > c @ np.linalg.solve(padded, c)
            close(d, b - .5)
    return np.linalg.eigvalsh(padded)[0]


def link(kappa, n):
    # Gauss-Chebyshev rule of the second kind, half-trace Haar weight.
    theta = np.arange(1, n+1) * pi/(n+1)
    y = np.cos(theta)
    p = np.sin(theta)**2 * np.exp(kappa*(y-1))
    p /= p.sum()
    return np.array([p @ ((y-p@y)**2), (p @ (1-y*y))/3])


def main():
    for b, a, beta in ((2, .35, 1.2), (7, .09, 2.), (19, .003, 2.7)):
        interval(b, a, beta)
    for kappa in (0., 1., 6., 20., 100., 300.):
        v = link(kappa, 384)
        close(v, link(kappa, 768))
        assert np.min(v) > 0
        if kappa == 0:
            close(v, [.25, .25])
        else:
            # Integrating the coordinate derivative by parts on the sphere.
            theta = np.arange(1, 769) * pi/769
            y = np.cos(theta)
            weights = np.sin(theta)**2 * np.exp(kappa*(y-1))
            close(kappa * v[1], np.average(y, weights=weights))
    for m in (12, 48, 192):
        mid = np.ones(m+1)
        mid[[0, -1]] = .5
        for a in (1/m, 1/m**2):
            ratio = m*m*(mid @ mid)/(mid @ covariance(m+1, a, 1.) @ mid)
            print(f"m={m:3d}  ma={m*a:.6g}  scaled Rayleigh={ratio:.8g}"
                  f"  survivor={exp(-2*m*a):.8g}")


if __name__ == "__main__":
    main()
