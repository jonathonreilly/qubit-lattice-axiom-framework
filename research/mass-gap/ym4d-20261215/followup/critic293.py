"""CR293 finite controls. NumPy and SciPy. No Wilson sampling."""
from math import exp, log, pi, sqrt
import numpy as np
from scipy.integrate import quad_vec
from scipy.special import roots_hermitenorm, softmax


def current_pair(order):
    row = np.array([[.78, .21], [-.23, .63], [-.51, -.32]])
    f = np.array([1.6, -1., .2])
    h = np.array([.34, .28, .38])
    i, j = np.indices((3, 3)).reshape(2, -1)
    X, Y = row[i], row[j]
    D = (X+Y)/2
    u = np.clip((f[i]+f[j])/2, -.4, .4)
    T, s = 4., np.array([2.2, 2.7])
    r = T-s
    loglaw = (np.log(h[i]*h[j]) + T/4*(X*Y).sum(1)
              + D@np.array([.32, -.27]) - .5*(D**2)@s)
    law = softmax(loglaw)
    mean = law@D
    def cov(a, b):
        return (a-mean).T@(law[:, None]*(b-mean))
    U, C = cov(D, D), cov(X, Y)
    z = (D-mean).T@(law*u)
    V = law@((u-law@u)**2)
    grid, weights = roots_hermitenorm(order)
    N = np.stack(np.meshgrid(grid, grid), axis=-1).reshape(-1, 2)
    mass = np.outer(law, np.outer(weights, weights).ravel()/(2*pi)).ravel()
    H = (r*D[:, None, :]+np.sqrt(r)*N).reshape(-1, 2)
    posterior = softmax(loglaw+H@D.T-.5*(D**2)@r, axis=1)
    assert np.max(np.abs(posterior@(X-Y))) < 2e-14
    m = posterior@D-mean
    future = m.T@(mass[:, None]*m)
    d = mass@(posterior@(u*u)-(posterior@u)**2)
    assert np.max(np.abs(future-C)) < 2e-10
    assert np.max(np.abs(future-U)) > .01
    assert np.linalg.eigvalsh(C-U@np.linalg.solve(U+np.diag(1/r), U))[0] >= -1e-12
    assert 0 < d < V
    ev, O = np.linalg.eigh(C)
    P = .5*(ev[0]+ev[1])
    M = O@np.diag(np.minimum(1, P/ev))@O.T
    ell = z@M@z
    v = M@z/sqrt(ell)
    K, B = v@C@v, np.sum(v**2/r)
    residual = v@(U-C)@v
    assert 0 < K <= P+1e-14
    assert residual <= (sqrt(K*K+4*K*B)-K)/2+1e-14
    assert sqrt(ell) <= sqrt((V-d)*K)+sqrt(d*residual)+1e-13
    assert z@z > ell > 0
    return np.array([d, ell, K, residual])


def sign_integrals(s, a, T):
    left = np.array([1., 1., -1., -1.])
    right = np.array([1., -1., 1., -1.])
    u = .5*(left+right)
    D = sqrt(a)*u
    l0 = (T/4)*a*left*right
    law = softmax(l0)
    def integrand(N):
        y = s*D+sqrt(s)*N
        prob = softmax(l0+y[:, None]*D-.5*s*D**2, axis=1)
        g, mu = prob@u, prob@D
        d = D-mu[:, None]
        signal = u-g[:, None]
        c = (prob*signal*d).sum(1)
        U = (prob*d**2).sum(1)
        H = (prob*signal*d**2).sum(1)
        L = H+(mu-y/s)*c
        var = (prob*signal**2).sum(1)
        vals = np.stack([g*g, c*c, c*c*U, L*L, L*g, var])
        return vals@law*exp(-.5*N*N)/sqrt(2*pi)
    vals, err = quad_vec(integrand, -16., 16., epsabs=2e-13, epsrel=2e-13)
    assert err < 1e-10
    A, I, cubic, square, product, delta = vals
    assert abs(product+I) < 5e-12
    lam = cubic/I
    R = (square+2*I/A*product+(I/A)**2*A)/I
    return log(s*I/A), R, lam, I/delta, delta


def controls():
    np.testing.assert_allclose(current_pair(40), current_pair(54), atol=1e-10, rtol=0)
    a, T = 1.35, 8.
    h = .0001
    failures = []
    for s in (.28, 1.6, 4.3, 7.4):
        slope = (sign_integrals(s+h, a, T)[0]-sign_integrals(s-h, a, T)[0])/(2*h)
        _, R, lam, harmonic, _ = sign_integrals(s, a, T)
        assert abs(slope-R+lam) < 2e-8
        assert R >= -1e-12 and lam >= harmonic-1e-12
        failures.append(abs(slope+lam))  # deliberately omit the square
    assert max(failures) > .01
    _, _, lam, harmonic, delta = sign_integrals(T, a, T)
    assert abs(delta*(1+exp(a*T/2))-1) < 2e-11
    assert lam > harmonic
    for S in (.2, a*T/2, a*T):
        for y in (-2., 0., .43, 3.):
            weights = softmax([y+a*T/4-S/2, -y+a*T/4-S/2, -a*T/4, -a*T/4])
            mu = weights[0]-weights[1]
            var = weights[0]+weights[1]-mu**2
            cross = weights@np.array([1., 1., -1., -1.])-mu**2
            r = exp((S-a*T)/2)
            d = np.cosh(y)+r
            np.testing.assert_allclose([cross, var, var-cross],
                [(1-r*r)/d**2, (1+r*np.cosh(y))/d**2, r/d], atol=2e-14, rtol=0)
    print("Clipped conditional regression, four signs and synchronous quotient agree.")
    print("Omitting the square gives maximum derivative discrepancy", max(failures))


if __name__ == "__main__":
    controls()
