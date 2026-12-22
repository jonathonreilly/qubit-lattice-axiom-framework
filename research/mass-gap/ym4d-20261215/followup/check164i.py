"""Finite controls for the cut, the gauge variation and the eight strips."""
import os
import resource
from itertools import combinations, product
from math import comb

assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
            "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    assert os.environ[key] == "1"

import numpy as np
from numpy.linalg import norm


def memory():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss  # Darwin bytes
    assert peak < 1_800_000_000
    return peak


def mul(a, b):
    x, y = a[..., :1], b[..., :1]
    u, v = a[..., 1:], b[..., 1:]
    return np.concatenate((x*y - (u*v).sum(-1, keepdims=True),
                           x*v + y*u + np.cross(u, v)), axis=-1)


def inv(a):
    return a * [1., -1., -1., -1.]


def exp(v):
    r = norm(v, axis=-1, keepdims=True)
    return np.concatenate((np.cos(r), v*np.sinc(r/np.pi)), axis=-1)


def log(q):
    v = q[..., 1:]
    return v / np.sinc(np.arctan2(norm(v, axis=-1, keepdims=True),
                                  q[..., :1])/np.pi)


def cubic(v):
    # Four inputs already in path order with orientation signs.
    p = sum(np.cross(v[..., i, :], v[..., j, :])
            for i, j in combinations(range(4), 2))
    return v.sum(-2)*p


def tile():
    rng = np.random.default_rng(1640)
    step = np.eye(4, dtype=int)
    l = 3
    sites = list(product(range(l+1), repeat=4))
    links = {(x, i): 0 for x in sites for i in range(4) if x[i] < l}
    links = {k: n for n, k in enumerate(links)}
    free = [n for (x, i), n in links.items()
            if all(0 < x[j] < l for j in range(4) if j != i)]
    middle = [x for x in sites if min(x) > 0 and max(x) < l]
    grad = np.zeros((len(links), len(middle)))
    for (x, i), n in links.items():
        y = tuple(x + step[i])
        if x in middle:
            grad[n, middle.index(x)] = -1
        if y in middle:
            grad[n, middle.index(y)] = 1
    g = grad[free]
    faces, weights = [], []
    for x in sites:
        for i, j in combinations(range(4), 2):
            if max(x[i], x[j]) == l:
                continue
            faces.append([links[x, i], links[tuple(x+step[i]), j],
                          links[tuple(x+step[j]), i], links[x, j]])
            weights.append(0.5**sum(x[k] in (0, l) for k in range(4)
                                    if k not in (i, j)))
    signs = np.array([1, 1, -1, -1])
    d = np.zeros((len(faces), len(links)))
    d[np.arange(len(faces))[:, None], faces] = signs
    a, w = d[:, free], np.array(weights)
    assert not np.any(a @ g) and not np.any(a[w < 1])
    assert w.sum() == 6*l**4
    b = rng.normal(size=(len(links), 3)) / 5
    b[free] = 0
    delta = a.T @ a + g @ g.T
    x = np.linalg.solve(delta, -a.T @ d @ b)
    direct = np.linalg.lstsq(np.sqrt(w[:, None])*a,
                             -np.sqrt(w[:, None])*(d @ b), rcond=1.e-12)[0]
    assert norm(x-direct) < 1.e-11
    c = a @ np.linalg.solve(delta, a.T)
    assert norm(c@c-c) < 1.e-11
    hb = b.copy()
    hb[free] = x
    z = rng.normal(size=x.shape)/5
    z -= g @ np.linalg.solve(g.T@g, g.T@z)
    full = hb.copy()
    full[free] += z
    energy = lambda y: (w[:, None]*(d@y)**2).sum()/2
    assert abs(energy(full)-energy(hb)-norm(a@z)**2/2) < 1.e-11

    def diff_colors(t):
        arr = hb.copy()
        arr[free] += t
        v = arr[faces]*signs[None, :, None]
        p = sum(np.cross(v[:, i], v[:, j])
                for i, j in combinations(range(4), 2))
        return (w[:, None]*(a@t)*p).sum(0)

    for i in range(3):
        flip = z.copy()
        flip[:, i] *= -1
        assert abs(diff_colors(flip)[i]+diff_colors(z)[i]) < 1.e-12
    v = full[faces]*signs[None, :, None]
    coeff = (w[:, None]*cubic(v)).sum()

    def actual(t):
        q = exp(t*v)
        p = mul(mul(q[:, 0], q[:, 1]), mul(q[:, 2], q[:, 3]))
        return (w[:, None]*(p-[1, 0, 0, 0])**2).sum()/2

    t = 0.0005
    err = abs((actual(t)-actual(-t))/(2*t**3)-coeff)
    assert abs(coeff) > .01 and err < 1.e-5
    print("tile faces, free links, minimizer and cubic errors",
          len(faces), len(free), norm(x-direct), err)


def variation():
    # Symmetric third derivative by polarization, then an actual gauge path.
    rng = np.random.default_rng(1641)
    n, lam = 12, 23.
    p = rng.normal(size=(4, 4))
    s = np.kron(np.eye(4)+p@p.T/30, np.eye(3))
    signs = np.array([1, 1, -1, -1])[:, None]
    basis = np.eye(n)
    v = (basis[:, None, None, :], basis[None, :, None, :],
         basis[None, None, :, :])

    def action(y):
        return cubic((y@s).reshape((*y.shape[:-1], 4, 3))*signs).sum(-1)/lam

    tensor = sum(i*j*k*action(i*v[0]+j*v[1]+k*v[2])
                 for i, j, k in product([-1, 1], repeat=3))/48
    g = rng.normal(size=n)
    lp = lambda y: 2*np.einsum("ijk,k->ij", tensor, y)
    z = lambda y: (s@(y-lp(y)@y/2)).reshape((4, 3))
    psi = rng.normal(size=(4, 3))
    left, right = psi[[0, 1, 3, 0]], psi[[1, 2, 2, 3]]
    u = left-right
    m = np.column_stack([(2*np.cross(left, e.reshape(4, 3))/lam).ravel()
                         for e in basis])
    j = np.linalg.solve(s, m@s)
    h = np.linalg.solve(s, u.ravel())
    path = lambda t: mul(mul(exp(t*left/lam), exp(z(g)/lam)),
                         inv(exp(t*right/lam)))
    t = .0001
    dz = lam*(log(path(t))-log(path(-t))).ravel()/(2*t)
    eps = dz-u.ravel()-m@z(g).ravel()
    delta = np.linalg.solve(basis-lp(g), -j@(lp(g)@g/2)
                            + np.linalg.solve(s, eps)+lp(g)@(h+j@g))
    tangent = h+j@g+delta
    residual = norm((z(g+t*tangent)-z(g-t*tangent)).ravel()/(2*t)-dz)
    assert residual < 1.e-9 and norm(eps) > .01
    # Color noncommutativity and the order of the two matrix factors matter.
    mean = sum(lp(e)@j@e for e in basis)
    assert norm(mean-np.array([np.trace(lp(e)@j) for e in basis])) < 1.e-12
    assert norm(mean) > 1.e-6
    assert norm(mean-np.array([np.trace(lp(e)@(j+j.T)/2) for e in basis])) < 1.e-12
    print("gauge variation residual, omitted tangent, mean", residual,
          norm(eps), norm(mean))


def grid():
    # One root and all choices on its cut children, including a mixed wall.
    unit = list(product(range(4), repeat=4))
    children = list(product([0, 2], repeat=4))
    cut = [c for c in children if max(c) < 3 <= max(c)+2]
    leaves = [sum(max(tuple(a+b for a, b in zip(c, v))) == 2
                  for v in product(range(2), repeat=4)) for c in cut]
    # A unit child can stop only. Count its bit as in AD.
    kraft = .5 + .5*np.prod([.5+.5*2.**(-u) for u in leaves])
    assert kraft <= 1 and len(cut) == 15
    assert sum(comb(len(cut), i) for i in range(16))+1 == 32769
    star = {}
    for cell in unit:
        for i in range(4):
            for v in product([0, 1], repeat=4):
                if v[i]:
                    continue
                x = tuple(a+b for a, b in zip(cell, v))
                star.setdefault((x, i), []).append(cell)
    count = 0
    for pattern in (0, 1, 819, 21845, 32767):
        tiles = [c for n, c in enumerate(cut) if (pattern >> n) & 1]
        for (x, i), cells in star.items():
            y = tuple(a+(j == i) for j, a in enumerate(x))
            if max(x) < 3 <= max(y):
                assert all(max(c) == 2 for c in cells)
                count += 1
            for c in tiles:
                if (c[i] <= x[i] < c[i]+2 and
                        all(j == i or c[j] < x[j] < c[j]+2 for j in range(4))):
                    assert all(tuple((a//2)*2 for a in q) == c for q in cells)
    print("tree code mass, straddler stars checked", kraft, count)


def sync():
    rng = np.random.default_rng(1642)
    frames = exp(rng.normal(size=(8, 3)))
    # Opposite faces are consecutive, +1 and -1 are indices 0 and 1.
    a = mul(inv(frames[:, None]), frames[None, :])
    r = a[:, 0].copy()
    r[1] = mul(a[1, 2], a[2, 0])
    good = mul(frames, r)
    assert norm(good-frames[0]) < 1.e-12
    wrong = mul(frames[1], mul(a[2, 0], a[1, 2]))
    assert norm(wrong-frames[0]) > .1
    print("eight rotations, error with reversed product",
          norm(good-frames[0]), norm(wrong-frames[0]))


if __name__ == "__main__":
    print("NumPy", np.__version__, "nice", os.getpriority(os.PRIO_PROCESS, 0))
    for check in (tile, variation, grid, sync):
        check()
        memory()
    print("peak bytes", memory())
