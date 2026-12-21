"""DC129i. Free Ising squares, exact reflection tables and small matrix tests."""

from collections import Counter
from fractions import Fraction
from itertools import product
import os
import resource
import sys


def budget():
    assert __debug__ and sys.platform == "darwin"
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[var] == "1"
    nice = os.getpriority(os.PRIO_PROCESS, 0)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert nice > 0 and 0 < rss < 1_000_000_000
    return nice, rss


def square(n, weight):
    # Free boundary. An equal nearest-neighbor pair gets integer weight w.
    edges = [(i, j) for i in range(n*n) for j in (i+1, i+n)
             if j < n*n and (j != i+1 or j % n)]
    # b is a diagonal spin. Z contains X' and a second arm above the diagonal.
    joint = Counter()
    for bits in product((0, 1), repeat=n*n):
        h = bits[::n+1]
        x, xp = bits[1:n], bits[n::n]
        z = xp + bits[-n+1:-1]
        joint[x, h, z] += weight**sum(bits[i] == bits[j] for i, j in edges)
    # Independent construction from one triangle with fixed diagonal.
    diagonal = [(i, i) for i in range(n)]
    side = [(i, j) for i in range(n) for j in range(i+1, n)]
    pairs = [(a, b) for a in side+diagonal for b in side+diagonal
             if a < b and abs(a[0]-b[0])+abs(a[1]-b[1]) == 1]
    half = Counter()
    for bits in product((0, 1), repeat=len(side)+n):
        values = dict(zip(diagonal+side, bits))
        h = bits[:n]
        arm = tuple(values[0, j] for j in range(1, n))
        z = arm + tuple(values[i, n-1] for i in range(1, n-1))
        half[h, z] += weight**sum(values[a] == values[b] for a, b in pairs)
    arm = Counter()
    for (h, z), count in half.items():
        arm[h, z[:n-1]] += count
    assert sum(joint.values()) == sum(
        sum(v for (hh, _), v in half.items() if hh == h)**2
        for h in product((0, 1), repeat=n))
    assert all(v == arm[h, x]*half[h, z] for (x, h, z), v in joint.items())
    return joint


def compare(n, w):
    import numpy as np
    joint = square(n, w)
    xsize, zsize = 2**(n-1), 2**(2*n-3)
    vals = np.zeros((xsize, 2, zsize))
    raw = Counter()

    def index(bits):
        return sum(b << i for i, b in enumerate(bits))

    for (x, h, z), v in joint.items():
        vals[index(x), h[0], index(z)] += v
        raw[index(x), index(z[:n-1])] += v
    norm = sum(joint.values())
    p = vals/norm
    mu = p.sum(axis=0)
    pi = p.sum(axis=(1, 2))
    pb = p.sum(axis=2)/mu.sum(axis=1)
    pz = p.sum(axis=1)/mu.sum(axis=0)
    nu = np.arange(2, xsize+2, dtype=float)
    nu /= nu.sum()
    c = np.sqrt(pb[:, :, None]*mu)
    d = pz[:, None, :]*np.sqrt(mu/nu[:, None, None])
    c, d = (a.reshape(xsize, -1) for a in (c, d))
    aff = (c*d).sum()
    ib = (p*np.log(pb[:, :, None]/pi[:, None, None])).sum()
    conditional = (p*np.log(p/mu/pz[:, None, :])).sum()
    reference = (pi*np.log(pi/nu)).sum()
    tilted = (c*d).reshape(p.shape)/aff
    kl = (p*np.log(p/tilted)).sum()
    assert abs(np.log(aff)-(kl+(ib+reference)/2-conditional)) < 1e-11
    assert conditional > 1e-7
    assert abs(np.log(aff)-(kl+(ib+reference)/2)) > 1e-7
    # Changing the common source to independent b and Z keeps both Gram
    # matrices but changes the integral in the lower estimate.
    fake = (np.sqrt(pb/nu[:, None])@mu.sum(axis=1))@pi
    assert abs(aff-fake) > 1e-7
    q = np.array([[raw[i, j]/norm for j in range(xsize)] for i in range(xsize)])
    r = q/np.sqrt(nu[:, None]*nu)
    dd = d@d.T
    assert np.linalg.eigvalsh(r-dd).min() > -1e-11
    assert np.linalg.eigvalsh(np.outer(pi, pi)/np.sqrt(nu[:, None]*nu)-dd).min() < -1e-6
    # Evaluate all fourth moments by two routes, one using integer counts.
    scale = sum(range(2, xsize+2))
    exact = sum(Fraction(raw[i, j]**2 * scale**2, norm**2*(i+2)*(j+2))
                for i in range(xsize) for j in range(xsize))
    assert abs(float(exact)-(r*r).sum()) < 1e-10
    fourth = (np.linalg.svd(d, compute_uv=False)**4).sum()
    assert abs(fourth-(dd*dd).sum()) < 1e-10
    trace = np.linalg.svd(c, compute_uv=False).sum()
    price = ((q*q/pi).sum(axis=1)/nu**2).max()
    assert aff**4 <= trace**2*fourth+1e-10
    assert fourth <= float(exact)+1e-10 <= price**1.5+1e-9
    budget()


if __name__ == "__main__":
    budget()
    for size, coupling in product((3, 4), (2, 3, 5)):
        compare(size, coupling)
    print("6 full squares matched independent triangle counts exactly")
    print("6 same-law log identities and Schatten bounds passed")
    print("6 each detected missing conditioning, product source and independent mirror")
    print("nice, peak RSS bytes", budget(), file=sys.stderr)
