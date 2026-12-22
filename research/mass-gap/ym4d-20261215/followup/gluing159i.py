"""Finite controls for SG159i and BW159i. Use numeric-lock and one thread."""
import itertools
import math
import os
import resource
import sys

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS"):
    if os.environ.get(key) != "1":
        raise RuntimeError(f"set {key}=1")
if os.getpriority(os.PRIO_PROCESS, 0) < 10 or not __debug__:
    raise RuntimeError("run at nice 10 or higher with assertions")

import numpy as np


def signs(edges, n, rank):
    # Restrict to the two central gauge signs. Count the independent
    # comparisons from their exact joint distribution, without a tree.
    patterns = [tuple(g[u]*g[v] for u, v in edges)
                for g in itertools.product((-1, 1), repeat=n)]
    assert len(set(patterns)) == 2**rank
    assert patterns.count((1,)*len(edges)) == 2**(n-rank)
    return rank


def corners():
    time = list(zip([2, 3, 0, 1, 6, 7, 4, 5], range(8)))
    space = list(zip([1, 0, 3, 2, 5, 4, 7, 6], [1, 0, 3, 4, 5, 6, 7, 2]))
    ranks = [signs(time, 8, 4), signs(space, 8, 2), signs(time+space, 8, 5)]
    print("G time, space, corner", ranks)
    assert ranks[-1] != sum(ranks[:2])
    tri = list(zip([1, 0, 2], [0, 2, 1]))
    for n in range(4):
        for part in itertools.combinations(tri, n):
            signs(part, 3, min(2, n))
    # Equal counts of retained variables at two adjacent sites.
    assert signs(tri, 3, 2) < signs(tri[:1], 3, 1)+signs(tri[1:], 3, 2)


def gluing(r, b, count, w):
    # r is a real transfer with counting reference on rows.
    n = count*b
    v = 2*n-b
    lens = b-w, n-b-w, n-w
    u = np.linalg.eigvalsh(r)
    assert u.min() >= -1e-14 and abs(u.max()-1) < 1e-13

    def z(l):
        return sum(u**l)

    k, *arcs = (np.linalg.matrix_power(r, l) for l in (w, *lens))
    q = len(u)
    mass = np.zeros(2)
    aff = common = grid = 0.
    d = k.diagonal()
    for xyz in itertools.product(range(q), repeat=6):
        x, y = xyz[:3], xyz[3:]
        straight = math.prod(arcs[i][x[i], y[i]] for i in range(3))
        old = straight*k[y[0], x[1]]*k[y[1], x[0]]*k[y[2], x[2]]
        new = straight*k[y[0], x[0]]*k[y[1], x[2]]*k[y[2], x[1]]
        mass += (old, new)
        p0, p1 = old/z(n)**2, new/(z(b)*z(v))
        aff += math.sqrt(p0*p1)
        common += min(p0, p1)
        full = math.prod(d[j] for j in xyz)
        for i, j in itertools.product(x, y):
            scale = math.sqrt(d[i]*d[j])
            full *= math.prod(a[i, j]/scale for a in (k, *arcs))
        assert full <= min(old, new)+1e-13
        grid += full

    assert abs(mass/[z(n)**2, z(b)*z(v)]-1).max() < 1e-12
    assert common <= aff+1e-12 and aff <= 1/math.sqrt(z(n)*z(v))+1e-12
    floor = z(w)*(z(n)/z(w))**90
    assert grid >= floor*(1-1e-11) and common >= grid/z(w)**2*(1-1e-11)
    return common, aff, z(b)*z(v)/z(n)**2


if __name__ == "__main__":
    corners()
    for size in (2, 3):
        vals = gluing(np.eye(size), 8, 3, 4)
        assert max(abs(np.array(vals)-[1/size, 1/size, 1])) < 1e-12
        print("static", size, "common, affinity, ratio", vals)
    a = np.array([[1., .1, .2], [.2, .9, .12], [.08, .01, .96]])
    gram = a@a.T
    gram /= np.linalg.eigvalsh(gram).max()
    for eps in (1e-5, .1, 1.):
        mat = (1-eps)*np.eye(3)+eps*gram
        for w in (1, 3, 4):
            vals = gluing(mat, 8, 4, w)
            print("mix", eps, "strip", w, "common, affinity, ratio", vals)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak *= 1 if sys.platform == "darwin" else 1024
    assert peak < 500_000_000
    print("peak bytes", peak)
