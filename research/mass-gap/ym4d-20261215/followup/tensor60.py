"""Finite self-tests for TT60. No physical-scale Wilson heat is evaluated."""
from fractions import Fraction as F
from math import ceil, exp, log, sqrt, pi
import numpy as np
from scipy.special import i1e, iv


def tri(p, q):
    return ((p - q) ** 2 / (p + q)).sum() / 2


def bit(p, t, thermal=True):
    u = np.array([1 - p, p], dtype=object)
    k = t * np.eye(2, dtype=int) + (1 - t) * np.tile(u, (2, 1))
    z = k * k.T / (1 + t*t) if thermal else u[:, None] * k
    assert z.sum() == 1
    return tri(z, np.outer(z.sum(1), z.sum(0)))


def binary_controls():
    eta = F(1, 10000)
    upper = 1 / (1 - 4*eta) / (1-F(1, 100))**2 - 1
    assert upper < F(1, 44)  # exp(u) <= 1/(1-u)
    g = bit(F(1, 2), F(1, 16))
    p, t = F(1, 10**12), 1-F(1, 10**6)
    rare = bit(p, t)
    stat = bit(p, t, False)
    assert g < F(1, 100) and abs(rare-F(1, 3)) < F(1, 10**6)
    assert stat < F(1, 10**10)
    # posterior signs are independent only conditional on the same display
    print("seed<%.8f fair=%.8f rare=%.8f stationary<1e-10" %
          tuple(map(float, (upper, g, rare))))
    # Reset chain, exact endpoint masses and two-bin coarse graining.
    n = 10**80
    t = F(1, 16*10**40)
    q = (1+(n-1)*t)**2/(n*(1+(n-1)*t*t))
    p = F(1, n)
    v = (q-p)**2/((q+p)*(2-q-p))
    info = float(q)*log(float(q/p)) + float(1-q)*log(float((1-q)/(1-p)))
    assert v < F(1, 100) and info > 0.5
    print("reset log10(N)=80 binary=%.8f information=%.8f" % (float(v), info))


def sign_chain():
    # Full 2d-ring enumeration on a strictly positive reversible bit.
    d = 5
    p, t = F(1, 5), F(1, 2)
    u = np.array([1-p, p], dtype=object)
    k = t*np.eye(2, dtype=int) + (1-t)*np.tile(u, (2, 1))
    a = np.indices((2,)*(2*d)).reshape(2*d, -1)
    rows = a[0]
    weights = k[a, np.roll(a, -1, axis=0)].prod(0)
    assert weights.sum() == 1+t**(2*d)
    weights /= weights.sum()
    # Joint (label, hidden first circle, sign), summing the second circle exactly.
    first = np.where(rows == np.arange(2)[:, None], weights[None, :], F(0))
    second = np.outer(first.sum(1), weights)
    mix = (first+second)/2
    f0, v0 = None, None
    vals = []
    for i in range(1, d+1):
        group = 2*a[i]+a[-i]
        f = np.empty_like(mix)
        for j in np.unique(group):
            mask = group == j
            P, Q = first[:, mask].sum(1), second[:, mask].sum(1)
            f[:, mask] = ((P-Q)/(P+Q))[:, None]
        v = (mix*f*f).sum()
        assert (mix*f).sum() == 0
        if i > 1:
            assert v0-v == (mix*(f0-f)**2).sum()
            # A scalar projection on an inner row spin.
            mark = (2*np.arange(2)[:, None]-1)*(2*a[i-1]-1)
            centered = np.empty_like(mix)
            for j in np.unique(group):
                mask = group == j
                mu = (mix[:, mask]*mark[:, mask]).sum(1)/mix[:, mask].sum(1)
                centered[:, mask] = mark[:, mask]-mu[:, None]
            cov = ((first-second)*centered).sum()/2
            assert cov == (mix*(f0-f)*centered).sum()
            assert 0 < cov*cov <= (v0-v)*(mix*centered**2).sum()
        vals.append(float(v))
        f0, v0 = f, v
    assert v == bit(p, t**d)
    print("bit ring v_1,...,v_5", " ".join("%.7f" % x for x in vals))


def local_wilson():
    # Exact one-link conditional with all six incident staples at identity.
    j = np.arange(1, 257)
    z = np.cos(pi*j/257)
    w = np.sin(pi*j/257)**2
    b = 12
    w *= np.exp(b*(z-1))
    w /= w.sum()
    force = 3*z-b*(1-z*z)
    cost = 3*z*z+(2+b*z)*(1-z*z)
    assert abs(w@force)<1e-11 and abs(w@(force*force-cost))<1e-10
    print("Wilson one-link raw divergence second moment %.6f" % (w@(force*force)))


def rotor():
    # Haar on S^3, Hopf quadrature. Angular factors are summed separately.
    n, beta, eta = 4, 80, .0001
    m = 2*n**3+1
    L = log(8*m*12*exp(3)*beta**1.5/eta)
    d = ceil(max(sqrt(24*beta*L), 2*L))
    nodes, w = np.polynomial.legendre.leggauss(d//4+1)
    u = np.sqrt((nodes+1)/2)[:, None]
    v = np.sqrt((1-nodes)/2)[:, None]
    angles = 2*pi*np.arange(d+1)/(d+1)
    # Joined exponential weights with pinned noncentral directions.
    for r in (1, 3*beta, 6*beta):
        exact = 2*i1e(r)/r
        for alpha in (0., .6, 1.3):
            p, q = np.cos(alpha), np.sin(alpha)
            a = np.exp((r*p)*(u*np.cos(angles-.1)-p)).mean(1)
            b = np.exp((r*q)*(v*np.cos(angles-.2)-q)).mean(1)
            calc = w@(a*b)/2
            assert abs(calc/exact-1)<eta/(2*m)
    # Full degree-D rules also reproduce joint moments at lower degrees.
    for i, k in [(0, 0), (1, 0), (3, 2)]:
        x = (u*np.cos(angles))**(2*i)
        y = (v*np.cos(angles))**(2*k)
        exact = F(1)
        for j in range(i):
            exact *= F(1+2*j, 4+2*j)
        for j in range(k):
            exact *= F(1+2*j, 4+2*i+2*j)
        assert abs(w@(x.mean(1)*y.mean(1))/2-float(exact))<1e-12
    print("S^3 joined local weight D=%d nodes=%d" % (d, (d+1)**2*(d//4+1)))



def class_rotor():
    # Convolution over the intermediate link, then Haar conjugacy average.
    beta = 6.4
    def grid(r):
        t = pi*np.arange(1, r+1)/(r+1)
        return t, np.sqrt(2/(r+1))*np.sin(t)
    a, wa = grid(24)
    b, wb = grid(36)
    z, w = np.polynomial.legendre.leggauss(48)
    c = np.outer(np.cos(a), np.cos(b))
    s = np.outer(np.sin(a), np.sin(b))
    r = beta*np.sqrt(2+2*(c[:, :, None]+s[:, :, None]*z))
    k = ((2*iv(1, r)/r)@(w/2))/(2*iv(1, beta)/beta)**2
    mat = k*np.outer(wa, wb)
    eig = iv(np.arange(1, 100), beta)/iv(1, beta)
    singular = np.linalg.svd(mat, compute_uv=False)
    assert np.max(np.abs(singular-eig[:len(a)]**2)) < 1e-11
    heat = np.sum(mat**2)/singular[0]**2
    assert abs(heat-np.sum(eig**4)) < 1e-11 and eig[-1] < 1e-25
    p = mat**2/np.sum(mat**2)
    v = tri(p, np.outer(p.sum(1), p.sum(0)))
    assert 1-1/sqrt(heat) <= v <= 1-1/heat**3
    print("class rotor 24x36 heat=%.7f binary=%.7f" % (heat, v))


if __name__ == "__main__":
    binary_controls()
    sign_chain()
    local_wilson()
    rotor()
    class_rotor()
