"""Finite controls for CV, FI and BP159i. Use numeric-lock and one thread."""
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


def peak():
    usage = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    size = usage if sys.platform == "darwin" else usage * 1024
    if size >= 1_500_000_000:
        raise MemoryError(size)
    return size


def transform():
    # C = xyz is a trace-free cubic. Integrate the chart correction
    # as a polynomial by product Gauss-Hermite, including its odd term.
    x, w = np.polynomial.hermite_e.hermegauss(6)
    sums = np.zeros(4)
    for idx in itertools.product(range(len(x)), repeat=3):
        t = x[list(idx)]
        mass = np.prod(w[list(idx)]) / (2 * np.pi) ** 1.5
        a, b, c = t
        h = np.array([b*c, a*c, a*b])/3
        jac = np.array([[0, c, b], [c, 0, a], [b, a, 0]])/3
        assert abs(t@h-a*b*c) < 1e-12 and np.trace(jac) == 0
        sums += mass*np.array([(a*b*c)**2, h@h, np.trace(jac@jac),
                               np.trace(jac@jac@jac)])
    assert np.max(abs(sums-[1, 1/3, 2/3, 0])) < 2e-13
    assert abs(sums[1]-sums[0]) > 0.6  # discard the determinant term
    print("cubic, displacement, trace square, trace cube", sums)

    # One-dimensional signed L_s moments and a bad covariance.
    for t in (-0.04, 0.02):
        for v in (-7, 10):
            direct = (1+t)**v / math.sqrt(1+v*((1+t)**2-1))
            bound = math.exp(2*abs(v)*t*t + 6*v*v*t*t)
            assert direct <= bound
            if v == 10 and t == -0.04:
                failed = math.exp((2*abs(v)+2*v*v)*t*t)
                print("old bound, direct, proved bound", failed, direct, bound)
                assert direct > failed
    assert 1+10*((1-.1)**2-1) < 0  # tenth moment diverges


def kernels(shape):
    # One color. Gradient on positive links has Fourier symbol u.
    coords = np.ogrid[tuple(slice(n) for n in shape)]
    u = [np.exp(2j*np.pi*k/n)-1 for k, n in zip(coords, shape)]
    lap = sum(abs(v)**2 for v in u)
    lap.flat[0] = np.inf
    gamma, r1, r2 = {}, {}, {}

    def invert(f):
        out = np.fft.ifftn(f)
        assert abs(out.imag).max() < 2e-12
        return out.real.copy()

    for i, j in itertools.product(range(4), repeat=2):
        gamma[i, j] = invert(((i == j)-u[i]*u[j].conj()/lap)/lap)
        # D1 = [W x] R1, D2 = [W x]^2 R2, including constant tangents.
        a = (i == j)+(2+u[i])*u[j].conj()/lap
        a.flat[0] = 2*(i == j)
        r1[i, j] = invert(a)
        if i == j:
            b = 2/3+(2+4*u[i]/3)*u[i].conj()/lap
            b.flat[0] = 2
            r2[i] = b.real.mean()
        peak()
    return gamma, r1, r2


def face(i, j):
    # Each entry has link direction, shift from base and orientation.
    e = np.eye(4, dtype=int)
    zero = e[0]*0
    return [(i, zero, 1), (j, e[i], 1), (i, e[j], -1), (j, zero, -1)]


def fourth(gamma, word):
    # Taylor coefficient of Re(prod exp(t*v_i)) from scalar products.
    cov = np.array([[s*t*gamma[i, j][tuple(x-y)] for j, y, t in word]
                    for i, x, s in word])

    def paired(i, j, k, l):
        return (9*cov[i, j]*cov[k, l] + 3*cov[i, k]*cov[j, l]
                + 3*cov[i, l]*cov[j, k])

    out = sum(paired(i, i, i, i)/24 for i in range(4))
    for i, j in itertools.combinations(range(4), 2):
        out += paired(i, i, j, j)/4
        for k in range(4):
            out += paired(i, j, k, k)/(6 if k in (i, j) else 2)
    return (out + paired(0, 1, 2, 3) - paired(0, 2, 1, 3)
            + paired(0, 3, 1, 2))


def third_pair(gamma, left, right):
    # Sum of four triple products = det(v1+v4, v2-v4, v3+v4).
    # Pair with the other face using all six color permutations.
    def shifted(a, b):
        i, x, s = a
        j, y, t = b
        return (s*t)*np.roll(gamma[i, j], y-x, axis=(0, 1, 2, 3))

    def entry(i, j):
        return (shifted(left[i], right[j])
                + (-1)**i*shifted(left[3], right[j])
                + (-1)**j*shifted(left[i], right[3])
                + (-1)**(i+j)*shifted(left[3], right[3]))

    m = [[entry(i, j) for j in range(3)] for i in range(3)]
    total = 0.
    for j in range(3):
        k, l = (j+1) % 3, (j+2) % 3
        total += np.sum(m[0][j]*(m[1][k]*m[2][l]-m[1][l]*m[2][k]))
    peak()
    return 6*total


def pressure(shape):
    gamma, r1, r2 = kernels(shape)
    volume = math.prod(shape)
    rev = np.ix_(*[(-np.arange(n)) % n for n in shape])
    j2 = -6*sum(gamma[i, i].flat[0]*r2[i] for i in range(4))
    for i, j in itertools.product(range(4), repeat=2):
        j2 += 3*np.sum(gamma[i, j]*r1[i, j]*r1[j, i][rev])
    faces = [face(i, j) for i, j in itertools.combinations(range(4), 2)]
    # Independent eigenvalue count for the quadratic normalization.
    def curl_variance(word):
        return sum(s*t*gamma[i, j][tuple(x-y)]
                   for i, x, s in word for j, y, t in word)

    assert abs(sum(map(curl_variance, faces))-3*(1-1/volume)) < 1e-12
    quartic = sum(fourth(gamma, f) for f in faces)
    # Group the first face by symmetry only for isotropic grids.
    sample = faces[:1] if len(set(shape)) == 1 else faces
    half_var = (3/len(sample))*sum(third_pair(gamma, f, h)
                                  for f in sample for h in faces)
    assert half_var > 0
    result = j2+quartic+half_var
    print(shape, "J2, -A4, half variance, total", j2, quartic, half_var,
          result, flush=True)
    return result, j2+quartic


if __name__ == "__main__":
    transform()
    # Allés, Feo and Panagopoulos, hep-lat/9801003 (6),(8),(10).
    reference = 6*16*3*(0.0051069297-1/512)
    print("published perturbative comparison", reference)
    results = [pressure((n,)*4) for n in (4, 8, 12, 16, 20, 24)]
    other = pressure((8, 12, 12, 12))
    print("last two cube discrepancies", [x-reference for x, _ in results[-2:]])
    print("rectangular discrepancy", other[0]-reference, "peak bytes", peak())
    assert abs(results[-1][0]-reference) < 0.01
    assert abs(results[-1][0]-reference) < abs(results[0][0]-reference)
    assert abs(results[-1][1]-reference) > 0.1
    assert abs(other[0]-reference) < 0.05
