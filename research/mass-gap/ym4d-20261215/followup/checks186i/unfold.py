"""Check UL186i using Markov precision and direct half-ball quadrature."""
from math import pi
import numpy as np
from scipy.integrate import quad_vec
from scipy.special import roots_legendre


def covariance(period):
    # Unit stationary variance Ornstein-Uhlenbeck transitions, pin both ends.
    # Differentiate via one extra knot, using exact sinh interpolation to it.
    t = np.array([0., .25, 1., 1.5, 2., 3., period])

    def at(r):
        alpha = np.exp(-r*np.diff(t))
        f = np.eye(len(t),k=1)[:-1] - alpha[:,None]*np.eye(len(t))[:-1]
        f = f[:,1:-1]/np.sqrt(-np.expm1(-2*r*np.diff(t)))[:,None]
        matrix = np.linalg.inv(f.T @ f)/(2*r)
        # Conditional slope against each observed knot separately.
        slope = matrix[0,1:]/np.diag(matrix)[1:]*r/np.sinh(.25*r)
        return r*r/(3*pi*pi)*matrix[1:,1:]*np.outer(slope,slope)

    result, err = quad_vec(at,0.,30.,epsabs=1.e-12,epsrel=1.e-11)
    u = t[2:-1]**(-4) - period**(-4)
    exact = pi*pi/360*np.minimum.outer(u,u)
    assert err < 1.e-10
    return np.max(np.abs(result-exact)), result[0,0]-result[2,2]


def small_ball(u):
    # Spatial radial and temporal frequencies integrated in Cartesian order.
    z, dw = roots_legendre(96)
    r = np.sqrt(u)*.5*(z[:,None]+1)
    dr = np.sqrt(u)*.5*dw[:,None]
    wmax = np.sqrt(u-r**2)
    w = wmax*.5*(z+1)
    weight = dr*r**2*wmax*.5*dw*2/(3*pi**3)/(r*r+w*w)
    first = r*np.sin(w)/np.sinh(r)
    second = r*np.sin(2*w)/np.sinh(2*r)
    signed = np.sum(weight*w*(first-second))
    positive = np.sum(weight*(first-second)**2)
    missing = np.sum(weight*w*first)
    return (signed*288*pi*pi/u**3, positive*768*pi*pi/u**4, missing/signed)


if __name__ == "__main__":
    for period in (4., 7., 19., 100.):
        error, delta = covariance(period)
        assert error < 1.e-11 and abs(delta-pi*pi/384) < 1.e-11
        print("Period, covariance error, difference variance", period, error, delta)
    for u in (.1,.01,.001,.0001):
        signed, positive, factor = small_ball(u)
        assert abs(signed-1) < u and abs(positive-1) < u and factor > 2/u
        print("u, mixed and positive ratios, missing term factor", u, signed, positive, factor)
