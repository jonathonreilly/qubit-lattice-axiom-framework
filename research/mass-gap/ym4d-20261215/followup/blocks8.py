"""Deterministic controls for blocks8.md, NumPy and SciPy."""
from itertools import product
from math import exp, pi, sqrt
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(401)

def unit():
    z = rng.normal(size=4)
    return z/np.linalg.norm(z)

for beta in (0.2, 2., 5.):
    x, u, v = unit(), unit(), unit()
    y = (u+v)/2
    rhs = exp(-beta*np.linalg.norm(u-v)**2/4)*(4*beta/pi)**2
    for a, b in zip(x, y):
        rhs *= quad(lambda t: exp(-2*beta*((a-t)**2+(b-t)**2)),
                    -np.inf, np.inf, epsabs=1.e-15)[0]
    assert abs(rhs/exp(-beta*(2-x@u-x@v))-1) < 1.e-9
    for tree in (False, True):
        w = (x+y)/2+rng.normal(size=4)/sqrt(8*beta)
        if tree:
            w = np.array([np.linalg.norm(w), 0., 0., 0.])
        true = exp(-2*beta*(np.sum((x-w)**2)+np.sum((y-w)**2)))
        mass = oldf = oldd = 0.
        for k in range(26):
            h = 2.**(-k)/sqrt(beta)
            low = np.floor(w/h)*h
            high = low+h
            if tree:
                high[1:] = 0.
            def inf(z):
                return exp(-2*beta*np.sum(np.maximum((z-low)**2, (z-high)**2)))
            f, d = inf(x), inf(y)
            assert f >= oldf-1.e-14 and d >= oldd-1.e-14
            mass += (f-oldf)*d+oldf*(d-oldd)
            assert abs(mass-f*d) < 1.e-14
            oldf, oldd = f, d
        assert 1-mass/true < 1.e-5
print("Gaussian integral and dyadic positive decompositions passed.")

def affinity(p, q):
    return np.sqrt(p*q).sum()

for _ in range(24):
    # Record at each end is a binary triple. Translation rotates the bits.
    p = rng.random((8, 2, 2, 2))**4
    p /= p.sum()
    q = p.transpose(0, 2, 3, 1)
    actual = affinity(p, q)
    cum = 1.
    for k in range(1, 4):
        pp = p.reshape(-1, 2, 2**(3-k)).sum(axis=-1)
        qq = q.reshape(-1, 2, 2**(3-k)).sum(axis=-1)
        u, v = pp.sum(1), qq.sum(1)
        avg = np.sqrt(u*v)
        assert abs(cum-avg.sum()) < 1.e-12
        locals_ = np.sqrt((pp/u[:, None])*(qq/v[:, None])).sum(axis=-1)
        cum *= (avg@locals_)/avg.sum()
    assert abs(cum-actual) < 1.e-12
    states = np.array(list(product((0, 1), repeat=3)))
    k = np.prod(np.where(states[:, None, :] == states[None, :, :], 0.8, 0.2), axis=2)
    p2 = k.T@p.reshape(8, 8)@k
    q2 = k.T@q.reshape(8, 8)@k
    assert np.allclose(q2.reshape(p.shape), p2.reshape(p.shape).transpose(0, 2, 3, 1))
    assert affinity(p2, q2) > actual
print("24 geometric prefix chains and equivariant reconstructions passed.")
