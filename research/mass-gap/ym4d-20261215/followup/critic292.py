"""CR292 finite diagnostics, no Wilson sampling. Requires NumPy and SciPy."""
from math import exp, pi, sqrt, cosh, log
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_hermitenorm, roots_legendre, roots_laguerre, softmax


# Conditional prior with nonconstant radii. Two inactive coordinates integrate to one.
d = np.array([[.7, -.4], [.2, .8], [-.6, .1], [.1, .1]])
p = np.array([.12, .25, .34, .29])
u = np.array([.9, -.4, .25, .82])
z, wt = roots_hermitenorm(48)
noise = np.stack(np.meshgrid(z, z), axis=-1).reshape(-1, 2)
mass = np.outer(p, np.outer(wt, wt).ravel() / (2*pi)).ravel()


def moments(s):
    # Direct signal plus noise quadrature. Conditional mean, covariance and third moment.
    y = (s*d[:, None, :] + sqrt(s)*noise[None, :, :]).reshape(-1, 2)
    prob = softmax(np.log(p) + y @ d.T - .5*s*(d*d).sum(1), axis=1)
    g = prob @ u
    v = u - g[:, None]
    r = d - (prob @ d)[:, None, :]
    c = ((prob*v)[:, :, None]*r).sum(1)
    hess = np.einsum('nj,nji,njk->nik', prob*v, r, r)
    Cterm = np.sum(prob*((c[:, None, :]*r).sum(2)**2), axis=1)
    return mass @ np.stack([g*g, (c*c).sum(1), (hess*hess).sum((1,2)), Cterm], axis=1)


def scalar_tests():
    for s in (.15, .72, 1.35, 2.24):
        step = 2e-5
        g2, loss, H, C = moments(s)
        u1, u2 = ((moments(s+step)-moments(s-step))/(2*step))[:2]
        assert abs(u1-loss) < 3e-8 and abs(u2-H+2*C) < 3e-8
        assert abs(u2-H) > 1e-4 and abs(u2+2*C) > 1e-4
    # In 4D the radius has density r^3 exp(-r^2/2)/2.
    # The Hardy energy of pi^(1/2) uses E r^2/4, the left uses E r^(-2).
    lhs = quad(lambda r: .5*r*exp(-r*r/2), 0, np.inf)[0]
    rhs = quad(lambda r: .125*r**5*exp(-r*r/2), 0, np.inf)[0]
    assert abs(lhs-.5) < 1e-10 and abs(rhs-1) < 1e-10


def clock_tests():
    # Integrate the clock derivative term for positive test functions L.
    for uniform in (True, False):
        if uniform:
            W, weights = roots_legendre(64)
            W = (1+W)/2
            weights /= 2
        else:
            W, weights = roots_laguerre(64)
        T = 5
        for t in (.2, 2., 4.4):
            a = min(t, 1, T-t) if uniform else min(t, 1)
            slope = 1 if t < 1 else (-1 if uniform and t > T-1 else 0)
            w = 1 + slope*W
            s = t + a*W
            b = a*(1-W) if uniform else a
            coeff = 2 if uniform else 1
            for power in (0, 2, 8, 24):
                L = s**power * np.exp(-.6*s)
                deriv = (power/s-.6)*L
                raw = weights @ (w*b*deriv)
                cap = weights @ (w*L)
                assert raw <= (coeff+1e-9)*cap
                assert weights @ (w*b*(deriv+(2+2/s)*L)) <= (coeff+4+1e-9)*cap
                if uniform and t == 2 and power == 24:
                    # Omitting the vanishing boundary weight gives a false bound.
                    assert weights @ (w*deriv) > coeff*cap


def integral(x, j):
    return 2*quad(lambda z: exp(-z*z/(2*x))/cosh(z)**j, 0., 42., epsabs=1e-12)[0]


def sign_tests():
    for n in (50, 500, 5000):
        ratio = integral(n, 5)/integral(n, 3)
        cost = 2*n*ratio-4*(n-1)*(1-ratio)
        assert .49*n < cost < .56*n
    for r in (20., 80., 200.):
        T = 44*r/(3*pi*pi)
        x = 2*r-log(r)
        assert x < 2*T
        scaled = lambda z: exp(r-z/2)*integral(z, 1)/sqrt(2*pi*z)
        assert abs(scaled(x)-sqrt(pi)/2) < .04
        assert scaled(3*T) < exp(-r)


def synchronous_tests():
    # Independent Gaussian signal coordinates, prior variance one.
    # Read a shrinking Gaussian bump at S. Compute early conditional gradients
    # directly and compare their integrated mass to the drop in squared norms.
    from scipy.special import gammaincc
    S, r, h, p = 2., .5, .3, 4
    outside_fractions = []
    for eps in (.2, .05, .0125):
        def terms(tau):
            s = S-tau
            k = (1+S)/(1+s)
            width = eps**2 + tau*k
            sigma2 = s*(1+s)
            q = k**2/width
            r2 = sigma2/(1+2*q*sigma2)
            norm = (eps**2/width)**p/(1+2*q*sigma2)**(p/2)
            grad = q*q*p*r2*norm
            return norm, grad, grad*gammaincc(1+p/2, h*h/(2*r2))

        diff = terms(0)[0]-terms(S-r)[0]
        def integral_part(index):
            def integrand(x):
                tau = eps**2*(exp(x)-1)
                return terms(tau)[index]*eps**2*exp(x)/diff
            return quad(integrand, 0, log(1+(S-r)/eps**2), epsabs=1e-10)[0]
        assert abs(integral_part(1)-1) < 2e-9
        outside_fractions.append(integral_part(2))
    assert outside_fractions[0] > .4 > outside_fractions[1] > outside_fractions[2]
    assert outside_fractions[2] < .001


def endpoint_tests():
    D = np.array([[1., 0., 0., 0.], [-.6, .8, 0., 0.], [0., -.6, .8, 0.], [0., 0., 0., -1.]])
    def evaluate(y):
        mass = p * np.exp(.5*D @ y)
        F = mass.sum()
        mean = mass @ D / F
        w = .5*(mass*u) @ (D-mean)
        C = (D-mean).T @ (mass[:, None]*(D-mean))/F
        return w, C
    for y in (np.zeros(4), np.array([.6, .9, -1., .3])):
        w, C = evaluate(y)
        step = .002
        lap = sum(evaluate(y+dy)[0]+evaluate(y-dy)[0]-2*w for dy in step*np.eye(4))/step**2
        assert np.linalg.norm(lap - .25*w + .5*C@w) < 1e-7
        assert np.linalg.norm(lap - .25*w - .5*C@w) > .001
    assert (15/8)*exp(1/sqrt(2)+.5) < 7


if __name__ == '__main__':
    scalar_tests()
    clock_tests()
    sign_tests()
    synchronous_tests()
    endpoint_tests()
    print("CR292 conditional derivatives, Hardy normalization, both clocks, common sign, synchronous concentration, terminal PDE and controls OK")

