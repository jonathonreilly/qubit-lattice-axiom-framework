"""IN204. Finite diagnostics only. Requires Python 3 with NumPy."""
import math
import numpy as np

r, beta, eta, lam = 0.55, 2.6, 0.8, 0.07
b, p, k = beta + eta, 1, 2.
left, right, phi = .29*r, beta + .96*eta, .89
a, x0 = 10, 1.6
periods = [(a, 1), (2*a, -2), (3*a, 1)]


def W(z):
    return (z/r)**p * np.exp(lam*(z-r)) * ((b-r)/(b-z))


def h(z):
    w = W(np.asarray(z, complex))
    return (w + np.sqrt(w-1)*np.sqrt(w+1))**(-3)


def angle(x, y):
    return p*np.arctan(y/x) + lam*y + np.arctan(y/(b-x))


def level(x):
    # Implicit upper level curve and its derivative.
    low, high = np.zeros_like(x), np.ones_like(x)*(phi/lam)
    for _ in range(65):
        mid = .5*(low+high)
        use = angle(x, mid) < phi
        low, high = np.where(use, mid, low), np.where(use, high, mid)
    y = .5*(low+high)
    dx = -p*y/(x*x+y*y) + y/((b-x)**2+y*y)
    dy = p*x/(x*x+y*y) + lam + (b-x)/((b-x)**2+y*y)
    return y, -dx/dy


def raw(x):
    return sum(c*np.logaddexp(0., j*(x-x0)) for j, c in periods)


def deriv(z):
    return sum(c*j/(1.+np.exp(-j*(z-x0))) for j, c in periods)


def contour(n):
    # Integrate the actual upper half of the cut contour. The raw test
    # partitions 1+exp(j(z-x0)) have known zeros with signed multiplicities.
    g, weights = np.polynomial.legendre.leggauss(n)

    def grid(u, v):
        return (u+v+(v-u)*g)/2, weights*((v-u)/2)

    t, wt = grid(2*r, beta)
    target = wt*np.exp(-k*h(t))

    def kernel(z):
        return np.sum(target/(np.atleast_1d(z)[:, None]-t), axis=1)

    def arc(z, dz, factor=None):
        if factor is None:
            factor = np.exp(k*h(z))
        return np.sum(dz*factor*deriv(z)*kernel(z)).imag/np.pi

    # Split near the closest poles before quadrature on the upper arc.
    outer = 0.
    for start, stop in [(right, x0), (x0, left)]:
        x, dx = grid(start, stop)
        y, yp = level(x)
        outer += arc(x+1j*y, dx*(1+1j*yp))
    for xx, sign in [(right, 1), (left, -1)]:
        yy, dy = grid(0., level(xx)[0])
        outer += arc(xx+1j*yy, sign*1j*dy)
    # Left to right on the upper slit, with the square-root tip resolved.
    u, du = grid(0., 1.)
    z = r-(r-left)*(1-u)**2
    upper = np.exp(-3j*np.arccos(W(z)))
    bank = arc(z, du*2*(r-left)*(1-u), np.exp(k*upper))
    end = level(x0)[0]
    residues = []
    for j, c in periods:
        y = np.arange(1, 2*j, 2)*np.pi/j
        assert end < np.pi and np.min(abs(y-end)) > .001
        v = x0+1j*y[y < end]
        residues.append(-2*c*np.sum(np.exp(k*h(v))*kernel(v)).real)
    expected = raw(beta)-raw(2*r)
    assert abs((outer+bank+sum(residues))-expected) < 2.e-9
    assert abs(outer+bank-sum(residues)-expected) > .001
    assert abs(residues[1]) > .001 and abs(bank) > 1.e-7
    return outer, bank, sum(residues)


def shape():
    x, y = np.meshgrid(np.linspace(left, right, 145),
                       np.geomspace(.0001, 2., 140))
    keep = angle(x, y) < phi
    x, y = x[keep], y[keep]
    z = x+1j*y
    # Direct inverse check, independent of the square-root sign formula.
    B = np.exp(-np.arccosh(W(z)))
    assert np.max(abs(h(z)-B**3)) < 1.e-12
    u = h(z).real
    assert np.all(u[angle(x, y) >= np.pi/6] < 0)
    assert np.all(u[(x <= r/3) | (x >= beta+.95*eta)] <= h(beta).real/2)
    assert np.any(u > 2*h(beta).real)


def controls():
    g, wt = np.polynomial.legendre.leggauss(96)
    F = lambda x: np.log1p(np.exp(-x))
    K = lambda x: F(x)-2*F(2*x)+F(3*x)
    n = 40
    assert abs(n*np.sum(wt*K(n*(1+g)/2))/2-np.pi**2/36) < 1.e-10
    assert K(0.) == 0 and 0 < K(n) <= np.exp(-n)
    # Avoided crossing. Compute the trace directly at a predicted zero.
    eps = .02
    t = 3*a
    v = x0+2j*math.acos(math.sqrt(1-eps**2)*math.cos(np.pi/(2*t)))
    w = np.exp((v-x0)/2)
    T = np.array([[1, eps*w], [eps*w, w*w]])
    vals = [abs(np.trace(np.linalg.matrix_power(T, j))) for j, _ in periods]
    assert vals[-1] < 1.e-11 and min(vals[:-1]) > .1
    assert angle(x0, v.imag) < np.pi/6 and h(v).real > h(beta).real
    # Global strip count for multiple translated two-state factors.
    J = np.arange(1, 117)
    for ell in np.geomspace(.0001, 10, 95):
        counts = 2*np.floor((J*ell/np.pi+1)/2)
        assert counts.sum() <= 2*ell*J.sum()/np.pi
    # The linear dependence on thickness cannot be uniformly improved.
    for j in [100, 1000]:
        ell = np.pi/j
        roots = np.array([1j*ell, -1j*ell])
        assert np.max(abs(1+np.exp(j*roots))) < 1.e-13
        assert len(roots) > j*ell**2


if __name__ == '__main__':
    shape()
    controls()
    print("outer, slit, signed residues", contour(160))
    print("IN204 finite controls passed")
