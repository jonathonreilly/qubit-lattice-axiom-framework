"""Finite falsification tests for 160i. No thermodynamic or continuum inference."""
import itertools as it
import math
import os
import resource
import sys


def monitor():
    n = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    n *= 1 if sys.platform == "darwin" else 1024
    assert n < 1_000_000_000
    return n


for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
             "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    assert os.environ.get(name) == "1", name
assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
if not __debug__:
    raise RuntimeError("Assertions must be enabled")

import numpy as np


def cubic(g):
    x, y, z = g
    return x*y*z + x**3 - 3*x*y*y + 2*y*z*z - 2*y**3/3


def jet(g):
    x, y, z = g
    h = np.array([y*z+3*x*x-3*y*y, x*z-6*x*y+2*z*z-2*y*y, x*y+4*y*z])/3
    d = np.array([[6*x, z-6*y, y], [z-6*y, -6*x-4*y, x+4*z],
                  [y, x+4*z, 4*y]])/3
    return h, d


def gaussian():
    # The quadrature is exact for each polynomial used here, in exact arithmetic.
    nodes, weights = np.polynomial.hermite_e.hermegauss(5)
    total = np.zeros(4)
    for a in it.product(range(5), repeat=3):
        g = nodes[list(a)]
        w = np.prod(weights[list(a)])/(2*math.pi)**1.5
        h, d = jet(g)
        assert abs(np.trace(d)) < 1.e-12
        assert np.linalg.norm(d@g-2*h) < 1.e-12
        total += w*np.array([cubic(g)**2/2, 2.5*(h@h), np.trace(d@d)/2,
                             np.linalg.norm(d@h)**2])
    assert abs(total[0]-(total[1]-total[2])) < 1.e-11
    assert abs(total[0]-(total[1]+total[2])) > 1
    print("SC half variance, pre-volume, volume cost, E|Dh|^2", total)
    g = np.array([0.3, -0.8, 0.7])
    h, d = jet(g)
    residuals = []
    for t in [0.03, 0.015, 0.0075]:
        v = g-t*h
        # Differentiate the complete map numerically, without the trace identities.
        m = np.eye(3)
        for i, e in enumerate(np.eye(3)):
            u = e*0.125
            m[:, i] -= t*(jet(g+u)[0]-jet(g-u)[0])/0.25
        exact = (g@g-v@v)/2-t*cubic(v)+math.log(np.linalg.det(m))
        pred = (t**2*(2.5*(h@h)-np.trace(d@d)/2)
                + t**3*(-1.5*(h@d@h)-np.trace(d@d@d)/3)+t**4*cubic(h))
        residuals.append(float((exact-pred)/t**4))
    goal = -np.trace(np.linalg.matrix_power(d, 4))/4
    assert abs(residuals[-1]/goal-1) < 0.03
    print("SC residual / t^4", residuals, "limit", goal)


def kernels():
    # Scalar conjugate twists with frequency zero removed. This is a model
    # for the slow triple product, not the Wilson coefficient.
    for n in [8, 12, 20, 32]:
        z = 2*np.pi*np.arange(n)/n
        def kernel(a):
            v = 4*np.sin((z+a/n)/2)**2
            u = 4*np.sin(z/2)**2
            lap = v[:, None, None, None] + u[None, :, None, None]
            lap = lap + u[None, None, :, None] + u[None, None, None, :]
            lap.flat[0] = np.inf
            return np.fft.ifftn(1/lap)
        g0, gp, gm = [kernel(a) for a in (0, 0.2, -0.2)]
        assert np.max(abs(gp-np.conj(gm))) < 1.e-13
        odd = abs((gp-gm)[1, 0, 0, 0].imag)*n/0.4
        even = abs(np.sum(gp**3+gm**3-2*g0**3))*n*n/0.04
        assert odd > 0.01 and 1.e-6 < even < 1.0
        print("SQ scalar", n, "n odd derivative", odd, "n^2 even difference", even)
        monitor()


def edges(shape):
    for i in range(len(shape)):
        for x in it.product(*(range(a+(j != i)) for j, a in enumerate(shape))):
            yield i, x


def move(x, i):
    return tuple(a+(j == i) for j, a in enumerate(x))


def free(shape, edge):
    i, x = edge
    return all(j == i or 0 < a < shape[j] for j, a in enumerate(x))


def rank(shape):
    verts = math.prod(n-1 for n in shape)
    links = sum(free(shape, e) for e in edges(shape))
    return links-verts


def square(i, j, x):
    return [(i, x), (j, move(x, i)), (i, move(x, j)), (j, x)]


def wall(shape):
    # Build the rooted gauge and use only faces with three known links.
    a, b, h = shape
    unknown = {e for e in edges(shape) if free(shape, e)}
    for x, y, z in it.product(range(1, a), range(1, b), range(h-1)):
        unknown.remove((2, (x, y, z)))
    assert len(unknown) == rank(shape)
    used = set()
    def expose(i, x, wanted):
        face = square(i, 2, x)
        assert set(face) & unknown == {wanted}
        assert frozenset(face) not in used
        used.add(frozenset(face))
        unknown.remove(wanted)
    for z in range(1, h):
        for i, (x, y) in edges((a, b)):
            wanted = (i, (x, y, z))
            if wanted in unknown:
                expose(i, (x, y, z-1), wanted)
    for y in range(1, b):
        for x in range(1, a):
            expose(0, (x-1, y, h-1), (2, (x, y, h-1)))
    assert not unknown
    return len(used)


def hodge(shape):
    v = list(it.product(*(range(1, n) for n in shape)))
    e = [a for a in edges(shape) if free(shape, a)]
    idx = {a: i for i, a in enumerate(e)}
    d = np.zeros((len(e), len(v)))
    for k, (i, x) in enumerate(e):
        for p, sign in [(x, -1), (move(x, i), 1)]:
            if p in v:
                d[k, v.index(p)] = sign
    rows = []
    for i, j in it.combinations(range(4), 2):
        for x in it.product(*(range(n+(k not in (i, j))) for k, n in enumerate(shape))):
            row = np.zeros(len(e))
            for link, sign in zip(square(i, j, x), (1, 1, -1, -1)):
                if link in idx:
                    row[idx[link]] = sign
            if row.any():
                rows.append(row)
    curl = np.array(rows)
    assert not np.any(curl@d)
    def logdet(h):
        chol = np.linalg.cholesky(h)
        assert np.linalg.norm(chol@chol.T-h) < 1.e-9
        return 2*sum(map(math.log, np.diag(chol)))
    def spectral(component):
        return sum(math.log(sum(4*math.sin(k*math.pi/(2*n))**2 for k, n in zip(z, shape)))
                   for z in it.product(*(range(int(i != component), n)
                                         for i, n in enumerate(shape))))
    basis = np.linalg.qr(d, mode="complete")[0][:, len(v):]
    assert basis.shape[1] == rank(shape)
    matrix = curl@basis
    exact = 1.5*(logdet(d.T@d)-logdet(matrix.T@matrix))
    modes = 3*spectral(None)-1.5*sum(spectral(i) for i in range(4))
    assert abs(exact-modes) < 1.e-9
    assert abs(exact-(modes-1.5*spectral(None))) > 1
    print("PA", shape, "rank", rank(shape), "log determinant residual", exact-modes)


def plaquette():
    # SU(2) as complex 2 by 2 matrices, ordered links +i,+j,-i,-j.
    units = np.array([[[1j, 0], [0, -1j]], [[0, 1], [-1, 0]],
                      [[0, 1j], [1j, 0]]])
    links = np.array([[0.3, -0.8, 0.5], [-0.4, 0.2, 0.3],
                      [0.1, 0.6, -0.3], [0.9, 0.7, -0.4]])
    word = links*np.array([1, 1, -1, -1])[:, None]
    linear = word.sum(axis=0)
    quad = sum(np.cross(a, b) for a, b in it.combinations(word, 2))
    errs = []
    for u in [0.04, 0.02, 0.01]:
        prod = np.eye(2)
        for v in u*word:
            a = np.linalg.norm(v)
            prod = prod@(np.eye(2)*math.cos(a)+np.einsum("i,ijk->jk", v, units)*math.sin(a)/a)
        imag = np.array([-np.trace(prod@x).real/2 for x in units])
        errs.append(float(np.linalg.norm(imag-u*linear-u*u*quad)))
        assert np.linalg.norm(imag-u*linear+u*u*quad) > 10*errs[-1]
    assert all(7 < x/y < 9 for x, y in zip(errs, errs[1:]))
    print("LS two by two residuals", errs)


def splits():
    count = 0
    for shape in it.product(range(2, 7), repeat=4):
        n = max(shape)
        if n < 5:
            continue
        i = shape.index(n)
        w = shape[:i]+shape[i+1:]
        l, r = n//2, n-n//2
        assert rank(shape)-rank((l,)+w)-rank((r,)+w) == wall(w)
        assert min(l, min(w))*3 >= max(r, max(w))
        count += 1
    print("PA splits including forest exposure", count)


def shell(r, outer):
    # Compute weights from four incident cells, independently classify faces
    # on the cubical boundary from the coordinates of their four vertices.
    def inside(x, k):
        return all(-k <= a < k for a in x)
    def cell(x):
        return inside(x, outer) and not inside(x, r)
    counts = [0]*5
    for i, j in it.combinations(range(4), 2):
        for x in it.product(*(range(-outer, outer+(k not in (i, j))) for k in range(4))):
            pts = [x, move(x, i), move(x, j), move(move(x, i), j)]
            radii = [max(map(abs, y)) for y in pts]
            m = sum(cell(tuple(a-b for a, b in zip(x, z)))
                    for z in it.product(*(range(1+(k not in (i, j))) for k in range(4))))
            counts[m] += 1
            if 0 < m < 4:
                assert min(radii) == max(radii) and radii[0] in (r, outer)
    assert sum(i*c for i, c in enumerate(counts)) == 24*((2*outer)**4-(2*r)**4)
    assert counts[3] > 0
    print("AR face multiplicities 0..4", r, outer, counts)


if __name__ == "__main__":
    gaussian()
    kernels()
    plaquette()
    for dims in [(3, 3, 3, 3), (2, 3, 4, 5), (5, 2, 2, 3)]:
        hodge(dims)
    splits()
    for radii in [(1, 3), (2, 4)]:
        shell(*radii)
    print("Checks passed at nice", os.getpriority(os.PRIO_PROCESS, 0),
          "peak bytes", monitor())
