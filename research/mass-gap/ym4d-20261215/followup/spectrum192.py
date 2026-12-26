"""SP192 / LG192 / UT192. Finite analogues and adverse controls only."""
import numpy as np


def eig(a):
    return np.linalg.eigvalsh(a)[::-1]


def op(a):
    return np.linalg.norm(a, ord=2)


def test():
    # Positive compact crossing on a cycle, with a nonconstant spatial half.
    u = np.arange(96)*2*np.pi/96
    i = np.arange(1, 96, 8)
    k = np.exp(1.8*np.cos(u[:, None]-u[None, :])
               +.3*(np.cos(u[:, None])+np.cos(u[None, :])))
    k /= eig(k/len(u))[0]
    t = k/len(u)
    g = k[np.ix_(i, i)]/len(i)
    a = k[:, i]/np.sqrt(len(u)*len(i))
    t2, gram = t@t, a.T@a
    eta = np.max(np.abs((a@a.T-t2)/t2))
    assert 1e-10 < eta < .1
    assert np.max(np.abs((g@g-gram)/gram)) <= eta+1e-13
    assert op(t2-a@a.T) <= eta
    assert op(g@g-gram) <= eta*(1+eta)
    lam = eig(t)
    mu = eig(g)/eig(g)[0]
    assert np.min(mu) >= -1e-13
    mu = np.pad(mu, (0, len(u)-len(i)))
    for l in (2, 9, 53):
        assert max(abs(lam**l-mu**l)) <= l*(2+eta)*eta
    print("grid error", eta, "spectral square error", max(abs(lam**2-mu**2)))

    # A Gaussian latent row on two unit vectors, discretized by Gauss-Hermite.
    z, w = np.polynomial.hermite.hermgauss(32)
    z *= np.sqrt(2)
    w /= np.sqrt(np.pi)
    x, beta = np.array([-1., 1.]), 1.7
    f = np.exp(np.sqrt(beta)*x[:, None]*z[None, :]-beta/2)*np.sqrt(w/2)
    target = np.exp(beta*x[:, None]*x[None, :])/2
    assert op(f@f.T-target) < 1e-13
    keep = abs(z) < 4.
    g = f*keep
    delta = np.max((target-g@g.T)/target)
    assert op(f.T@f-g.T@g) < 2*np.sqrt(delta)*op(target)
    assert op(np.exp(beta)*target-f@f.T) > .1  # dropping the half constants

    # A tiny slow overlap dominates at sufficiently late waits.
    a, b = .4, .999
    def ratio(t):
        x = np.array([a**t, 1e-12*b**t])
        return np.linalg.norm(x*[a,b])/np.linalg.norm(x)
    assert ratio(1) < .401 and ratio(100) > .998
    m = 10000
    a, b = np.exp(-1/m), np.exp(-1/m**2)
    assert b-a < .001 and b**m-a**m > .6

    # Entropy of a rotated circle quadrature, nonlinear mixture.
    def divergence(n, shift):
        u = np.arange(n)*2*np.pi/n+shift
        p = .2*np.exp(8*np.cos(u))+.8*np.exp(8*np.cos(u-.7))
        p /= np.mean(p)
        return np.mean(p*np.log(p))
    d = divergence(2048, 0.)
    assert max(abs(divergence(192,s)-d) for s in [0., .1, .31]) < 1e-12
    assert abs(divergence(5,.1)-d) > .001
    print("Gaussian factor, rotations, tiny overlap and fixed increment passed")


if __name__ == "__main__":
    test()
