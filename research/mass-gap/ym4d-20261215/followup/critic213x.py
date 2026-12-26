"""Finite tests of CR213x. Python 3, NumPy and SciPy. No Wilson limit inferred."""
from math import cos, exp, pi, sinh, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.special import i0


def harmonic():
    # First chaos on a stationary path. Build the stiffness from the action.
    # The off-diagonal prediction is computed in its eigenvectors.
    ds = (0.03, 1.0, 4.0)
    for b in (1, 3, 10, 30):
        a, n = 2, b + 8
        for energy in (0.001 / b, 0.8 / b, 2.0):
            r = exp(-energy)
            stiffness = np.diag(np.full(n, r + 1/r))
            stiffness[0, 0] = stiffness[-1, -1] = 1/r
            off = np.eye(n, k=1)
            stiffness -= off + off.T
            eig, v = np.linalg.eigh(stiffness)
            embedding = v.T * np.sqrt(2*sinh(energy) / eig)[:, None]
            rows = embedding[:, a:a+b+1]
            gram = rows.T @ rows
            assert_allclose(gram, r**np.abs(np.subtract.outer(
                np.arange(b+1), np.arange(b+1))), atol=3e-10)
            lo, hi = rows[:, 0], rows[:, -1]
            # Conditional mean of one normalized Gaussian row given noisy midpoint
            # followed by averaging out the added Gaussian.
            u = r**(b//2) * r/(1+r) * (rows[:, :-1] + rows[:, 1:]).mean(1)
            assert np.linalg.norm((lo+hi)/2-u)**2 <= 1-r**b + 1e-10
            assert (u*eig) @ u <= 4*(1-r**(2*b))/b**2 + 1e-10
            for d in ds:
                for s in (np.exp(-d*b*b*eig), (eig <= 1/(d*b*b))):
                    k = (lo*s) @ hi
                    assert 0.5*(1-r**b) <= 1-abs(k)+1e-9
                    assert 1-k <= (1+(1+sqrt(8*d))**2)*(1-r**b)+1e-9
        # A second arc matters on an ordinary short circle.
        length, r = 2*b+3, exp(-0.5/b)
        shift = np.roll(np.eye(length), 1, axis=0)
        c = np.linalg.inv((r+1/r)*np.eye(length) - shift - shift.T)
        assert_allclose(c[0, b]/c[0, 0], (r**b+r**(length-b))/(1+r**length))
        assert abs(c[0, b]/c[0, 0] - r**b) > 0.02

    # A contraction that swaps endpoints violates (2) without positivity.
    x, y = np.array([1., 0.]), np.array([0.6, 0.8])
    z = (x-y) / np.linalg.norm(x-y)
    swap = np.eye(2) - 2*np.outer(z, z)
    assert_allclose(swap @ swap, np.eye(2), atol=1e-13)
    assert x @ swap @ y > (1+x@y)/2 + 0.1


def projections():
    # Noncommuting updates. Removing repeated visits must fail somewhere.
    eye = np.eye(2)
    theta = np.arange(-4, 5) * 0.012
    axes = np.column_stack((np.cos(theta), np.sin(theta)))
    p = [np.outer(a, a) for a in axes]
    repeated = list(range(len(p))) * 100
    b, loss = eye, np.zeros_like(eye)
    for i in repeated:
        b = p[i] @ b
        loss += eye-p[i]
    residual = eye-b.T@b
    assert np.linalg.eigvalsh(4*loss-residual)[0] > -1e-10
    assert np.linalg.eigvalsh(4*loss/100-residual)[0] < -0.1


def cylinder():
    # Construct the two classes of links and their oriented plaquette incidences.
    s, b = 5, 7
    sid = lambda x, t: x+s*t
    tid = lambda x, t: s*(b+1)+x+s*t
    incidence = np.zeros((s*b, s*(2*b+1)))
    for t in range(b):
        for x in range(s):
            row = incidence[x+s*t]
            row[sid(x, t)], row[sid(x, t+1)] = -1, 1
            row[tid(x, t)], row[tid((x+1) % s, t)] = -1, 1
    hess = incidence @ incidence.T
    lam = 2-2*cos(pi/(b+1))
    assert_allclose(np.linalg.eigvalsh(hess)[0], lam)
    w = np.repeat(np.sin(pi*np.arange(1, b+1)/(b+1)), s)
    w /= np.linalg.norm(w)
    z = 2*pi*np.arange(8192)/8192-pi
    u = np.cos(z)
    for beta in (2., 5., 8.):
        # Tilted derivative using quadrature, compare to the analytic moments.
        wt = np.exp(beta*u)
        slope = 1 - 1/(wt*wt.mean())
        wt /= wt.sum()
        mean = wt @ slope
        var = wt @ ((slope-mean)**2)
        p = i0(beta)**-2
        assert_allclose([mean, var], [1-p, p*(1-p)], rtol=1e-10)
        cov = var*np.diag(w*w)+mean**2*np.outer(w, w)
        per_link = np.diag(incidence.T @ cov @ incidence)
        exact = (1-p)**2 * lam + 4*p*(1-p)
        assert_allclose(per_link.sum(), exact, atol=1e-13)
        assert exact-per_link[:s*(b+1)].sum() > var
        # Substitute the log derivative in L v / v away from both poles.
        x = beta*(1-u)
        a = beta*(u-1)/3
        by_derivative = 1+beta*u+(3*u-beta*(1-u*u))*a-(1-u*u)*(beta/3+a*a)
        by_square = 1+beta+(1+u)*(-4*x/3+(2+u)*x*x/9)
        assert_allclose(by_derivative, by_square, atol=1e-12)
        assert by_derivative.min() >= beta-5/3

    # The temporal sector carries no initial holonomy dependence.
    angles = 2*pi*np.arange(31)/31
    assert abs(np.exp(1j*(angles+0.8)).mean()) < 1e-14
    assert_allclose(np.linalg.eigvalsh([[1., -1.], [-1., 2.]])[0],
                    (3-sqrt(5))/2)


if __name__ == "__main__":
    harmonic()
    projections()
    cylinder()
    print("CR213x: harmonic compressions, ordered projections and angle controls passed")
