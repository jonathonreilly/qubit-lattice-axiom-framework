"""SP74 and LT74 controls. Finite chains and free modes only."""
from collections import defaultdict
from decimal import Decimal as D, getcontext
from itertools import product
from math import exp, fsum, log, log1p, pi

import os
import resource
import sys


def check_limits():
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
        assert os.environ[key] == "1"
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss * (1 if sys.platform == "darwin" else 1024) < 2_000_000_000
    return rss


check_limits()


def info(law, left, right, given):
    """Direct information from a normalized or unnormalized table."""
    def marginal(indices):
        hist = defaultdict(float)
        for state, weight in law.items():
            hist[tuple(state[i] for i in indices)] += weight
        return hist

    def cost(indices):
        return fsum(p * log(p) for p in marginal(indices).values() if p)

    joint = left + right + given
    return (cost(joint) + cost(given) - cost(given + left)
            - cost(given + right)) / fsum(law.values())


def cuts():
    # Nonuniform invariant law. Erase the end reports of the conditioning
    # strip and the two facing reports in all 16 combinations. Three interior
    # reports stay exact, so their screening errors vanish.
    # Shift 3d to -d. The exact facing rows are 10 and 14 at d=16.
    n = 64
    small = [-16, -14, 0, 8, 10, 12, 14, 16, 46]
    a = small.index
    tests = 0
    for r in (0.78, 0.93, 0.98):
        def law_at(times):
            tn = len(times)
            tab = {}
            for state in product(range(2), repeat=tn):
                weight = 1.0
                for j, y in enumerate(state):
                    decay = r ** ((times[j]-times[j-1]) % n)
                    weight *= (decay * (y == state[j-1])
                               + (1-decay) * (0.33 if y else 0.67))
                tab[state] = weight
            assert abs(fsum(tab.values())-1-r**n) < 1e-13
            return tab

        law = law_at(small)
        q = {j: info(law_at([0, 1, j]), [1], [2], [0])
             for j in range(2, 47)}
        target = info(law, [a(8)], [a(16)], [a(0), a(46)])
        assert abs(target-sum(q[16-k]-q[46-k] for k in range(8))) < 2e-13
        assert target >= 8*(q[16]-q[32]) - 1e-13
        for mask in product((0, 1), repeat=4):
            def keep(x, bit):
                return [a(x)] if mask[bit] else []

            o = [a(-16)] + keep(-14, 0) + keep(46, 1)
            u, v = [a(8)] + keep(10, 2), [a(16)] + keep(14, 3)
            mid = [a(12)]
            assert abs(info(law, u, v, mid+o)) < 2e-13
            for lft, rgt in ((u, v), (u, mid), (mid, v)):
                val = info(law, lft, rgt, o)
                lo = info(law, lft[:1], rgt[:1], [a(-14), a(46)])
                hi = info(law, lft[-1:], rgt[-1:], [a(-16)])
                assert lo-2e-13 <= val <= hi+2e-13
                tests += 1
    xor = {(x, y, x ^ y): 1 for x, y in product((0, 1), repeat=2)}
    assert info(xor, [0], [1], []) == 0
    assert abs(info(xor, [0], [1], [2]) - log(2)) < 1e-14
    print("cut comparisons", tests, "step sums 3, XOR conditioning reversal")


def gaussian():
    # Periodic OU covariance on circumference 4. Regress a pair on both
    # exterior pins, then integrate its scalar Gaussian information.
    for x, y in ((5/8, 7/8), (5/8, 3/4), (3/4, 7/8)):
        l, r = -7/8, 23/8

        def integrand(k):
            def cov(p, q):
                h = abs(p-q)
                return exp(-k*h) + exp(-k*(4-h))

            a, b = cov(l, l), cov(l, r)

            def residual(p, q):
                lq, rq = cov(l, q), cov(r, q)
                return cov(p, q) - (cov(p, l)*(a*lq-b*rq)
                                    + cov(p, r)*(a*rq-b*lq))/(a*a-b*b)

            rho2 = residual(x, y)**2 / (residual(x, x)*residual(y, y))
            return -k*k*log1p(-rho2)/(2*pi*pi)

        expected = pi*pi/720*((y-x)**-3-(y-l)**-3-(r-x)**-3+(r-l)**-3)
        observed = fsum(integrand((i+0.5)/100) for i in range(20000))/100
        assert abs(expected-observed) < 2e-10
        print(f"free profile {x} {y} = {observed:.10f}")


def conditional(tab, x, y, z):
    def p(idx):
        hist = defaultdict(D)
        for key, weight in tab.items():
            hist[tuple(key[i] for i in idx)] += weight
        return hist
    xyz, xz, yz, zz = [p(ids) for ids in [(x,y,z), (x,z), (y,z), (z,)]]
    return sum(v*(v*zz[c,]/(xz[a,c]*yz[b,c])).ln()
               for (a,b,c), v in xyz.items()) / sum(tab.values())


def late():
    getcontext().prec = 85
    r, d, volume = D("0.91"), 800, 13
    k = d//8
    states = range(3)
    assert (k+k+17*k+13*k) == 4*d
    # Two leading modes. Sum all four rows, including the observed pin.
    def step(x, y, n):
        return (1-r**n)/3 + r**n*(x == y)

    for h in (1, k):
        raw = {}
        for x, m, y, q in product(states, repeat=4):
            raw[x,m,y,q] = (step(x,m,h)*step(m,y,h)*step(y,q,17*h)
                            * step(q,x,13*h))
        assert abs(sum(raw.values())-1-2*r**(32*h)) < D("1e-78")
    print("four-row normalization at periods 32 and", 32*k)

    def ratio(law):
        c = conditional(law, 0, 2, 3)
        left = conditional(law, 0, 1, 3)
        right = conditional(law, 1, 2, 3)
        return volume*c/(left*right)

    result = ratio(raw)
    assert abs(result-volume) < D("0.002")
    print(f"raw multiplicity 2, ratio {result:.6f}, limit {volume}")
    vec = (-1, 0, 1)
    for vec2, scale in ((vec, 1), ((0, 1, -1), D("0.25")), ((1, -2, 1), 0)):
        projected = defaultdict(D)
        for (x,m,y,q), value in raw.items():
            for u, v in product((-1, 1), repeat=2):
                projected[u,m,v,q] += value*(2+u*vec[x])*(3+v*vec2[y])/24
        result = ratio(projected)
        target = 2*volume*scale
        assert abs(result-target) < D("0.00001")
        show = f"{result:.6f}" if target else f"absolute {abs(result):.3E}"
        print(f"binary squared alignment {scale}, ratio {show}, limit {target}")

    # Different check by direct enumeration of a binary one-site circle.
    bits = {}
    for x, m, y, q in product((-1, 1), repeat=4):
        bits[x,m,y,q] = ((1+x*m*r**k)*(1+m*y*r**k)
                         *(1+y*q*r**(17*k))*(1+q*x*r**(13*k)))/16
    single = ratio(bits)
    assert abs(single-2*volume) < D("0.00001")
    print(f"one and all sites {single:.6f} and {single/volume:.6f}")


if __name__ == "__main__":
    cuts()
    gaussian()
    late()
    print("peak RSS", check_limits(), file=sys.stderr)
