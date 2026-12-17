"""Finite counterchecks for PE56. Python 3, NumPy, SciPy, no random inputs."""
from itertools import product
from math import acosh, cosh, exp, log, log1p, tanh, factorial

import numpy as np
from numpy.polynomial import Polynomial as Poly
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.special import ive, roots_jacobi
from scipy.stats import ncx2


def parity_ring(m, x, d):
    # Index the 2m-site Ising ring by even sites and odd sites in cyclic order.
    spins = np.array(list(product([-1., 1.], repeat=m)))
    X, Y = spins[:, 0], spins[:, m//2]
    j = np.arctanh(x)
    w = np.exp(j * (spins + np.roll(spins, -1, axis=1)) @ spins.T + d * X[:, None])
    w /= w.sum()
    e, o = w.sum(axis=1), w.sum(axis=0)
    to_odd, to_even = w/e[:, None], w.T/o[:, None]
    K = to_odd @ to_even
    assert np.allclose(e @ K, e)
    # Opposite-row posterior for either parity of m.
    g = Y if m % 2 == 0 else to_odd @ Y
    return X, g, e, K


def local_powers(m, x, d, b):
    X, g, e, K = parity_ring(m, x, d)
    f = X - e @ X
    q = m//2
    projections = [f]
    for _ in range(2*q):
        projections.append(K @ projections[-1])
    correlations = np.array([e @ (g*z) for z in projections])
    assert np.max(abs(correlations[:q+1]-correlations[0])) < 3e-14
    # One step too many touches Y. Dropping the field also changes the score.
    assert abs(correlations[q+1]-correlations[0]) > 1e-6
    off = parity_ring(m, x, 0.)[3]
    # The uncentered sign alone missed this error by spin symmetry.
    assert abs(e @ (g*(off @ f)) - correlations[0]) < 1e-13
    stale = abs(e @ ((g-e @ g)*(off @ f)) - correlations[0])
    assert stale > 1e-4
    poly = np.polynomial.Chebyshev.basis(q).convert(kind=Poly)
    p = poly(Poly([-1., 2/b])) / poly(2/b-1)
    pf = np.array(p.coef) @ np.stack(projections[:q+1])
    h = acosh(b**(-.5))
    score = e @ (pf**2)
    assert score <= e @ (f*f)/cosh(2*q*h)**2+2e-12
    # Independent posterior baseline of (4), then deliberately copy X instead.
    W = X - .28*d
    powers = [(e*W) @ np.linalg.matrix_power(K, k) @ W for k in range(2*q+1)]
    coeff = (p*p).coef
    good = coeff @ (np.array(powers) - (e @ W)**2)
    wrong = coeff @ (np.array(powers) - powers[0])
    assert abs(good - score) < 1e-11 and wrong < 0
    assert abs(abs(coeff).sum() - p(-1)**2) < 1e-10
    print(f"m={m} fixed={correlations[0]:.8f} one-too-far={correlations[q+1]:.8f} "
          f"stale={stale:.8f} score={good:.8f} copied={wrong:.8f} L1={abs(coeff).sum():.3f}")


def entropy(r):
    return -r*log(r)-(1-r)*log1p(-r)


def integrated_test(x, m):
    # Quadrature of the observation identity at t in [0,36].
    # Ring opposite correlation rho from powers of the raw two-state kernel.
    r = 2*x**m/(1+x**(2*m))
    target = log(2)-entropy((1-r)/2)
    heat = log1p(x**(2*m))
    assert heat <= target
    nodes, weights = leggauss(160)
    z = 10*nodes
    weights *= 10*np.exp(-z*z/2)/np.sqrt(2*np.pi)
    def integrand(s):
        t = np.expm1(s)
        # By sign symmetry use D conditional on X=+1, averaging subsequently.
        mu = np.tanh(t+np.sqrt(t)*z)
        return (1+t)/2 * (weights @ (r*r*(1-mu**2)**2/(1-r*r*mu**2)))
    integral = quad(integrand, 0, log(37), epsabs=2e-12)[0]
    assert abs(integral-target) < 1e-9
    print(f"log heat={heat:.9f} binary I={target:.9f} observed I={integral:.9f}")


def spherical_test():
    # Squared radius of D divided by t has noncentral chi-square(4,t) law.
    # S^3 mean at radius r has length I_2(r)/I_1(r).
    for t in (.5, 4., 128.):
        def density(y):
            r = (t*y)**.5
            return ncx2.pdf(y, 4, t)*(ive(2, r)/ive(1, r))**2
        alpha = quad(density, 0, t+40*t**.5+100, epsabs=1e-11)[0]
        assert 0 <= 1-alpha <= 4/(t+4)
        for k in (1, 4):
            assert 1-alpha**k <= 4*k/(t+4)
        print(f"t={t:g} Haar risk={1-alpha:.7f} affine upper={4/(t+4):.7f}")


def exact_link_rate():
    # Test the weighted-ball identity against a nonlinear spherical covariance.
    s, sw = roots_jacobi(96, .5, .5)
    z, bw = roots_jacobi(96, 1.5, 1.5)
    t, tw = roots_jacobi(96, 1.5, 0.)
    def tilted_nodes(x, weights, r):
        law = weights*np.exp(r*(x-1))
        return law/law.sum()
    for r in (.2, 2., 12., 64.):
        sphere = tilted_nodes(s, sw, r)
        ball = tilted_nodes(z, bw, r)
        c = sphere @ s
        a = ball @ z
        # Use the lower integral below the mean and upper integral above it.
        sign = np.where(z >= a, 1., -1.)
        width = (1-sign*z)/2
        y = z[:, None]+(sign*width)[:, None]*(1+t)
        terms = np.exp(r*(y-z[:, None]))*(y-a)*(1+sign[:, None]*y)**1.5
        tau = sign * width**2.5 * (terms @ tw)/(1-z*z)**1.5
        assert np.min(tau) > 0 and np.max(tau/(1-z*z)) < .4
        assert abs(ball @ tau-ball @ (z-a)**2) < 3e-13
        assert r*r*(ball @ tau) < 2.5 and a+r*(ball @ tau) >= c
        assert abs(c/r - 1/(4+r*a)) < 1e-13
        assert abs(c/r - sphere @ ((1-s*s)/3)) < 1e-13
        axial = 1-c*(z+r*tau)
        transverse = -c*(1-r*tau*z/(1-z*z))
        # Conditional mean squared transverse radius in a uniform three-ball.
        energy = ball @ (axial**2 + .6*(1-z*z)*transverse**2)
        cov = sphere @ ((s-c)*s**3/3)
        assert energy < 1 and abs(cov - c/r*(ball @ (axial*z*z))) < 2e-13
        wrong = c/r*(ball @ ((1-c*z)*z*z))
        assert abs(wrong-cov) > 1e-6
        print(f"r={r:g} chord rate={c/r:.8f} axial energy={energy:.7f} "
              f"omitted flux error={abs(wrong-cov):.7f}")


def controls():
    for size in (8, 16, 32):
        # RC55 minimal-trip lower on the chance of reading the same fair direction.
        v = 2/size
        trip = 2*exp(-4*size-2*v)*v**(2*size)/factorial(2*size)
        chance = 1/(exp(v*v)/(1-v**(4*size))+exp(-size**3)/(4*size)/trip)
        sign_lower = max(0, 2*chance*(1-2*(.75)**(2*size))-1)**2
        p = 2*exp(-size)+8*size*exp(-2*size**2)
        hidden = entropy(p)+p*log(8*size)
        visible = (2/exp(1))**(4*(size//2))*log(2)
        # Collapsing rare bit with energy 1/m^2 and massless mode of frequency 1/m.
        slow = log1p(exp(-2/size))
        soft = -log(tanh(1.))
        print(f"L={size} antipodal c^2>={sign_lower:.6f} fast J<={hidden+visible:.3e} "
              f"slow J>={slow:.6f} massless J>={soft:.6f}")
        assert hidden+visible < soft < slow
    assert sign_lower > .98 and hidden+visible < 1e-8


if __name__ == "__main__":
    for m in (4, 5, 6):
        local_powers(m, .39, .57, (2*.39)**2)
    integrated_test(.73, 5)
    spherical_test()
    exact_link_rate()
    controls()
