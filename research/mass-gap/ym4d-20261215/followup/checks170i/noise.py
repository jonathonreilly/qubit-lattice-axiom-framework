"""Noncommuting path and geometric-law diagnostics for IF170i."""
from resource import RUSAGE_SELF, getrusage
import numpy as np


def mul(a, b):
    av, bv = a[:, 1:], b[:, 1:]
    return np.column_stack((a[:, 0]*b[:, 0]-(av*bv).sum(axis=1),
                            a[:, :1]*bv+b[:, :1]*av+np.cross(av, bv)))


def exp(v, u):
    theta = np.linalg.norm(v)*u
    return np.column_stack((np.cos(theta), (np.sin(theta)[:, None]*v)/np.linalg.norm(v)))


def observables(g, lam):
    r = mul(g[1:], g[:-1]*np.array([1., -1., -1., -1.]))
    k = len(r)
    return (lam*r[:, 0].sum(), -lam/k*r[:, 1:].sum(axis=0),
            -3*lam/k**2*r[:, 0].sum())


def path():
    rng = np.random.default_rng(1704)
    largest = wrong = 0.
    for k in (2, 5, 23, 99):
        g = rng.normal(size=(k+1, 4))
        g /= np.linalg.norm(g, axis=1)[:, None]
        lam = k/.76
        _, s, h = observables(g, lam)
        eps = 1.e-4

        def diff(v, side=False):
            def data(t):
                u = exp(v, t*np.arange(k+1)/k)
                l, z, w = observables(mul(g, u) if side else mul(u, g), lam)
                return np.r_[l, z, z @ z, w]
            return (8*(data(eps)-data(-eps))-(data(2*eps)-data(-2*eps)))/(12*eps)

        jac = np.array([diff(e) for e in np.eye(3)])
        err = max(np.max(abs(jac[:, 0]-s)), abs(np.trace(jac[:, 1:4])-h),
                  abs(diff(s)[4]-2*h*(s @ s)/3),
                  abs(diff(s)[5]+3*(s @ s)/k**2))
        largest = max(largest, err)
        wrong = max(wrong, abs(diff(s, True)[0]-s @ s))
    print("Quaternion path absolute errors, intended and wrong side", largest, wrong)
    assert largest < 1.e-7 and wrong > .1


def tilted():
    # On a circle with two hidden starting labels the projected field is
    # ordinary angular differentiation. Check both lifts of the geometric law.
    x = np.arange(512)*2*np.pi/512
    y = np.array([-.3, .7, 1.4, 2.8])[:, None]
    mass = np.array([[1., 2., 3., 4.], [3., 4., 2., 1.]])
    g = np.exp(1.83*np.cos(x-y))
    s = -1.83*np.sin(x-y)
    h = -1.83*np.cos(x-y)
    p = mass @ g
    p /= p.mean(axis=1)[:, None]
    w = np.sqrt(p.prod(axis=0))
    w /= w.mean()
    m = (mass @ (s*g))/(mass @ g)
    div = (mass @ ((s*s+h)*g))/(mass @ g)
    lhs = (w*div).mean(axis=1)
    rhs = (.5*w*m*(m-m[::-1])).mean(axis=1)
    print("Lift residual", np.max(abs(lhs-rhs)),
          "error on unweighted law", np.max(abs(lhs-(p*div).mean(axis=1))))
    assert np.max(abs(lhs-rhs)) < 1.e-12
    assert np.max(abs(lhs-(p*div).mean(axis=1))) > .01


if __name__ == "__main__":
    path()
    tilted()
    print("maxrss (platform units)", getrusage(RUSAGE_SELF).ru_maxrss)
