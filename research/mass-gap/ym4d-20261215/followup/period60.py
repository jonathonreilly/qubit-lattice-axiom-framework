"""PE60 finite algebra and quadrature self-tests. Run with Python 3 and NumPy."""
from itertools import product
from math import exp, log, pi, sqrt
import numpy as np
from numpy.polynomial.hermite import hermgauss
from numpy.polynomial.legendre import leggauss

# A binary two-cut prior. Q and P have identical separate marginals.
P = np.array([[.53, .07], [.07, .33]])
Q = np.outer(P.sum(axis=1), P.sum(axis=0))
x, y = np.meshgrid([-1., 1.], [-1., 1.], indexing="ij")
x, y = x.ravel(), y.ravel()
assert np.linalg.eigvalsh(np.sqrt(P)).min() > 0


def moments(d, f):
    # |X|=|Y|=1 lets the likelihood's deterministic attenuation cancel.
    likelihood = np.exp(d[..., None] * x + f[..., None] * y)
    wp, wq = likelihood * P.ravel(), likelihood * Q.ravel()
    ratio = wp.sum(-1) / wq.sum(-1)
    wp /= wp.sum(-1, keepdims=True)
    wq /= wq.sum(-1, keepdims=True)
    a, b = (wp - wq) @ x, (wp - wq) @ y
    c = wp @ (x * y) - (wp @ x) * (wp @ y)
    return a, b, c, np.log(ratio), wp


def test_replicas():
    a, b, c, _, weights = moments(np.array(.37), np.array(-.28))
    def pair(i, j):
        return (x[i] - x[j]) * (y[i] - y[j]) / 2
    replica = sum(weights[i]*weights[j]*weights[k]*weights[l] *
                  pair(i, j)*pair(k, l) for i, j, k, l in product(range(4), repeat=4))
    reused = sum(weights[i]*weights[j]*pair(i, j)**2 for i, j in product(range(4), repeat=2))
    assert abs(replica - c*c) < 3e-15 and abs(reused - c*c) > .1
    print(f"four-copy {replica:.10g}  posterior {c*c:.10g}  reused {reused:.10g}")


def test_gaussian():
    # Independent normal quadrature under Q; integrated RHSs use independent
    # Gauss-Legendre quadrature in the two precisions.
    z, weights = hermgauss(48)
    z *= sqrt(2)
    weights /= sqrt(pi)
    outer = Q.ravel()[:, None, None]*weights[None, :, None]*weights[None, None, :]

    def terms(s, t):
        d = s*x[:, None, None] + sqrt(s)*z[None, :, None]
        f = t*y[:, None, None] + sqrt(t)*z[None, None, :]
        a, b, c, l, _ = moments(d, f)
        return np.array([np.sum(outer*v) for v in (
            a*a, c*c, c*c-2*a*c*b, -2*l, 1-np.exp(l/2), a*c*b)])

    S = .32
    g, w = leggauss(12)
    g, w = (g+1)*S/2, w*S/2
    terminal = terms(S, S)
    edge = sum(v*terms(s, S) for s, v in zip(g, w))
    area = sum(v*w1*terms(s, t) for s, v in zip(g, w) for t, w1 in zip(g, w))
    # Itô on a^2 gives c^2 - 2acb. The sign of the mismatch matters.
    errors = abs(edge[0]-terminal[3]), abs(area[2]-edge[0])
    assert max(errors) < 2e-10
    assert abs(area[1]-edge[0]) > 1e-4
    assert S*S < .25  # pointwise |c| <= 1 gives an inactive cap
    assert 0 < terminal[4] < 59*area[1]/4
    print("reverse-KL and mismatch quadrature errors", *(f"{k:.3g}" for k in errors))
    print(f"Q integral {area[1]:.9g}  drift {(-2*area[5]):.9g}  1-affinity {terminal[4]:.9g}")


def test_plaquette():
    # An independent finite moment test. Three Haar links on a tree and
    # the closing link of a fixed central holonomy. Q8 has the required
    # isotropic second moment for the four-distinct-edge coefficient.
    q8 = np.vstack([np.eye(4), -np.eye(4)])
    q = q8[np.array(list(product(range(8), repeat=3)))]
    def mult(a, b):
        scal = a[:, 0]*b[:, 0] - np.sum(a[:, 1:]*b[:, 1:], axis=1)
        vec = (a[:, :1]*b[:, 1:] + b[:, :1]*a[:, 1:] +
               np.cross(a[:, 1:], b[:, 1:]))
        return np.column_stack((scal, vec))
    last = mult(mult(q[:, 0], q[:, 1]), q[:, 2])[:, 0]
    links = np.column_stack((q[:, :, 0], last))
    moment = np.prod(links, axis=1).mean()
    assert moment == 4**-3
    def first(s, sign, length=1):
        a = links * np.array([length, 1, 1, sign])
        weight = np.exp(s*a.sum(axis=1))
        return (weight @ a[:, 0])/weight.sum()
    h = .01
    first_order = first(h, 1, 1.4)/h
    third_order = (first(h, 1)-first(h, -1))/h**3
    assert abs(first_order - 1.4**2/4) < 2e-5
    assert abs(third_order - 2*moment) < 3e-6
    print(f"Q8 linear {first_order:.8g}  cycle-difference cubic {third_order:.8g}")


def test_heat():
    upper = (1 - (1 + 1/sqrt(44))**(-.5))*4/59
    upper_raw = (1 - sqrt(44/45))*4/59
    fail = (1 - 1/sqrt(2))*4/59
    assert 0 < upper_raw < upper < fail < .25
    print(f"seeds 4M {upper:.11g}  2M {upper_raw:.11g}  collapse floor {fail:.11g}")
    # The enormous alphabet is specified by its log. With p=2^-160 and
    # log r >= p^-2, omega <= (r+1)/r^32 <= p, decoding error <= 2p.
    p = 2.**-160
    b = log(1/p)/4
    cap = .25*(4*p+2*exp(-b/4)) + 2048*exp(2*b)*p/(1-p)
    # Here xi <= (r+1)/r^32 + r^-7 <= 2*r^-7, hence xi log r <= 1.
    info = 1/(p*(1+p))-2*(log(2)+1)
    assert cap < upper_raw and info > 1e40
    print(f"gapped-family L upper {cap:.9g}  information lower {info:.6g}")
    for S in [8., 32., 128.]:
        r = exp(-S/4)
        ratio = (1-r)/(1+r)
        x2 = ratio**2
        lower = 4/59*(1-1/sqrt(1+x2))
        assert lower > upper
        print(f"doublet S {S:g}  ratio {ratio:.12g}  L lower {lower:.10g}")


def test_smoothing():
    # A symmetric pair of opposite right rotations on a vMF sphere. Their
    # exact L2 change uses only shifted radial normalizers. The leading term
    # also follows from half the second derivative along a fixed direction.
    angle = np.arange(1, 257)*pi/257
    c, w = np.cos(angle), 2*np.sin(angle)**2/257
    r = 12.
    def integral(param):
        return w @ np.exp(param*c)
    wt = w*np.exp(r*c)/integral(r)
    # Conditional on c, the squared tangent coordinate has mean (1-c²)/3
    # and fourth moment (1-c²)²/5.
    expected = wt @ ((r*c)**2 - 2*r**3*c*(1-c*c)/3 +
                     r**4*(1-c*c)**2/5) / 4
    angle = .01
    a = np.cos(angle)
    centered = ((integral(r*sqrt(5-4*a)) + integral(r*(2*a-1))) /
                (2*integral(r)) - 1)/angle**4
    assert abs(centered/expected-1) < .002
    print(f"rotation chi-square / angle^4 {centered:.8g}  limit {expected:.8g}")

    # Direct product expansion versus the random-subset identity, on an
    # interacting ring. Nonadjacent relative density changes are orthogonal.
    n = 5
    bits = np.array(list(product([-1., 1.], repeat=n)))
    f = np.exp(.7*np.sum(bits*np.roll(bits, 1, axis=1), axis=1))
    f /= f.sum()
    def flip(g, i):
        return g[np.arange(2**n) ^ 2**i]
    h = np.array([flip(f, i)/f-1 for i in range(n)])
    assert abs(f @ (h[0]*h[2])) < 1e-14
    t = .41
    base, derivative, rhs = np.zeros((3, len(f)))
    budget = 0.
    for mask in range(2**n):
        k = bin(mask).count("1")
        p = t**k*(1-t)**(n-k)
        idx = np.arange(2**n) ^ mask
        centered = sum((h[i] for i in range(n) if not mask >> i & 1),
                       np.zeros_like(f))
        base += p*f[idx]
        derivative += p*(k/t - (n-k)/(1-t))*f[idx]
        rhs += p*(f*centered)[idx]
        budget += p*(f @ (centered**2))
    err = np.max(abs(rhs-(1-t)*derivative))
    assert err < 1e-14 and np.sum(rhs**2/base) <= budget
    print(f"subset derivative error {err:.3g}")


if __name__ == "__main__":
    test_replicas()
    test_gaussian()
    test_plaquette()
    test_smoothing()
    test_heat()
