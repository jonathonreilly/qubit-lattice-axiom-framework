"""PE61 finite algebra and quadrature controls. Python 3 + NumPy."""
from math import comb, log
import numpy as np
from numpy.polynomial.hermite import hermgauss
from numpy.polynomial.legendre import leggauss


def F(x):
    return np.where(x < .5, 2 * np.log(2) - 2 * x,
                    np.where(x > 2, x - 2 * np.log(2), 2 * (x-1-np.log(x))))


def H(q):
    ans = np.empty_like(q)
    lo, hi = q <= 1/3, q >= 2/3
    mid = ~(lo | hi)
    ans[lo] = 4*np.log(2)*(1-q[lo])-4*q[lo]
    ans[hi] = 2*q[hi]-4*np.log(2)*(1-q[hi])
    ans[mid] = 2*(1-q[mid])*F(q[mid]/(1-q[mid]))
    return ans


def binary_thermal(lam):
    # Symmetric positive kernel with rare Perron probability and second
    # half-period eigenvalue lam. Normalize by the Hilbert-Schmidt norm.
    v = np.sqrt([1-1e-6, 1e-6])
    kernel = lam*np.eye(2) + (1-lam)*np.outer(v, v)
    p = kernel**2/np.sum(kernel**2)
    q = np.outer(p.sum(1), p.sum(0))
    r = p/q
    A = np.sqrt(p*q).sum()
    top = 1 / np.sqrt(1+lam**2)
    J = np.sum(q*F(r))
    assert top**3-1e-12 <= A <= top+1e-12
    assert J/(8*np.sqrt(2))-1e-12 <= 1-A <= J/2+1e-12
    u, theta = (p+q)/2, p/(p+q)
    assert abs(np.sum(u*H(theta))-J) < 1e-12
    y = (2*theta-1)**2
    v1, v2 = np.sum(u*y), np.sum(u*y*y)
    assert .5*v1+.125*v2-1e-12 <= 1-A <= .5*(v1+v2)+1e-12
    m = 48
    exact = sum(comb(m,k)*theta**k*(1-theta)**(m-k)*H(np.array([k/m]))[0]
                for k in range(m+1))
    estimate = np.sum(u*exact)
    assert J-1e-12 <= estimate <= J+27/(4*m)+1e-12
    return 1-A, J, estimate, .5*(v1+v2)


def channels(n):
    # Interior endpoints under independent product Gaussian observations.
    p, S = .31, 1.4
    x, w = hermgauss(n)
    w = np.concatenate(((1-p)*w, p*w))/np.sqrt(np.pi)
    def LR(t):
        u = np.sqrt(2*t)*x
        return np.exp(np.concatenate((u-t/2, u+t/2)))
    weights = np.outer(w,w)
    d = LR(S)[:,None]
    def response(t):
        e = LR(t)[None,:]
        a = 1-p+p*d*e
        r = a/((1-p+p*d)*(1-p+p*e))
        b = p*d*e/a - p*e/(1-p+p*e)
        return r,b

    r, _ = response(S)
    G = 1-np.sum(weights*np.sqrt(r))
    h, a = leggauss(24)
    drift = 0.
    for t, wt in zip((h+1)*S/2, a*S/2):
        ratio, b = response(t)
        drift += wt*np.sum(weights*np.sqrt(ratio)*b**2)/8
    prior = np.sin(np.pi*(np.arange(256)+.5)/512)**2
    sign, skew = 0., 0.
    for z in prior:
        mix = 1+z*(r-1)
        sign += np.sum(weights*(r-1)*z*r/mix)/len(prior)
        skew -= np.sum(weights*np.log1p(z*(r-1)))/(2*z*len(prior))
    assert max(abs(val-G) for val in (drift,sign,skew)) < 2e-9
    return G, drift, sign, skew


def signed_line():
    # Explicit prior over the four hidden signal pairs, including radial score.
    x = np.array([-1.,-1.,2.,2.])
    y = np.array([0.,1.,0.,1.])
    P = np.array([.22,.18,.03,.57])
    Q = np.outer([.4,.6],[.25,.75]).ravel()
    z = .73
    pi = z*P+(1-z)*Q
    u, S, t, d0, d1, e = .08, 2.5, .73, .05, 2.2, .9
    W = (d1-d0)*x-(S-u)*x*x/2
    def calc(v):
        law = pi*np.exp(d0*x-u*x*x/2+v*W+e*y-t*y*y/2)
        law /= law.sum()
        return law@y, (law*y)@W-(law@y)*(law@W)
    h, w = leggauss(48)
    integ = sum(wt*calc((r+1)/2)[1]/2 for r,wt in zip(h,w))
    diff = calc(1)[0]-calc(0)[0]
    assert abs(integ-diff) < 1e-12
    return integ


if __name__ == "__main__":
    for lam in (.01, 1-1e-8):
        print("thermal %.8f   G J Jupper48 Gupper4" % lam,
              ' '.join("%.8f" % x for x in binary_thermal(lam)))
    for n in (32,48):
        print("Gaussian %d   G drift sign skew" % n,
              ' '.join("%.9f" % x for x in channels(n)))
    print("signed covariance %.9f" % signed_line())
    x = np.geomspace(1e-9,1e9,1200)
    f = .5*(np.sqrt(x)-1)**2
    assert np.all((F(x) >= 2*f) & (F(x) <= 8*np.sqrt(2)*f))
    for p in (.1,.01,.001):
        b = p**(-2)+log((1-p)/p)
        print("no marker p=%.3f   p b/(1-p)=%.3f" % (p,p*b/(1-p)))
