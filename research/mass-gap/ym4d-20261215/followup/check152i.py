"""Finite falsification checks for round 152i. No continuum inference."""

import itertools
import math
import os
import resource
import sys
from collections import Counter

import numpy as np


def peak():
    factor = 1 if sys.platform == "darwin" else 1024
    amount = factor * resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert amount < 2_000_000_000
    return amount


def feature():
    # Compare explicit truncated derivatives of the scalar Gram feature
    # with the mixed polynomial formula. Only a one-coordinate polynomial.
    t = np.array([-1., -.7, 0., .3, 1.])
    f = t**3 - 3*t
    errors = []
    for beta in (.6, 1.2, 4.):
        columns = []
        for j in range(80):
            pref = math.sqrt(math.exp(-beta)*beta**j/math.factorial(j))
            first = j*t**(j-1) if j else 0.
            third = j*(j-1)*(j-2)*t**(j-3) if j >= 3 else 0.
            columns.append(pref*(third/beta**3 - 3*first/beta - f*t**j))
        matrix = np.array(columns)
        kernel = np.exp(beta*(np.outer(t, t)-1))
        first = kernel*(-np.subtract.outer(f, f)**2
                        + np.outer(3*t*t-3, 3*t*t-3)/beta)
        exact = first + kernel*(18*np.outer(t, t)/beta**2 + 6/beta**3)
        errors.append(np.max(abs(matrix.T @ matrix - exact)))
        # At the two poles the first derivative vanishes.
        assert first[0, -1] < 0 and first[0, 0] == first[-1, -1] == 0
    assert max(errors) < 1.e-12
    print("LM ordered derivative kernel max error", max(errors))


def geometry():
    checked = 0
    for j in (8, 16, 32, 64):
        starts = Counter()
        for x, y, z in itertools.product(range(2*j, 17*j//8), repeat=3):
            for a, b in itertools.product(range(j, 9*j//8), repeat=2):
                for shift in (0, j):
                    starts[x+a, y+shift, z+b] += 1
        pairs, selected, all_edges = set(), set(), set()
        for x, y, z in starts:
            def inside(a, b, c):
                return (3*j <= a <= 17*j//4 and 2*j <= b <= 17*j//8
                        and 3*j <= c <= 13*j//4)
            for u in range(x, x+j):
                assert inside(u, y, z) == (y < 3*j)
                assert not inside(u, y, z+j)
            assert x < 13*j//4 and z < 13*j//4
            key = ((y, z+j), (y, x+j))
            assert key not in pairs
            pairs.add(key)
            for axis, lo in ((0, x), (2, z)):
                kept = 0
                for pos in range(7*j//2, 15*j//4):
                    assert lo <= pos < lo+j
                    p = (pos, y, z+j) if axis == 0 else (x+j, y, pos)
                    all_edges.add((p, axis))
                    if sum(p) % 2 == 0:
                        selected.add((p, axis))
                        kept += 1
                assert kept == j//8
            checked += 1

        def conflicts(edges):
            counts = Counter()
            for p, axis in edges:
                for other in range(3):
                    if axis != other:
                        for off in (0, -1):
                            base = list(p)
                            base[other] += off
                            counts[tuple(base), tuple(sorted((axis, other)))] += 1
            return max(counts.values())

        assert conflicts(selected) == 1
        if j >= 16:
            assert conflicts(all_edges) > 1
        assert sum(starts.values()) == 2*(j//8)**5
        assert max(starts.values()) <= (j//8)**2
    print("LM/LR distinct starts", checked, "unthinned conflicts detected", 3)


def circle():
    # Exact trigonometric quadrature before the finite endpoint change.
    x = np.arange(8)*math.pi/4
    angles = np.array(np.meshgrid(*([x]*5), indexing="ij"))
    gap = angles[:-1] - angles[1:]
    u, v = np.meshgrid(np.arange(40)*math.pi/20, np.arange(40)*math.pi/20)
    errors, wrong, jac = [], [], []
    n, h = 14, 4
    for r in (.35, .7, .94):
        t = r/2
        z = 1+2*t**n

        def kernel(lag, diff):
            return 1+2*t**lag*np.cos(diff)

        weight = np.prod(kernel(1, gap), axis=0)*kernel(n-h, angles[-1]-angles[0])
        score = np.sum(r*np.sin(gap)/kernel(1, gap), axis=0)/h
        assert abs(weight.mean()-z) < 1.e-13
        for lag in (1, 2, 3):
            start, end = angles[0], angles[lag]
            expected = (t**lag-t**(n-lag))/(4*z)
            early = (-.5*np.sin(start)-np.cos(start)*score)*np.sin(end)
            contact = (1-lag/h)*np.cos(start)*np.cos(end)
            errors.append(abs((weight*(early+contact)).mean()/z-expected))
            wrong.append(abs((weight*early).mean()/z-expected))
            predicted = (t**lag+t**(n-lag))/(2*z)
            assert abs(wrong[-1] - (1-lag/h)*predicted) < 1.e-13

            def overlap(tau, power=.5):
                phi = u+tau*np.cos(u)*np.sin(v)
                det = 1-tau*np.sin(u)*np.sin(v)
                norm = (det**power*kernel(lag, phi-v)**2).mean()
                if power == 1:
                    assert abs(norm-(1+2*t**(2*lag))) < 1.e-13
                return (kernel(n-lag, u-v)*det**power*kernel(lag, phi-v)).mean()/z

            step = 1.e-4
            errors.append(abs((overlap(step)-overlap(-step))/(2*step)-expected))
            jac.append(abs((overlap(step, 0)-overlap(-step, 0))/(2*step)-expected))
            assert abs(jac[-1]-predicted/2) < 2.e-9
            bound = math.sqrt((1+2*t**(2*lag))*(1+2*t**(2*(n-lag))))/z
            for tau in (-.63, -.14, .14, .63):
                overlap(tau, 1)
                assert overlap(tau) <= bound + 1.e-13
    print("ED nine circles max error", max(errors), "min errors without contact",
          min(wrong), "without Jacobian", min(jac))
    assert max(errors) < 2.e-9 and min(wrong+jac) > 1.e5*max(errors)
    # Even a two-term signed spectral sum can have an exact late zero.
    assert abs(3**3 * (1/3)**3 - 2**3 * (1/2)**3) < 1.e-14
    assert 3**3 * (1/3) - 2**3 * (1/2) > 1


def tensor():
    # Conditional products with a shared hidden sign.
    n = 7
    samples = np.array(list(itertools.product((-1., 1.), repeat=n)))
    theta = .32
    rows = np.ones((len(samples), 1))
    for col in samples.T:
        pair = np.stack((np.cos(theta*col), np.sin(theta*col)), axis=1)
        rows = (rows[:, :, None]*pair[:, None, :]).reshape(len(samples), -1)
    expected = np.prod(np.cos(theta*(samples[:, None, :]-samples[None, :, :])), axis=2)
    assert np.max(abs(rows @ rows.T - expected)) < 1.e-13
    hidden, errors = [], []
    for sign in (-1., 1.):
        biases = sign*np.linspace(.31, .81, n)
        prob = np.prod((1+samples*biases)/2, axis=1)
        matrix = rows.T @ (prob[:, None]*rows)
        hidden.append(matrix)
        eig = np.array([1.])
        for bias in biases:
            det = (1-bias**2)*math.sin(2*theta)**2/4
            small = (1-math.sqrt(1-4*det))/2
            eig = np.kron(eig, [1-small, small])
        errors.append(np.max(abs(np.linalg.eigvalsh(matrix) - np.sort(eig))))
    mixture = sum(hidden)/2
    # Every unconditional single-site sign is unbiased.
    miss = abs(np.linalg.eigvalsh(mixture)[-1] - math.cos(theta)**(2*n))
    assert max(errors) < 1.e-13 and miss > .01
    print("NC conditional spectrum max error", max(errors), "mixture discrepancy", miss)


def mul(x, y):
    a, b, c, d = x
    return np.array([[a, -b, -c, -d], [b, a, -d, c], [c, d, a, -b],
                     [d, -c, b, a]]) @ y


def conj(x):
    return x*np.array([1., -1., -1., -1.])


def quaternion():
    rng = np.random.default_rng(152)
    basis = np.eye(4)
    errors, mistakes = [], []
    for _ in range(64):
        raw = rng.normal(size=(6, 4))
        left, right, r, s, x, y = raw/np.linalg.norm(raw, axis=1)[:, None]

        def face(a, b):
            return mul(mul(a, right), mul(conj(b), conj(left)))

        def difference(a, b):
            return (face(mul(r, a), mul(s, b))-face(a, b))[0]

        mat = np.array([[difference(i, j) for j in basis] for i in basis])
        chord = np.linalg.norm(r-mul(mul(left, s), conj(left)))
        errors.append(np.max(abs(mat.T @ mat - chord**2*basis)))
        errors.append(abs(x @ mat @ y-difference(x, y)))
        proj = (basis-np.outer(x, x)) @ mat @ (basis-np.outer(y, y))
        assert np.sum(proj**2) >= 2*chord**2-1.e-13
        mistakes.append(abs(chord-np.linalg.norm(r-s)))
    assert max(errors) < 1.e-13 and max(mistakes) > .5
    # The 24 Hurwitz units integrate quartic sphere moments exactly.
    units = np.vstack((basis, -basis, np.array(list(itertools.product((-.5, .5), repeat=4)))))
    norm = np.sum(units[:, 1:]**2, axis=1)
    assert abs(norm.var()/norm.mean()**2-1/9) < 1.e-14
    assert np.sum(units**2, axis=1).var() == 0
    print("FC 64 mixed matrices max error", max(errors), "untransported maximum",
          max(mistakes), "LR rank-three ratio", norm.var()/norm.mean()**2)


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
                "OMP_NUM_THREADS"):
        assert os.environ[key] == "1"
    for check in (feature, geometry, circle, tensor, quaternion):
        check()
        peak()
    print("OK, nice", os.getpriority(os.PRIO_PROCESS, 0), "peak bytes", peak(), "NumPy", np.__version__)
