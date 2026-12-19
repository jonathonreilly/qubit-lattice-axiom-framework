"""Finite checks of the round 90 entropy, heat and Wilson interaction arguments."""
import math
import os
import resource
import sys
from collections import Counter
from functools import cache
from itertools import product
from math import exp, fsum, log, sqrt

if not __debug__ or os.getpriority(os.PRIO_PROCESS, 0) <= 0:
    raise SystemExit("Enable assertions and use positive nice")
for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    if os.environ.get(name) != "1":
        raise SystemExit("Use one thread for every numerical library")


def peak():
    n = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        n *= 1024
    if n >= 1_500_000_000:
        raise MemoryError(n)
    return n


# Six sites plus a label. Integer weights, floating entropies.
sites = (1 << 6) - 1
label = 1 << 6


def weight(x):
    a, b, c, d, e, f, g = (1 if x & (1 << j) else -1 for j in range(7))
    return ((5 + 3*a*b) * (4 + 2*a*c*d) * (5 - 2*b*d*e) * (6 + 3*f*c)
            * (4 + e*f) * (5 + 2*g*a*e) * (5 - 2*g*c))


mass = {x: weight(x) for x in range(128)}
total = sum(mass.values())


@cache
def marginal(mask):
    out = Counter()
    for x, w in mass.items():
        out[x & mask] += w
    return out


@cache
def h(mask):
    return -fsum((w/total)*log(w/total) for w in marginal(mask).values())


def info(a, b, o):
    assert not ((a & b) | (a & o) | (b & o))
    return h(a | o) + h(b | o) - h(o) - h(a | b | o)


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask-1


def subsets(mask):
    sub = mask
    while True:
        yield sub
        if not sub:
            return
        sub = (sub-1) & mask


def probability(d, pool, q):
    return math.prod(q[i] if i & d else 1-q[i] for i in bits(pool))


def mask_checks():
    # Direct likelihood ratios, independent of the four-entropy calculation.
    def direct(a, b, o):
        z = marginal(o | a | b)
        return fsum(w/total * log(w*marginal(o)[x & o] /
                    (marginal(o | a)[x & (o | a)] * marginal(o | b)[x & (o | b)]))
                    for x, w in z.items())

    rates = {i: 1-i/80 for i in bits(sites)}
    pool = sites ^ 1
    linear = fsum(rates[j]*direct(1, j, pool ^ j) for j in bits(pool))
    base = h(sites)-h(pool)
    assert linear > 0.1
    errors = []
    for t in (0.01, 0.001, 0.0001):
        q = {i: rates[i]*t for i in rates}
        cost = fsum(probability(d, pool, q) * (h(sites ^ d)-h(pool ^ d))
                    for d in subsets(pool)) - base
        errors.append(abs(cost/t-linear))
        print(f"heterogeneous q={t:g} cost/q {cost/t:.9f} pair sum {linear:.9f}")
    assert errors[2] < 0.12*errors[1] < 0.12**2*errors[0]
    assert errors[2] < 1e-4

    def loss(t):
        q = dict.fromkeys(rates, t)
        return fsum(probability(d, sites, q)*info(d, label, sites ^ d)
                    for d in subsets(sites))

    for t in (0.06, 0.53, 0.91):
        q = dict.fromkeys(rates, t)
        gains = fsum(probability(d, sites ^ i, q)*direct(i, label, sites ^ i ^ d)
                     for i in bits(sites) for d in subsets(sites ^ i))
        step = 1e-5
        diff = (loss(t+step)-loss(t-step))/(2*step)
        print(f"label q={t:g} loss slope {diff:.9f} gain sum {gains:.9f}")
        assert abs(diff-gains) < 1e-9
    peak()


def groups(d):
    positions = [0, 3, 1, 5, 4, 9]
    while d:
        i = d & -d
        d ^= i
        k = i
        for j in bits(d):
            if abs(positions[i.bit_length()-1]-positions[j.bit_length()-1]) <= 1:
                k |= j
                d ^= j
                break
        yield k


def thinning():
    # Condition on each initial mask. Compare direct thinning with group marks.
    q = dict(zip(bits(sites), (0.82, 0.72, 0.62, 0.57, 0.52, 0.44)))
    result = Counter()
    paid = [0., 0., 0.]
    split = 0.
    for d in subsets(sites):
        prob = probability(d, sites, q)
        parts = list(groups(d))
        assert sum(parts) == d
        dual = h(sites)-h(sites ^ d)-fsum(h(sites)-h(sites ^ k) for k in parts)
        earlier = sites ^ d
        ordered = 0.
        for k in parts:
            ordered += info(k, sites ^ earlier ^ k, earlier)
            earlier |= k
        assert abs(ordered-dual) < 1e-12
        singles = sum(k for k in parts if k.bit_count() == 1)
        marked = final = 0.
        for left, coins in product(subsets(d), subsets(singles)):
            pr = 2.**(-d.bit_count()-singles.bit_count())
            result[left] += pr*prob
            remain = sum(k for k in parts if k & (left | coins))
            a = fsum(info(k, remain ^ k, sites ^ remain) for k in parts if k & remain)
            b = fsum(info(k & left, left ^ (k & left), sites ^ left)
                     for k in parts if k & left)
            assert b <= a + 1e-12
            marked += pr*a
            final += pr*b
            if any((k & left) not in (0, k) for k in parts):
                split += prob*pr
        assert marked <= 3*dual + 1e-12
        for i, value in enumerate((dual, marked, final)):
            paid[i] += prob*value
    pi = {i: q[i]/2 for i in q}
    assert max(abs(result[d]-probability(d, sites, pi)) for d in result) < 1e-13
    assert split > 0.1 and 0 < paid[2] < paid[1]
    print("group dual, marked, final", *(f"{x:.9f}" for x in paid))
    print(f"chance of splitting a pair, missed by group-only thinning {split:.9f}")
    peak()


def sphere(n):
    # Quadrature for one coordinate of Haar S^3.
    for j in range(1, n+1):
        angle = math.pi*j/(n+1)
        yield math.cos(angle), 2*math.sin(angle)**2/(n+1)


def heat(n, degree):
    # Density 1+k*x0*phi(y0). The x score is -k*x1*phi(y0)/d.
    # Independent heat attenuates degrees one and two at rates 3 and 8.
    grid = list(sphere(n))
    k = 0.81

    rate = degree*(degree+2)

    def phi(y):
        return y if degree == 1 else (4*y*y-1)/3

    def norm(r):
        return fsum(wx*wy*r*r*(1-x*x)*phi(y)**2/(3*(1+r*x*phi(y)))
                    for x, wx in grid for y, wy in grid)

    def gradient():
        for x, wx in grid:
            for raw, wy in grid:
                y = phi(raw)
                deriv = 1 if degree == 1 else 8*raw/3
                v, d = (1-x*x)/3, 1+k*x*y
                radial = k*k*v*y*y/d**4
                dx = k*k*y*y/d**2 + k**4*v*y**4/d**4 - radial
                dy = k*k*v*(1-raw*raw)*deriv**2/d**4
                yield tuple(wx*wy*d*z for z in (dx, dy, radial))

    ax, ay, radial = map(fsum, zip(*gradient()))
    assert radial > 0.005
    if degree == 2:
        assert abs(ax-ay) > 0.03
    old = 1.
    for t in (1e-4, 1e-5, 1e-6):
        both = norm(k)-norm(k*exp(-(3+rate)*t))
        one = norm(k)-norm(k*exp(-rate*t))
        q = (1-k)/(1+k)*(-math.expm1(-6*t))
        assert 0 < q*norm(k) < one
        assert (2*q-q*q)*norm(k) < both
        gain = (both-one)/(2*t)
        left = one/(2*t)
        error = max(abs(gain-ax), abs(left-ay))
        assert error < 0.12*old
        old = error
    assert error < 2e-5
    print(f"heat {n} degree {degree} returned {gain:.9f} vs {ax:.9f} remaining {left:.9f} vs {ay:.9f}"
          f" omitted tangent subtraction {radial:.9f}")
    peak()


def edge(n):
    # Isotropic opposite staples a=-b of length 2/sqrt(beta).
    # Their mixture cancels the leading bilinear term in log F.
    grid = list(sphere(n))

    def z(t):
        return fsum(w*exp(t*u) for u, w in grid)

    def series(t):
        # Even moments of S^3, or the power series for 2 I_1(t)/t.
        term = s = 1.
        for j in range(1, 60):
            term *= t*t/(4*j*(j+1))
            s += term
        return s

    for beta in (0.2, 1., 4.):
        values = []
        for dot, w in grid:
            t = sqrt(8*beta*(1-dot))
            assert abs(z(t)/series(t)-1) < 1e-12
            values.append((exp(beta*dot)*z(t), w))
        scale = fsum(f*w for f, w in values)
        mi = fsum(w*f/scale*log(f/scale) for f, w in values)
        l1 = fsum(w*abs(f/scale-1) for f, w in values)
        assert mi >= l1*l1/2 > 1e-7
        bad = [exp(beta*x+8*beta*(1-x)/8) for x, _ in grid]
        assert max(bad)-min(bad) < 1e-12
        # A free isolated Wilson face versus a rotation on only one edge.
        mean = fsum(w*u*exp(beta*u) for u, w in grid)/z(beta)
        div = beta*mean-log(z(beta))
        assert div > mean**2/2 > 0
        assert z(mean) <= exp(mean*mean/2)
        print(f"edge {n} beta={beta:g} mixed MI {mi:.9f} Pinsker {l1*l1/2:.9f}"
              f" isolated face KL {div:.9f} gauge lower {mean*mean/2:.9f}")
    peak()


if __name__ == "__main__":
    print("Python", sys.version.split()[0], "nice", os.getpriority(os.PRIO_PROCESS, 0))
    mask_checks()
    thinning()
    for size in (36, 64):
        heat(size, 1)
        heat(size, 2)
        edge(size)
    print("finite controls passed")
    print("resident bytes", peak(), file=sys.stderr)
