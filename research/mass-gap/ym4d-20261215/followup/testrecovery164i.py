"""Finite path and diffusion controls for NR and DM. No continuum inference."""
import os
import resource
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
            "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    assert os.environ[key] == "1"

import numpy as np


def memory():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert peak < 1_800_000_000  # Darwin bytes
    return peak


def recovery():
    # Reversible two-state redraw, prior p and a rare starting event.
    p, r, n = Q(1, 31), Q(99, 100), 7
    worst, errors, final = Q(0), Q(0), Q(0)
    weights = (1-p, p)
    for path in product(range(2), repeat=n+1):
        mass = weights[path[0]]*prod(
            r*(i == j)+(1-r)*weights[j] for i, j in zip(path, path[1:]))
        posterior = [p+r**i*(x-p) for i, x in enumerate(path)]
        sq = [(path[0]-v)**2/(p*(1-p)) for v in posterior]
        worst += mass*max(sq)
        final += mass*sq[-1]
        errors += mass*any((v > Q(1, 2)) != path[0] for v in posterior)
    assert final == 1-r**(2*n)
    assert final <= worst <= 9*final
    assert 0 < errors <= 4*p*(1-p)*worst
    print("max error squared, final loss, relative classification cost",
          float(worst), float(final), float(errors/p))


def shares():
    m = 5
    # One selected, one revealed and one hidden entry per surface.
    counts = Counter()
    for a, b, c, x, y, z in product(range(m), repeat=6):
        k = (a+b+c) % m
        if (x+y+z) % m == k:
            counts[k, b, y, a, x] += (m*(k == 0)-1)**2
    assert len(counts) == m**5
    assert all(v == (m*(k == 0)-1)**2 for (k, *unused), v in counts.items())
    q = Q(1, 8)
    row = [Q(i == 0) for i in range(m)]
    for lag in range(1, 5):
        row = [q*u+(1-q)*sum(row)/m for u in row]
        assert row[0] == q**lag+(1-q**lag)/m
    print("squared tilt cells, fourth return", len(counts), row[0])


def diffusion():
    # Periodic comparison via the real-space precision and the Fourier symbol.
    size, m = 128, 8
    s = .75
    rho = np.exp(-1/m)
    shift = np.roll(np.eye(size), 1, axis=0)
    mat = ((1+rho**2)*np.eye(size)-rho*(shift+shift.T))/(1-rho**2)
    rates, vecs = np.linalg.eigh(mat)
    loss = np.dot(vecs[0]**2, -np.expm1(-s*rates)/rates)
    p = 2*np.pi*np.arange(size)/size
    d = ((1-rho)**2+4*rho*np.sin(p/2)**2)/(1-rho**2)
    err = abs(loss-np.mean(-np.expm1(-s*d)/d))
    assert err < 1.e-13
    ratios = []
    for m in (16, 64, 256, 1024):
        rho = np.exp(-1/m)
        p = 2*np.pi*np.arange(64*m)/(64*m)
        d = ((1-rho)**2+4*rho*np.sin(p/2)**2)/(1-rho**2)
        for s in (1/m, 1., m):
            ratios.append(np.mean(-np.expm1(-s*d)/d)/np.sqrt(s/m))
    assert .1 < min(ratios) <= max(ratios) < 3
    print("diffusion error, scaled range", err, min(ratios), max(ratios))


if __name__ == "__main__":
    print("NumPy", np.__version__, "nice", os.getpriority(os.PRIO_PROCESS, 0))
    for check in (recovery, shares, diffusion):
        check()
        memory()
    print("peak bytes", memory())
