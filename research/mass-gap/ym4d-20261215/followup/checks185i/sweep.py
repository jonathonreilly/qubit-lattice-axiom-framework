"""Finite controls for SP, PR and WM. No stochastic simulation."""
import numpy as np
from numpy.linalg import eigh, inv, norm
from scipy.linalg import eigh as generalized
from numpy.polynomial.chebyshev import chebval
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_genlaguerre


def gaussian(n, pin):
    # Scalar Gaussian chain. First-chaos inner product uses covariance.
    mass = 3/n
    shift = np.roll(np.eye(n), 1, axis=0)
    h = (2+mass**2)*np.eye(n)-shift-shift.T
    if pin:
        h = h[1:, 1:]
    cov = inv(h)
    b = np.eye(len(h))
    kernels = []
    maps = []
    for parity in range(2):
        # Forward conditional means on the updated colour.
        which = np.flatnonzero(np.arange(pin, n) % 2 == parity)
        mean = b.copy()
        mean[which] -= h[which]/(2+mass**2)
        maps.append(mean)
        kernels.append(mean.T)
    s = kernels[1] @ kernels[0]
    gram = s.T @ cov @ s
    vals, vecs = generalized(gram, cov)
    q = vals[-1]
    assert 0 < q < 1
    assert abs(q-(2*np.cos(np.pi*pin/n)/(2+mass**2))**2) < 1e-12
    # Test the locality pairing with M and its accelerated polynomial.
    eye = np.eye(len(h))
    u, v = eye[0], eye[n//2-pin]
    spec_u, spec_v = (vecs.T @ cov @ w for w in (u, v))
    k = (n//2-1-pin)//4
    pair = u @ cov @ v
    direct = cov @ kernels[0] @ kernels[1] @ s
    assert norm(direct-gram) < 1e-10
    cosh = np.cosh(k*np.arccosh(2/q-1))
    poly = chebval(2*vals/q-1, [0]*k+[1])/cosh
    assert np.max(abs(poly)) <= 1/cosh+1e-10
    assert abs((spec_u*poly) @ spec_v-pair) < 1e-9
    scale = np.sqrt(cov[0, 0]*cov[n//2-pin, n//2-pin])
    assert pair <= scale/cosh+1e-9
    # Extending locality to an unrestricted power destroys the pairing.
    stale = (spec_u*vals**(n*n)) @ spec_v
    assert stale < .1*pair
    # Spectral split, with threshold deliberately on either side of the gap.
    for r in (.5*(1-q), 2*(1-q), .18):
        slow = (spec_u[vals >= 1-r]**2).sum()
        bound = np.cosh(k*np.arccosh((1+r)/(1-r)))
        assert pair**2/(v @ cov @ v) <= slow+(u @ cov @ u)/bound**2+1e-10
    # The same slow input must work even if the order is changed.
    f = vecs[:, -1]
    g = f.copy()
    for step in range(1, 64):
        g = maps[(step//2) % 2].T @ g
        assert f @ cov @ g >= 1-np.sqrt(2*step*(1-q))-1e-12
    return n*n*(1-q), pair/scale


def tilted():
    # Direct Galerkin test of the two angular sectors, with x=cos(theta).
    x, weight = leggauss(240)
    theta = (x+1)*np.pi/2
    z, rho = np.cos(theta), np.sin(theta)
    exponents = np.arange(12)
    for h in (0, 7, 12, 40, 90):
        w = weight*rho**2*np.exp(h*(z-1))
        if h < 20:
            pol = np.polynomial.legendre.legvander(z, exponents[-1])
            dp = np.polynomial.legendre.legval(
                z, np.polynomial.legendre.legder(np.eye(len(exponents)))).T
        else:
            # Resolve the narrow cap at high tilt in a stable local basis.
            t = h*(1-z[:, None])
            pol = eval_genlaguerre(exponents, .5, t)
            dp = np.zeros_like(pol)
            dp[:, 1:] = h*eval_genlaguerre(exponents[:-1], 1.5, t)
        gap = []
        for angular in (0, 1):
            u = pol*rho[:, None]**angular
            du = -dp*rho[:, None]**(1+angular) + angular*pol*z[:, None]
            # QR orthogonalization in the actual weighted metric.
            _, r = np.linalg.qr(u*np.sqrt(w[:, None]))
            assert np.linalg.cond(r) < 1e6
            hess = (du @ inv(r))*np.sqrt(w[:, None])
            stiffness = hess.T @ hess
            if angular:
                part = (pol @ inv(r))*np.sqrt(2*w[:, None])
                stiffness += part.T @ part
            gap.append(eigh(stiffness)[0][1-angular])
        assert min(gap) >= max(3, h/2)-1e-6
        if h >= 40:
            assert h < min(gap) < h+1
        print("tilt, two trial gaps", h, *gap)


def lines():
    # Lie algebra generators in two-dimensional unitary coordinates.
    a = 1j*np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    rot = lambda j, t: np.cos(t)*np.eye(2) + np.sin(t)*a[j]
    u, v = rot(0, .7), rot(1, .8)
    h = u @ v
    # Use a noncentral test to check the order at the two markers.
    exterior = rot(2, -.38) @ rot(0, .55)
    logweight = lambda g: np.log(3+.5*np.trace(g @ exterior).real)
    delta = .001
    at = lambda t: logweight(h @ rot(2, t))
    exact = (at(2*delta)-2*at(0)+at(-2*delta))/(4*delta**2)

    def mixed(test):
        return sum(i*j*test(i*delta, j*delta) for i in (-1, 1)
                   for j in (-1, 1))/(4*delta**2)
    good = mixed(lambda x, y: logweight(h @ rot(2, x) @ rot(2, y)))
    wrong = mixed(lambda x, y: logweight(rot(2, y) @ h @ rot(2, x)))
    assert abs(good-exact) < 1e-9 and abs(wrong-exact) > .01
    print("marker split, wrong order", abs(good-exact), abs(wrong-exact))


if __name__ == "__main__":
    for pin in (0, 1):
        result = [gaussian(n, pin) for n in (32, 64, 128)]
        assert max(x[0] for x in result) < 20 and min(x[0] for x in result) > 8
        print("pin, scaled scan losses and correlations", pin, np.array(result).tolist())
    tilted()
    lines()
