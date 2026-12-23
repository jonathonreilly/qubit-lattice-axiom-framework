"""SQ188i. Deterministic checks of the scalar, vector and staple factors."""
import numpy as np
from numpy.polynomial.legendre import leggauss


def test():
    r = np.array([.02, .15, .9, 1.7, 3., 5.])
    # Integrate interior times along a length-two scalar Gaussian arc.
    n = 24
    diag = np.eye(n+1)*2
    diag[0, 0] = diag[-1, -1] = 1
    off = np.eye(n+1, k=-1)+np.eye(n+1, k=1)
    errors = []
    for z in r:
        t = 2*z/n
        a = z*(np.cosh(t)*diag-off)/np.sinh(t)
        # Conditional covariance of the two bare derivatives.
        d = np.linalg.inv(a[1:-1, 1:-1])
        direct = a[0, 1]*a[-1, -2]*d[0, -1]
        # Covariance explained via the midpoint.
        mid = n//2-1
        via = a[0, 1]*a[-1, -2]*d[0, mid]*d[mid, -1]/d[mid, mid]
        exact = z/np.sinh(2*z)
        errors.extend([abs(direct/exact-1), abs(via/exact-1)])
    print("endpoint, midpoint maximum relative error", max(errors))
    assert max(errors) < 2e-12
    # Vary the direction as well as radius. The projector must be applied
    # before taking squares of the off-axis components.
    x, w = leggauss(160)
    r = 15*(1+x)
    b = r/np.sinh(2*r)
    w3 = 15*w*r*r/(2*np.pi**2)
    angle, wa = leggauss(48)
    p = np.array([angle, np.sqrt(1-angle**2), np.zeros_like(angle)])
    e = np.array([1., 0., 0.])
    row = e[:, None]-angle*p
    origin = (w3 @ b)*(wa @ row[0])/2
    total = 3*(w3 @ (b*b))*(wa @ np.sum(row**2, axis=0))/2
    wrong = 3*(w3 @ (b*b))*(wa @ (row[0]**2))/2
    print("origin, integrated square, deleting off-axis", origin, total, wrong)
    assert abs(origin-np.pi**2/384) < 2e-14
    assert abs(total-np.pi**2/960) < 2e-14
    assert abs(wrong/total-.8) < 1e-12
    # Direct integration against round measure. Shift the exponent at the pole.
    theta = (1+x)*np.pi/2
    st = np.sin(theta)**2
    c = np.cos(theta)
    for t in (6., 60., 600.):
        q = w*st*np.exp(t*(c-1))
        q /= q.sum()
        assert abs(t*(q @ st)-3*(q @ c)) < 2e-11
    scaled = (t/6)*(q @ st)*origin**2
    print("finite tilt, infinite tilt", scaled, np.pi**4/(2*384**2))
    assert .99 < scaled/(np.pi**4/(2*384**2)) < 1


if __name__ == "__main__":
    test()
