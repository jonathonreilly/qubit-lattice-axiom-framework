"""OM42. Finite controls, no Wilson sampling."""
import math
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.hermite_e import hermegauss

def pair(x, h, beta):
    q = np.outer(h, h)*np.exp(-beta*(x[:, None]-x[None, :])**2/2)
    return q/q.sum()

def squared(x, q):
    return np.sum(q*x*x)

def bridge(noise):
    beta = 0.8
    x = np.array([-1.1, -.15, .85, 1.36])
    h = np.array([.7, 1., .35, .6])
    q = pair(x, h, beta)
    pi = q.sum(1)
    P = q/pi[:, None]
    w = (x[:, None]+x[None, :])/2
    y, prob = hermegauss(110)
    prob /= prob.sum()
    s = noise/(2*math.sqrt(beta))
    z = w[..., None]+s*y
    # Direct posterior using the entire pair, without assuming iid factorization.
    den = q*np.exp(-((z[..., None, None]-w)/s)**2/2)
    post = den.sum(-1)
    post /= post.sum(-1, keepdims=True)
    mass = q[..., None]*prob
    V = post.reshape(-1, len(x))
    gram = V.T @ (mass.ravel()[:, None]*V)
    if noise != 1:
        assert np.max(abs(gram-q)) > 0.003
        return
    assert np.max(abs(gram-q)) < 3e-10
    f = Polynomial([.5, -.25, .4, .75, -.5, .2])
    u = sum(p*f(Polynomial([s*g, 1])) for p, g in zip(prob, y))
    var = squared(f(z)-u(w)[..., None], mass)
    costs = [s**(2*d)*squared(u.deriv(d)(w), q)/math.factorial(d)
             for d in range(1, 6)]
    assert abs(var-sum(costs)) < 1e-11 and sum(costs[1:]) > .01
    root = np.sqrt(pi)
    r, e = np.linalg.eigh(q/np.outer(root, root))
    g = np.array([-1., .5, .7, 1.7])
    g -= pi@g
    g /= np.sqrt(squared(g, pi))
    def power(b):
        return (e @ (r**b*(e.T@(root*g))))/root
    F = post @ (power(-.5)+power(.5))
    u0 = F @ prob
    # Least squares projection onto all endpoint averages.
    I = np.eye(len(x))
    A = (I[:, None, :]+I[None, :, :])/2
    W = np.sqrt(q.ravel())
    coef = np.linalg.lstsq(W[:, None]*A.reshape(-1, len(x)),
                           W*u0.ravel(), rcond=None)[0]
    assert np.max(abs(coef-2*power(.5))) < 3e-8
    fit = squared(u0-A@coef, q)
    B = squared(F-u0[..., None], mass)+fit
    assert abs(B-(1-squared(P@g, pi))) < 3e-8 and fit > .001
    print(f"Finite pair. Total cost {B:.6f}, endpoint fit error {fit:.6f}")
    print("Polynomial Hermite costs.", " ".join(f"{v:.6f}" for v in costs))

def failure(R):
    x = np.array([-R, -1., 1., R])
    h = np.exp(np.array([0., -R*R, -R*R, 0.]))
    q = pair(x, h, 1.)
    loss = 2*q[np.outer(x, x)<0].sum()
    risk_floor = q[1].sum()*math.erfc(math.sqrt(2))  # sigma = 1/2
    return risk_floor/loss

def delayed(a, wait, extra):
    E = np.array([1., 2., a])
    c = np.array([1., .25, extra**2])*np.exp(-wait*E)
    return c@(-np.expm1(-E))/c.sum()  # one physical return interval

bridge(1.)
bridge(1.3)
ratios = [failure(i) for i in [3, 5, 8]]
assert ratios[0] > 1 and ratios[2] > 10000
print("Endpoint-noise risk floor / loss.", " ".join(f"{v:.3f}" for v in ratios))
losses = [delayed(.0001, w, d) for w,d in [(0.,1e-8),(100.,0.),(100.,1e-8)]]
assert min(losses[:2]) > .6 and losses[2] < .00011
print("Early, late gapped, late with slow signal.", " ".join(f"{v:.6f}" for v in losses))
