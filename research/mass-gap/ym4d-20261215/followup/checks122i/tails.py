"""Exhaust the unit-moment cancellation and a rare atom analytically."""
from fractions import Fraction as Q
from itertools import product
from math import log
import os
import resource
import sys


def identities():
    cells = mistakes = 0
    for raw in product((1, 2, 5), repeat=6):
        q = {(x, y): Q(raw[3*x+y], sum(raw))
             for x in range(2) for y in range(3)}
        p = [sum(q[x, y] for y in range(3)) for x in range(2)]
        r = [sum(q[x, y] for x in range(2)) for y in range(3)]
        k = {(x, y): v/p[x]/r[y] for (x, y), v in q.items()}
        u2 = {z: v*k[z] for z, v in q.items()}
        ny = [sum(u2[x, y] for x in range(2)) for y in range(3)]
        z = sum(u2.values())
        m = [Q(3, 7), Q(5, 7)]
        positive = negative = initial = wrong = 0
        for (x, y), v in q.items():
            s = u2[x, y]/z
            ell = k[x, y]*r[y]/ny[y]
            positive += s*ell
            negative += s/ell
            initial += s*k[x, y]*p[x]/m[x]
            wrong += u2[x, y]*v/r[y]/ny[y]
        assert negative == 1
        assert positive*z == sum(u2[x, y]*v/p[x]/ny[y]
                                 for (x, y), v in q.items())
        assert initial*z == sum(u2[x, y]*v/r[y]/m[x]
                                for (x, y), v in q.items())
        mistakes += positive*z != wrong
        cells += len(q)
    assert mistakes
    print("unit moment identities in cells", cells)
    print("reversing the conditional in (2) failed in laws", mistakes)


def rare():
    # Exact rational arithmetic with a = log 2. Check the two orders
    # independently by enumerating the normalized square.
    for lag in (4, 8, 16):
        size = lag**3
        rho, h = Q(1, 2**lag), Q(1, 2**size)
        p = [1-h, h]
        m1 = m2 = signal = 0
        for x, y in product(range(2), repeat=2):
            k = 1-rho+(x == y)*rho/p[y]
            prob = p[x]*p[y]*k*k/(1+rho*rho)
            ratio = k/(1-rho*rho+rho*rho/p[y])
            z = max(ratio, 1/ratio)
            m1 += prob*z
            m2 += prob*z*z
            signal += prob*k
        assert m1 <= 4
        assert m2 >= (1-rho)**2*p[0]*rho**4/(2*h)
        assert signal >= rho**3/(2*h)
        rate = [(log(x.numerator)-log(x.denominator))/size
                for x in (m1, m2, signal)]
        print("size", size, "log per size for orders 1, 2 and signal",
              *(round(x, 6) for x in rate))


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) > 0
    assert all(os.environ[x] == "1" for x in
               ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"))
    identities()
    rare()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert peak < 1_000_000_000
    print("peak bytes", peak, "nice", os.getpriority(os.PRIO_PROCESS, 0),
          file=sys.stderr)
    print("finite diagnostics passed")
