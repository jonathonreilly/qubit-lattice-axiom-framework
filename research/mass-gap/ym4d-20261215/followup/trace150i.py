"""CS, SP and FP150i. Geometry, finite matrix and determinant checks only."""

from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb
import os
import resource
import sys

import numpy as np


def incidence():
    total = 0
    maximum = 0
    for side in (6, 7, 9):
        def add(x, i):
            return tuple((v+(j == i)) % side for j, v in enumerate(x))

        faces = [{(x, a), (x, b), (add(x, a), b), (add(x, b), a)}
                 for x, (a, b) in product(product(range(side), repeat=3),
                                          combinations(range(3), 2))]
        for p in faces[:3]:
            exterior = [q for q in faces if q != p and q & p]
            assert len(exterior) == 12
            multiplicity = {}
            for f in exterior:
                for e in f-p:
                    multiplicity[e] = multiplicity.get(e, 0)+1
            assert max(multiplicity.values()) <= 2
            for q in faces:
                if p == q:
                    continue
                removed = sum(bool(f & q) for f in exterior)
                assert removed <= (6 if p & q else 8)
                total += 1
                maximum = max(maximum, removed)
    print("ordered incident tests up to translation", total, "max overlap", maximum)


def crossings():
    # Two distant cyclic coordinates have disjoint action patches. Their two
    # neighboring coordinates interact. Work on all 3**4 states in row Haar
    # coordinates with the measure absorbed symmetrically in the kernel.
    n = 3
    x = np.arange(n)*2*np.pi/n
    cost = 1-np.cos(x[:, None]-x)
    grid = np.indices((n,)*4).reshape(4, -1)
    records = []
    wrong = []
    for beta in (.83, 1.6):
        c = np.exp(-beta*cost)
        c /= c[0].sum()
        cc = np.kron(np.kron(c, c), np.kron(c, c))
        d = np.exp(-beta*sum(w*cost[grid[j], grid[j+1]]
                            for j, w in enumerate((.22, .37, .19))))
        t = d[:, None]*cc*d
        lam, modes = np.linalg.eigh(t)
        r = t/lam[-1]
        vacuum = modes[:, -1]
        val = lam/lam[-1]
        assert min(val) > 0
        marks = [np.diag(1-np.cos(x[grid[j]]+.2)) for j in (0, 3)]
        moves = [np.linalg.solve(t, m@t) for m in marks]
        cutoff = [np.diag(np.exp(-cost[grid[j], grid[k]]))
                  for j, k in ((0, 1), (3, 2))]
        u, v = [q@a for q, a in zip(cutoff, moves)]
        assert np.max(abs(u.T@v-v@u.T)) < 1e-11
        # Independently form the two crossing functions and glue as ratios.
        i1, i2 = (u.T@r)/r, (r@v)/r
        o1, o2 = (r@u.T)/r, (v@r)/r
        for lag in range(18):
            power = np.linalg.matrix_power(r, lag)
            want = vacuum@u.T@power@v@vacuum
            outside = vacuum@(r*o1)@power@(r*o2)@vacuum
            if lag >= 2:
                inside = vacuum@(r*i1)@np.linalg.matrix_power(r, lag-2)@(r*i2)@vacuum
            elif lag == 1:
                inside = vacuum@(r*i1*i2)@vacuum
            else:
                inside = vacuum@(r*i2)@(r*i1)@vacuum
                wrong.append(abs(vacuum@(r*i1)@(r*i2)@vacuum-want))
            records.extend((abs(inside-want), abs(outside-want)))

        for shift in (0, 1):
            f = modes.T@u@vacuum
            g = modes.T@v@vacuum
            total = np.sum(f*val**shift*(1-val**2)**8*g)
            stencil = sum((-1)**k*comb(8, k)*(vacuum@u.T@
                          np.linalg.matrix_power(r, 2*k+shift)@v@vacuum)
                          for k in range(9))
            records.append(abs(stencil-total))
        # Check the signed second difference over the entire thermal spectrum.
        for time in (3, 5, 13):
            rho = np.linalg.matrix_power(r, time)
            rho /= np.trace(rho)
            ratio = val[None, :]/val[:, None]
            weights = val**time/sum(val**time)
            a, b = [modes.T@m@modes for m in marks]
            cross = np.sum(weights*(ratio**2-ratio**-2)*a*b)
            assert abs(cross) < 1e-10
            lhs = np.trace(rho@moves[0].T@moves[1])
            rhs = np.trace(marks[0]@r@r@marks[1]@np.linalg.matrix_power(r, time-2))
            rhs /= sum(val**time)
            records.append(abs(lhs-rhs))
        # A nonsymmetric degree block needs the incoming / outgoing ratio.
        ev, cols = np.linalg.eigh(c)
        block = np.kron(np.outer(cols[:, 0], cols[:, -1]), np.eye(n**3))
        first = d[:, None]*block/d
        second = (ev[-1]/ev[0])*block*d/d[:, None]
        records.append(np.max(abs(first@t-t@second)))
        wrong.append(np.max(abs(first@t-(ev[0]/ev[-1])**2*t@second)))
    print("crossing checks", len(records), "max error", max(records),
          "min rejected change", min(wrong))
    assert max(records) < 1e-10 and min(wrong) > 1e-9


def logdet(t, s):
    # Sum the actual spectrum. Only remove the single joint zero.
    h = 4*np.sin(np.pi*np.arange(s)/s)**2
    z = (h[:, None, None]+h[None, :, None]+h).ravel()
    k = 4*np.sin(np.pi*np.arange(t)/t)**2
    eigen = (z[:, None]+k).ravel()
    return np.log(eigen[1:]).sum(), 2*np.arcsinh(np.sqrt(z[1:])/2)


def pressure():
    assert Fr(3, 22)-Fr(2, 22) == Fr(1, 22)
    assert Fr(1, 2)-2*Fr(3, 22)-Fr(4, 22) == Fr(1, 22)
    assert Fr(6, 41) < Fr(3, 20) and Fr(8, 41)+Fr(3, 10) < Fr(1, 2)
    errors, dropped, top = [], [], []
    for s, t in product((5, 7, 12, 17, 21), (4, 5, 7, 9)):
        raw, omega = logdet(t, s)
        product_log = 2*np.log(t)+t*omega.sum()+2*np.log(-np.expm1(-t*omega)).sum()
        errors.append(abs(raw-product_log))
        dropped.append(abs(raw-product_log+2*np.log(t)))

    # Finite heat with a large multiplicity checks both top comparisons.
    for s, levels in product((8, 12, 32), ((.3, .4, .6), (.8, .799, .798))):
        def lp(k):
            return np.log(sum(j*v**k for j, v in zip((1, 250, 40), levels)))
        truth = np.log(max(levels))
        assert (lp(2*s)-lp(s))/s <= truth+1e-14 <= lp(4*s)/(4*s)+2e-14
        top.append(lp(4*s)/(4*s)-truth)
    print("determinants", len(errors), "max absolute log error", max(errors),
          "min omitted zero correction", min(dropped), "top brackets", len(top))
    assert max(errors) < 5e-9 and min(dropped) > 2

    # Product quadrature with a radial variable in a cubical sector.
    # Compare (10) with an independent joint frequency sum at diverse aspects.
    z, w = np.polynomial.legendre.leggauss(52)
    a = (z+1)/2
    r = a[:, None, None]
    q = np.pi*r
    om = 2*np.arcsinh(np.sqrt(np.sin(q/2)**2+np.sin(q*a[None, :, None]/2)**2
                              + np.sin(q*a[None, None, :]/2)**2))
    mass = 3*r**2*w[:, None, None]*w[None, :, None]*w[None, None, :]/8
    assert abs(mass.sum()-1) < 1e-12
    offsets = []
    for s, t in ((6, 6), (9, 4), (10, 7), (15, 5), (19, 18), (24, 4), (30, 9)):
        predicted = 2*np.log(s)+s**3*np.sum(mass*(t*om+2*np.log(-np.expm1(-t*om))))
        offsets.append(float(logdet(t, s)[0]-predicted))
    print("twist residuals in samples", offsets)
    assert max(map(abs, offsets)) < 10


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    assert all(os.environ[k] == "1" for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"))
    incidence()
    crossings()
    pressure()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    print("peak bytes", peak, "nice", os.getpriority(os.PRIO_PROCESS, 0))
    assert peak < 2_000_000_000
