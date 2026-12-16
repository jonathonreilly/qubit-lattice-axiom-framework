"""AR28 same-lineage finite diagnostics. No independent or continuum verification."""
from fractions import Fraction as F
from itertools import product, combinations
from math import factorial, lcm, comb, exp
import numpy as np


def vp(z, p):
    assert z
    x, y = F(z).as_integer_ratio()
    a = 0
    while x % p == 0:
        x //= p
        a += 1
    while y % p == 0:
        y //= p
        a -= 1
    return a


def quat(a, b):
    return np.r_[a[0]*b[0] - a[1:] @ b[1:],
                 a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])]


def trace(word):
    z = np.array([1., 0., 0., 0.])
    for q in word:
        z = quat(z, q)
    return z[0]


def orientation(q):
    w = [0.]*4
    for r in range(1, 4):
        for inds in combinations(range(3), r):
            for signs in product([1, -1], repeat=r):
                word = [q[i]*[1, s, s, s] for i, s in zip(inds, signs)]
                w[r] += trace(word)**2/2**r
    return w


def frame_and_kernel():
    rng = np.random.default_rng(2828)
    cloud = rng.normal(size=(18, 3, 4))
    cloud /= np.linalg.norm(cloud, axis=2, keepdims=True)
    coplanar = np.array([[0., np.cos(t), np.sin(t), 0.]
                         for t in np.arange(3)*2*np.pi/3])
    for q in [*cloud, coplanar, np.eye(4)[1:]]:
        _, a, b, c = orientation(q)
        assert a+4*b/3+c >= 1-1e-12
    _, a, b, c = orientation(coplanar)
    assert abs(a+4*b/3+c-1) < 1e-12 and a+b+c < 0.76  # omit 4/3
    # Compute each mixed derivative by evaluation in the ambient coordinate basis.
    deriv = []
    for r in (1, 2, 3):
        mat = []
        for inds in combinations(range(3), r):
            for axes in product(range(4), repeat=r):
                copies = cloud.copy()
                copies[:, list(inds), :] = np.eye(4)[list(axes)]
                mat.append([trace(w) for w in copies])
        mat = np.array(mat)
        assert np.allclose((mat**2).sum(axis=0), comb(3, r)*4**(r-1))
        deriv.append(mat.T @ mat)
    vals = np.array([trace(w) for w in cloud])
    sqdiff = (vals[:, None] - vals[None, :])**2
    flat = cloud.reshape(len(cloud), -1)
    for beta in (0.7, 2., 7.):
        kernel = np.exp(beta*(flat @ flat.T-3))
        gram = kernel*(sum(g/beta**r for r, g in enumerate(deriv, 1))-sqdiff)
        assert np.linalg.eigvalsh(gram).min() > -1e-10
        v = np.arange(1, 1+len(cloud))
        assert (v @ (kernel*sqdiff) @ v)/(v @ kernel @ v) <= ((1+4/beta)**3-1)/4
    # One linear observable, two opposite points. Dropping half of the bound fails.
    beta = 0.7
    assert 0.5 < 4*beta/(1+exp(2*beta)) < 1
    print('AR28.1-3 winding, derivative Gram, equilateral and factor controls passed')


def haar_and_cycles():
    for h in range(65):
        den = [F(factorial(a)*factorial(h-a), factorial(h+1)).denominator
               for a in range(h+1)]
        assert lcm(*den) == lcm(*range(1, h+2))
    # Enumerate simple length-four cycles rooted at the origin. Each global cycle
    # is then counted four times at its roots and twice by orientation.
    for n in (4, 5, 6):
        steps = [tuple(s*int(j == i) for j in range(3))
                 for i in range(3) for s in (1, -1)]
        num = 0
        for word in product(steps, repeat=4):
            origin = (0, 0, 0)
            path = [origin]
            for t in word:
                path.append(tuple((a+b) % n for a, b in zip(path[-1], t)))
            if len(set(path[:-1])) == 4 and path[-1] == origin:
                num += 1
        assert (num == 24) == (n >= 5)
        assert num*n**3//8 == 3*n**3 + (3*n**2 if n == 4 else 0)
    print('AR28.4-5 exact Haar denominators through h=64, n=4 extra-cycle control passed')


def square_g(beta, s):
    # Separate one-square graph control, k=1, ordinary sector. In basis 1,χ,
    # ∫χ^j for j=0..4 equals 1,0,1,0,2. Kinetic factors multiply on four edges.
    c0, c1 = 1+beta/2, beta/4
    k0, k1 = (1+beta)**4, (beta/4)**4
    aa, ab, bb = c0*c0+c1*c1, 2*c0*c1, c0*c0+2*c1*c1
    tr = k0*aa+k1*bb
    det = k0*k1*(aa*bb-ab*ab)
    q0, q1 = F(2), tr
    for _ in range(2, 2*s+1):
        q0, q1 = q1, tr*q1-det*q0
    e = det**(2*s)
    h = q1*q1-e
    return e, h, e/h


def arithmetic():
    # This graph has J=1 and spatial weight mixing, not the n³ torus.
    s, t, digits = 2, 95, 25
    d = 8*s
    primes = (2, 3, 5, 7)
    u = (2*3*5*7)**t
    low = F(u, u*u-1)
    high = low+u*u
    assert low.denominator == high.denominator and low < 1 < high
    vals = [square_g(beta, s) for beta in (low, high)]
    for p in primes:
        for e, h, g in vals:
            assert vp(h, p) == 0 and vp(g, p) == d*(t-vp(4, p))
            assert vp(e, p) == vp(g, p)
        for a, b in zip(*vals):
            assert a == b or vp(a-b, p) >= digits
        assert vp(vals[0][-1]/vals[1][-1]-1, p) >= digits
    assert vp(vals[0][-1], 2) != d*t  # omitted fundamental dimension and half trace
    assert vals[1][-1] > vals[0][-1] > 0
    for g in (F(1, 3), F(17, 25)):
        a, b = g.as_integer_ratio()
        for r in range(1, 12):
            assert sum(comb(r, j)*a**(2*j)*b**(2*r-2*j)
                       for j in range(r+1)) == (a*a+b*b)**r
    print('AR28.6-8 exact one-square local valuations, paired precision, replication passed')


if __name__ == '__main__':
    frame_and_kernel()
    haar_and_cycles()
    arithmetic()
