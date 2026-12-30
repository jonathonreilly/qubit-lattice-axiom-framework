"""Algebra checks for FE293. Python 3 and NumPy. No Wilson simulation."""
from fractions import Fraction as F
from itertools import product

import numpy as np


c = F(7071, 10000)
r = F(37, 45)
assert c*c < F(1, 2)
assert 3*(1-c) < 1 and 1/r + 3*(1-c)*r - c < F(37, 30)
assert F(3, 2)-F(8, 30) == F(37, 30)
assert F(407, 90) / F(314, 100)**2 < F(1, 2)
assert F(1355, 1000)*11 / (3*F(22, 7)**2) > F(1, 2)


def axes(d):
    """Left multiplication by the three imaginary basis elements."""
    a, b, c, e = d
    return np.array([[-b, a, -e, c], [-c, e, a, -b], [-e, -c, b, a]])


def axis(m, d, keep):
    mat = np.array([axes(d[i]) @ m[i] for i in keep])
    return np.linalg.svd(mat)[2][-1]


def bonds(x):
    return (x[:-1]*x[1:]).sum(axis=1)


rng = np.random.default_rng(4827693)
for rep in range(200):
    # Include identical paths. No extremality is assumed in this check.
    x = rng.normal(size=(2, 5, 4))
    x /= np.linalg.norm(x, axis=2, keepdims=True)
    if rep == 0:
        x[1] = x[0]
    m, d = x.mean(axis=0), (x[0]-x[1])/2
    for j in (0, 1):
        J = axis(m, d, [j+1, j+2])
        angles = np.clip(np.arange(5)-j, 0, 3)*np.pi/3
        costs = []
        for sign in (-1, 1):
            w = np.cos(angles[:, None])*d + sign*np.sin(angles[:, None])*np.array([J@axes(a) for a in d])
            for y in (m+w, m-w):
                assert np.allclose(np.linalg.norm(y, axis=1), 1)
            assert np.allclose(w[[0,4]], np.array([d[0], -d[4]]))
            costs.append(sum(bonds(d)-bonds(w)))
        assert np.isclose(np.mean(costs), bonds(d)[j:j+3].sum()/2)
    if rep == 0:
        continue
    radii = np.linalg.norm(d, axis=1)
    n = d/radii[:, None]
    j = 1 if radii[1] >= radii[3] else 3
    J = axis(m, d, [2, 4-j])
    angles = np.arange(5)*np.pi/4
    scores, moves = [], []
    for sign in (-1, 1):
        v = np.cos(angles[:, None])*n + sign*np.sin(angles[:, None])*np.array([J@axes(a) for a in n])
        z = np.sum(m*v, axis=1)
        mm = m-z[:, None]*v
        rp = np.sqrt(radii**2+z**2)
        dd = rp[:, None]*v
        assert np.allclose(np.delete(mm-m, j, 0), 0)
        assert np.allclose(np.linalg.norm(mm+dd, axis=1), 1)
        assert np.allclose(np.linalg.norm(mm-dd, axis=1), 1)
        assert np.isclose(rp[j]-radii[j], z[j]**2/(rp[j]+radii[j]))
        scores.append(bonds(dd))
        moves.append((mm[j]-m[j]) @ d[j])
    assert np.isclose(sum(moves), 0)
    assert np.allclose(np.mean(scores, axis=0), bonds(d)*(rp/radii)[:-1]*(rp/radii)[1:]/np.sqrt(2))

# Independently choosing signs breaks the rotation estimate.
a = np.arange(5)*np.pi/4
def rotation_cost(signs):
    return np.sum(1-np.cos(np.diff(a*np.array((1,)+signs+(1,)))))


common = np.mean([rotation_cost((i,)*3) for i in (-1, 1)])
separate = np.mean([rotation_cost(t) for t in product((-1, 1), repeat=3)])
assert np.isclose(common, 4-4/np.sqrt(2)) and common < 37/30
assert np.isclose(separate, 4-2/np.sqrt(2)) and separate > 37/30

# Correlated pins. Compute the norm from the whitened joint matrix.
prior = np.array([.93, .000001, .000001, .069998])
for _ in range(100):
    rows = np.exp(rng.uniform(-1/16, 1/16, (4, 15)))
    rows /= rows.sum(axis=1, keepdims=True)
    joint = prior[:, None]*rows
    whitened = joint/np.sqrt(prior[:, None]*joint.sum(axis=0)[None, :])
    sv = np.linalg.svd(whitened, compute_uv=False)
    assert np.isclose(sv[0], 1) and sv[1] < .5
print("FE293: scalar margins, rotations, independent-sign failure and correlated pins passed")
