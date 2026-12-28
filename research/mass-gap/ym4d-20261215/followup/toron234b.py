"""Finite checks for TC234b, using Python 3 and NumPy."""
from itertools import product
import numpy as np


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=1e-10, atol=2e-12)


# Translation and residual-circle symmetry make the link diagonal
# constant with equal values on the two charged colors.
theta = np.array([.58, .72, .83, .98])
grad = np.array([1., -.3, .5, .7])
hess = np.array([[2., 1., .1, -.2], [1., -1., .4, .3],
                 [.1, .4, .2, -.1], [-.2, .3, -.1, .8]])
for n in (4, 5):
    k = (2*np.pi/n)*np.array(list(product(range(n), repeat=4)))
    z = grad/n**3
    for sig in (1, -1, 0):
        p = k+2*sig*theta/n
        g = 1-np.exp(1j*p)
        c = -1j*sig*z*(1+np.exp(1j*p))
        d = (np.abs(g)**2).sum(axis=1)
        denom = np.where(d == 0, 1., d)[:, None, None]
        eye = np.eye(4)
        B = d[:, None, None]*eye-g[:, :, None]*g.conj()[:, None, :]
        H = B/denom
        X = c[:, :, None]*g.conj()[:, None, :]
        h = (g.conj()*c).sum(axis=1).real
        K = (X+X.conj().transpose(0, 2, 1)-h[:, None, None]*eye)/denom
        if sig == 0:
            K[0] = hess/n**2
        # Solve only the compressed same-link equation, then test the
        # uncompressed Sylvester equation on all momenta.
        compression = (d[:, None, None]*np.abs(H)**2).mean(axis=0)/12
        close(compression.sum(axis=1), .5)
        assert np.linalg.eigvalsh(compression).min() > -1e-12
        D0 = np.diag(K.mean(axis=0)).real
        Y = np.diag(np.linalg.solve(eye-compression, D0))
        U = d[:, None, None]*(H@Y@H)/12
        close(np.diag((K+U).mean(axis=0)), np.diag(Y))
        close(B@U+U@B, B@Y@B/6)
        close(np.trace(U, axis1=1, axis2=2).sum(),
              np.trace(K, axis1=1, axis2=2).sum())
        close(H@U@H, U)
        no_correction = np.linalg.norm(B@np.diag(D0)@B/6)
        wrong_sign = np.linalg.norm(B@U+U@B+B@np.diag(np.diag((K-U).mean(axis=0)))@B/6)
        assert min(no_correction, wrong_sign) > 1e-6
        print("n, color, omitted and wrong-sign norms", n, sig,
              no_correction, wrong_sign)


# Test (4) on w=x0 on the sphere with optimum at e0.
# Integrate the angular tilt directly in the scaled radius through 16.
nodes, weights = np.polynomial.legendre.leggauss(120)
for beta in (80., 320., 1280.):
    radius = .7/np.sqrt(beta)
    s = 6-1.1/beta
    a = (nodes+1)*8/np.sqrt(beta*s)
    prob = weights*np.exp(-2*beta*s*np.sin(a/2)**2)*np.sin(a)**2
    x0 = np.cos(radius)
    exact = x0-prob@np.cos(a)/prob.sum()
    g2 = s*s*np.sin(radius)**2
    linear = -s*np.sin(radius)**2/6
    curvature = x0*g2/72
    diffusion = 3*x0/(12*beta)
    error = abs(exact-linear-curvature-diffusion)
    assert error < .5/beta**2
    assert abs(exact-linear-diffusion) > .15/beta
    assert abs(exact-linear-curvature-2*diffusion) > .15/beta
    print("beta, scaled angular error", beta, error*beta**2)
print("TC234b finite tests passed")
