"""Finite controls for SC, PW, AR, RH, SD and UL. No sampling of a Wilson law."""

import os
import platform
import resource
import sys
from fractions import Fraction
from itertools import combinations, product
from math import exp, expm1, log1p, pi

THREADS = ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS")
if not __debug__ or any(os.getenv(k) != "1" for k in THREADS):
    raise RuntimeError("Enable assertions and set each BLAS thread limit to one")
if os.getpriority(os.PRIO_PROCESS, 0) < 10:
    raise RuntimeError("Run at nice 10 or higher")

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsmr, splu


def peak():
    n = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        n *= 1024
    if n >= 2_000_000_000:
        raise MemoryError(n)
    return n


def powers():
    t, t0, n, ell, b, m, h, e, q = map(Fraction,
        ".267 .2665 .2 .152 .018 .033 .0159 .032 .069".split())
    a = e - Fraction(1, 2)
    pk = Fraction(399, 100)
    g = Fraction(1, 64)
    # Terms in the log integral per site. A logarithm is allowed with strict slack.
    costs = [2*e+b-ell, 1+2*ell+3*a, -4*b, -ell,
             Fraction("6.02")*ell-1, q+Fraction("2.04")*ell-1,
             Fraction("1.02")*ell-1, b-n+2*e, Fraction(".1")-4*n]
    assert all(x < -q for x in costs)
    assert 2*e+ell-n > 0  # uncovered strips
    assert q+Fraction("6.02")*ell-1 > -q  # naive use of Cauchy
    assert 4*t < 1+q and 4*t+2*a < 1000*(t-t0)/2
    assert pk*(t0-n) == Fraction(".265335")
    s = Fraction(1, 2)
    errors = [s-2*n-pk*(t0-n)/2, s+b+n+2*a, b-n+e, s+2*n+2*a,
              e-2*m, s+m+n+2*a, s+4*m+2*a]
    assert max(errors) < -e
    assert max(2*(n+a), a) < -2*m
    assert max(1+11*m+3*a, 1+18*m+4*a, 11*m+2*a) == Fraction("-.041")
    assert g < h < e/2 and 4*g < Fraction(".063") < 2*e
    assert Fraction(4, 3)*Fraction(19, 20)**2 == Fraction(361, 300)
    print("PW strict margins", -q-max(costs), -e-max(errors), h-g, 2*e-4*g)


I = np.eye(2, dtype=complex)
BASIS = np.array([[[0, 1j], [1j, 0]], [[0, 1], [-1, 0]], [[1j, 0], [0, -1j]]])


def unit(v):
    theta = np.linalg.norm(v)
    return np.cos(theta)*I + np.sinc(theta/pi)*np.tensordot(v, BASIS, axes=1)


def norm(x):
    return np.linalg.norm(x)/np.sqrt(2)


def inv(x):
    return x.conj().T


def haar_shift():
    # Integer quaternion group. Two edges leave the root of a square.
    # The right edge is the third tree edge and the top edge closes a loop.
    group = np.concatenate(([I], BASIS, [-I], -BASIS))
    index = range(len(group))
    mul = {}
    for i, j in product(index, repeat=2):
        matches = [k for k in index if np.array_equal(group[i] @ group[j], group[k])]
        assert len(matches) == 1
        mul[i, j] = matches[0]
    inverse = [next(j for j in index if mul[i, j] == 0) for i in index]
    shifts, images, wrong = (1, 3, 2, 1), set(), 0
    for u in product(index, repeat=4):
        start = (0, 0, u[0], u[1])
        end = (u[0], u[1], mul[u[0], u[2]], mul[u[0], u[2]])
        mapped = []
        for x, y, t, v in zip(start, end, shifts, u):
            a = mul[inverse[x], mul[t, mul[x, v]]]
            mapped.append(a)
            expected = mul[t, mul[mul[x, v], inverse[y]]]
            assert mul[mul[x, a], inverse[y]] == expected
            wrong += mul[mul[x, mul[t, v]], inverse[y]] != expected
        images.add(tuple(mapped))
    assert len(images) == 8**4 and wrong > 0
    print("finite Haar shift images, wrong unconjugated edges", len(images), wrong)


def gaussian_cost():
    # Integrate a correlated bivariate normal likelihood over independent normals.
    z, w = np.polynomial.hermite_e.hermegauss(60)
    x, y = z[:, None], z[None, :]
    prod = w[:, None]*w[None, :]/(2*pi)
    errors = []
    for s in (0., .10, .24):
        ratio = np.exp((2*s*x*y-s*s*(x*x+y*y))/(2*(1-s*s)))/np.sqrt(1-s*s)
        for q in (1, 2, 3):
            target = (1-s*s)**(-(q-1)/2)/(1-(q-1)**2*s*s)**.5
            errors.append(abs(np.sum(prod*ratio**q)-target))
    assert max(errors) < 1.e-12
    print("Gaussian likelihood error", max(errors))


def shifted(x, i):
    return tuple(a + (i == j) for j, a in enumerate(x))


def plaquette(u, x):
    return u[x, 0] @ u[shifted(x, 0), 1] @ inv(u[shifted(x, 1), 0]) @ inv(u[x, 1])


def matrix_tests(rng):
    z0 = (0,)*4
    offsets = list(product(range(2), repeat=4))
    edges = [(z0, 0), (shifted(z0, 0), 1), (shifted(z0, 1), 0), (z0, 1)]
    field = {(x, i): rng.normal(size=3) for x in product(range(3), repeat=4)
             for i in range(4) if x[i] < 2}
    gauge = {x: unit(rng.normal(size=3)) for x in product(range(3), repeat=4)}

    def path(u, x, z):
        p = I
        for i, move in enumerate(z):
            if move:
                p = p @ u[x, i]
                x = shifted(x, i)
        return p

    def average(u, transport):
        out = {}
        for x, i in edges:
            y = shifted(x, i)
            mats = []
            for z in offsets:
                a = u[tuple(k+l for k, l in zip(x, z)), i]
                if transport:
                    a = path(u, x, z) @ a @ inv(path(u, y, z))
                mats.append(a)
            mean = np.mean(mats, axis=0)
            out[x, i] = mean/norm(mean)
        return plaquette(out, z0)

    errors, deviations = [], []
    for eps in (0.004, 0.002, 0.001):
        u = {e: unit(eps*v) for e, v in field.items()}
        w = {(x, i): gauge[x] @ y @ inv(gauge[shifted(x, i)])
             for (x, i), y in u.items()}
        face = average(w, True)
        assert norm(face-gauge[z0] @ average(u, True) @ inv(gauge[z0])) < 2e-14
        plain = norm(average(w, False)-face)
        assert plain > 0.01
        ref = np.mean([path(w, z0, z) @ plaquette(w, z) @ inv(path(w, z0, z))
                       for z in offsets], axis=0)
        errors.append(norm(face-ref))

        # Differentiate a whole word by central differences using correlated colors.
        weights = np.array([1.2, -0.5, 0.2, 0.8])
        linear = weights @ [1, 1, -1, -1]
        dsq = []
        for color in np.eye(3):
            def word(t):
                return plaquette({edge: u[edge] @ unit(t*c*color)
                                  for edge, c in zip(edges, weights)}, z0)
            dsq.append(norm((word(1e-5)-word(-1e-5))/2e-5)**2)
        deviations.append(abs(np.mean(dsq)-linear**2))
    for values in (errors, deviations):
        ratio = np.array(values[:-1])/values[1:]
        assert np.all((ratio > 3.8) & (ratio < 4.2)), ratio
        print("matrix halving", values, ratio)
    print("omitted transport error", plain)


def box(n):
    vertices = list(product(range(n+1), repeat=4))
    edges = [(x, i) for x in vertices for i in range(4) if x[i] < n]
    numbers = {key: k for k, key in enumerate(edges)}
    faces = [(x, i, j) for x in vertices for i, j in combinations(range(4), 2)
             if x[i] < n and x[j] < n]
    cols = []
    for x, i, j in faces:
        cols.extend(numbers[k] for k in ((x, i), (shifted(x, i), j),
                                         (shifted(x, j), i), (x, j)))
    curl = coo_matrix((np.tile([1., 1., -1., -1.], len(faces)),
                       (np.repeat(np.arange(len(faces)), 4), cols)),
                      shape=(len(faces), len(edges))).tocsr()
    return edges, faces, curl


def projectors(rng):
    n = 6
    edges, faces, curl = box(n)
    free = np.array([all(0 < x[k] < n for k in range(4) if k != i)
                     for x, i in edges])
    plane = np.array([x[3] == n//2 and i != 3 for x, i in edges])
    missing = np.array([all(2 <= x[k] <= 4-(k == i) for k in range(3))
                        for x, i in edges]) & plane
    assert missing.sum() == 54
    v = rng.normal(size=curl.shape[0])
    # Two distinct rooted forests versus a singular rectangular least squares.
    a = curl[:, free]
    sol = lsmr(a, v, atol=1e-14, btol=1e-14, maxiter=1000)
    assert sol[1] == 2
    projected = a @ sol[0]
    for d in (0, 3):
        forest = np.array([i == d and x[i] < n-1 for x, i in edges])
        t = curl[:, free & ~forest]
        precision = splu((t.T @ t).tocsc())
        error = np.max(np.abs(projected - t @ precision.solve(t.T @ v)))
        print("relative curl", d, t.shape, error)
        assert error < 1e-10
        peak()

    # Mixed trace orthogonality with and without the hole primitive.
    frozen = curl[:, free & ~plane]
    movable = curl[:, free & (~plane | missing)]

    def residual(mat, target):
        res = lsmr(mat, target, atol=1e-14, btol=1e-14, maxiter=1000)
        assert res[1] == 2
        return target - mat @ res[0]

    b = rng.normal(size=len(edges))
    b[plane & ~missing] = 0.
    p0 = np.zeros_like(b)
    p0[missing] = b[missing]
    f = curl @ b
    w = residual(frozen, f-curl @ p0)
    v = residual(frozen, curl @ p0)
    missing_response = np.linalg.norm(v)
    assert missing_response > 1 and abs(w @ v - w @ (curl @ p0)) < 1e-8
    assert np.linalg.norm(w+v-residual(frozen, f)) < 1e-8
    good = residual(movable, f)
    defect = np.linalg.norm(movable.T @ good)
    assert defect < 1e-8
    assert np.linalg.norm(movable.T @ (w+v)) > 1
    print("disk primitive, stationarity", missing_response, defect)
    peak()


def continuum():
    # Spatial Gaussian profiles with transform exp(-|k|^2/2), point times.
    # Integrate over energy and over position independently for UL (4).
    v = 1/(12*pi**2)
    ratios = []
    for d in (2, 8, 32, 128):
        spectral = quad(lambda t: t**3*exp(-t-(t/d)**2), 0, 90,
                        epsabs=1e-12, epsrel=1e-12)[0]/(6*pi**2)
        def spatial(r):
            w = 1+(r/d)**2
            return (r*r*exp(-r*r/4)/(2*pi**.5)
                    * (w**-2-4*(r/d)**2/(3*w**3))/pi**2)
        direct = quad(spatial, 0, 30, epsabs=1e-12, epsrel=1e-12)[0]
        assert abs(direct-spectral) < 1e-13
        c = spectral/d**4
        cov = expm1(-1.5*log1p(-(c/(1+v))**2))/(1+v)**3
        ratios.append(cov*d**8*(1+v)**5*pi**4/1.5)
        print("scaled cross", d, spectral, direct, ratios[-1])
    assert np.all(np.diff(ratios) > 0) and abs(ratios[-1]-1) < .003


def rare_bit():
    p = 2.**-40
    pi0 = np.array([1-p, p])
    k = .8*np.eye(2)+.2*np.tile(pi0, (2, 1))
    joint = pi0[:, None]*k
    tv = np.abs(joint-np.outer(pi0, pi0)).sum()/2
    assert tv < 2e-12 and joint[1, 1]/p > .8
    print("rare bit TV, return", tv, joint[1, 1]/p)


if __name__ == "__main__":
    print("Python", platform.python_version(), "NumPy", np.__version__,
          "SciPy", scipy.__version__, "nice", os.getpriority(os.PRIO_PROCESS, 0))
    peak()
    powers()
    haar_shift()
    gaussian_cost()
    random = np.random.default_rng(157)
    matrix_tests(random)
    projectors(random)
    continuum()
    rare_bit()
    print("peak bytes", peak())
