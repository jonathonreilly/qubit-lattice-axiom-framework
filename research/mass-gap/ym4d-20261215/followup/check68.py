"""Small controls for round 68. No sampling of a Wilson or continuum law."""
import os
import resource
from math import log, pi, sqrt

assert __debug__
assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS"):
    assert os.environ[key] == "1"
import numpy as np


def check(ok, message):
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 1_500_000_000
    assert ok, message
    print("pass", message)


def mul(a, b):
    return np.r_[a[0]*b[0] - a[1:]@b[1:],
                 a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])]


def inv(a):
    return a * [1, -1, -1, -1]


def adj(a, v):
    return mul(mul(a, np.r_[0., v]), inv(a))[1:]


def exp(v):
    z = np.linalg.norm(v)
    return np.r_[np.cos(z), np.sinc(z/pi)*v]


def colors(rng):
    # Nontrivial flat frames. Prefix x to b, suffix b to y, J from y to b.
    u, b, j = (exp(v) for v in rng.normal(size=(3, 3)))
    h = rng.normal(size=3)
    axes = np.eye(3)

    def error(theta, wrong=False):
        out = []
        for e in axes:
            direction = adj(j if wrong else inv(j), e)
            base = mul(inv(b), mul(inv(j), exp(theta*h)))

            def f(t):
                link = mul(exp(t*direction), b)
                return adj(mul(mul(u, link), base), e)

            out.append((f(1.e-5)-f(-1.e-5))/2.e-5)
        return np.linalg.norm(out)

    # For reverse use s as prefix before b^-1. The flat relation demands
    # that the remaining tail after b^-1 be J^-1.
    def reverse(theta):
        out = []
        for e in axes:
            d = adj(inv(j), e)

            def f(t):
                path = mul(mul(u, inv(mul(exp(t*d), b))), mul(inv(j), exp(theta*h)))
                return adj(path, e)

            out.append((f(1.e-5)-f(-1.e-5))/2.e-5)
        return np.linalg.norm(out)

    check(error(0) < 1.e-9 and reverse(0) < 1.e-9 and error(0, wrong=True) > .1
          and 1.99 < error(.002)/error(.001) < 2.01
          and 1.99 < reverse(.002)/reverse(.001) < 2.01,
          "PR68 forward and reverse contractions vanish in flat frames only with aligned colors")
    worst = 0.
    one = np.array([1., 0., 0., 0.])
    for i in range(90):
        a, b, c, d = (exp(v) for v in rng.normal(size=(4, 3)) * 2.**(-(i % 12)))
        p = mul(mul(a, b), inv(mul(d, c)))
        x = np.linalg.norm(a-one) + np.linalg.norm(c-one)
        y = np.linalg.norm(b-one) + np.linalg.norm(d-one)
        z = np.linalg.norm(p-one)
        err = np.linalg.norm((p-a-b+c+d)[1:])
        worst = max(worst, err/(x*y+(x+y)*z))
    check(0.01 < worst < 1, "RW68 perpendicular defects and the final face chord")


def shells(rng):
    x = rng.normal(size=51)
    w = (3*x-np.roll(x, -1))/4
    rest = x-w-np.roll(w, -1)
    check(np.max(abs(4*rest-x+2*np.roll(x, -1)-np.roll(x, -2))) < 1.e-13,
          "IN68 paired shell leaves a second difference")
    for m in (4, 16, 128, 1024):
        # Count the smallest common cells by XOR rather than hierarchy recursion.
        n = 4*m
        x = np.arange(n-1)
        a = 2.**(1+np.floor(np.log2(x ^ (x+1))))
        assert a.sum() == n*log(n, 2)
        assert np.sqrt(a).sum() < 3*n
        assert a@a == n*(2*n-2)
        for h in (1, n//8, n//2):
            offsets = np.arange(n-h)
            b = 2.**(1+np.floor(np.log2(offsets ^ (offsets+h))))
            assert np.sqrt(b).mean() <= 6*sqrt(h)
            assert b.mean() <= 6*h*log(2*n/h)
    check(True, "KS68 time strips, spatial seams and separate first and second moments")
    for j in range(3, 301):
        r = 2.**j
        n = 2.**(4*j//7)
        m = 2.**(3*j//4)
        assert m*(n**-1.5+n*n/r**2)*r**(3/28) <= 4.01
        assert r*m**-1.5*r**.125 <= 3
    check(True, "IN68 rounding slack for the two interior lengths")


def row(rng):
    # Test the path derivative by finite differences on spatial SU(2) links.
    # A single square with a detour at each vertex suffices for the curl test.
    one = np.array([1., 0., 0., 0.])
    links = [exp(v) for v in rng.normal(size=(7, 3))*.42]
    vel = rng.normal(size=(7, 3))*.28
    paths = [[], [4], [4, 5], [6]]
    edges = [(0, 1), (1, 2), (3, 2), (0, 3)]
    weights = [1, 1, -1, -1]

    def field(data):
        h = []
        for path in paths:
            p = one
            for i in path:
                p = mul(p, data[i])
            h.append(p)
        z = np.zeros(3)
        for i, (x, y) in enumerate(edges):
            z += weights[i]*mul(mul(h[x], data[i]), inv(h[y]))[1:]
        return np.sinc(np.linalg.norm(z)/pi)

    def move(data, v, t):
        return [mul(exp(t*q), u) for q, u in zip(v, data)]

    def grad(data):
        return np.array([(field(move(data, d, 1.e-5))-field(move(data, d, -1.e-5)))
                         / 2.e-5 for d in np.eye(21).reshape(21, 7, 3)]).reshape(7, 3)

    errors = []
    for t in (.1, .05, .025):
        end = move(links, vel, t)
        current = np.array([exp(t*q)[1:] for q in vel])
        left, right = grad(links), grad(end)
        diff = 2*(field(end)-field(links))
        errors.append(abs(((left+right)*current).sum()-diff))
        assert abs(((left-right)*current).sum()-diff) > errors[-1]*10
    check(all(6.5 < x/y < 9.5 for x, y in zip(errors, errors[1:])),
          "CU68 cubic trapezoid error with both terminal signs tested")
    g = [exp(v) for v in rng.normal(size=(4, 3))]
    changed = [mul(mul(g[x], links[i]), inv(g[y]))
               for i, (x, y) in enumerate(edges+[(0, 1), (1, 2), (0, 3)])]
    check(abs(field(changed)-field(links)) < 1.e-13
          and np.linalg.norm(grad(links)[4:]) > .01,
          "CU68 common conjugation and a nonzero derivative through the paths")


def transfer(rng):
    # Construct the insertion independently by finite path summation.
    a = rng.uniform(.05, 1., (6, 6))
    t = a@a.T
    t /= np.linalg.eigvalsh(t)[-1]
    u = rng.normal(size=(6, 6))
    op = np.einsum("ij,jk,ijk->ik", t, t, u.T[:, :, None]-u[None, :, :])
    assert np.max(abs(op+op.T)) < 1.e-14
    n = 40
    powers = [np.linalg.matrix_power(t, i) for i in range(n+1)]
    c = np.array([-np.trace(op@powers[tau-2]@op@powers[n-tau-2])
                  for tau in range(2, n//2+1)])
    assert np.min(c) > 0
    # In floating point the opposite-row correlation is below 1e-17.
    # Redo the trace in decimal from the upper triangle of the skew insertion.
    from decimal import Decimal, localcontext
    with localcontext() as ctx:
        ctx.prec = 65
        trans = np.vectorize(Decimal.from_float)(t)
        high = np.vectorize(Decimal.from_float)(np.triu(op, k=1))
        high = high-high.T
        powers = [np.linalg.matrix_power(trans, i) for i in range(n+1)]
        trace = np.array([-float(np.trace(high@powers[j-2]@high@powers[n-j-2]))
                          for j in range(2, n//2+1)])
    vals, vecs = np.linalg.eigh(t)
    rot = vecs.T@op@vecs
    np.fill_diagonal(rot, 0)
    positive = np.array([(vals**(j-2))@(rot**2)@(vals**(n-j-2))
                         for j in range(2, n//2+1)])
    check(np.max(abs(trace-positive)/positive) < 1.e-11
          and np.max(abs(c-trace)) < 1.e-14,
          "CU68 high-precision trace against squared spectral entries")
    logc = np.log(trace)
    check(np.max(np.diff(logc)) < 0 and np.min(np.diff(logc, 2)) > -1.e-8
          and logc[-1] >= logc[6] + 3*(logc[6]-logc[2])-1.e-9,
          "CU68 skew two-step insertion and late lower extrapolation")


def oscillator():
    # Independent Gaussian benchmark. Condition by inverting the full circle.
    d = 7
    a = np.eye(4*d)
    for u in (.071, .71, 1.4):
        cov = np.linalg.inv(2*np.cosh(u)*a - np.roll(a, 1, 0)-np.roll(a, -1, 0))

        def var(idx):
            v = cov[idx, 1]
            return cov[1, 1]-v@np.linalg.solve(cov[np.ix_(idx, idx)], v)

        delta = var([0, 2*d])-var([0, d, 2*d])
        assert abs(delta-np.sinh(u)/np.sinh(2*d*u)) < 1.e-12
    check(True, "Gaussian reference pin variance via independent Schur complements")
    values = []
    for b in (8, 16, 32, 64):
        n = 6*b
        k = 4*np.sin(pi*np.arange(n)/n)**2
        plane = k[:, None]+k[None, :]
        force = info = 0.
        for z in k:
            u = np.arccosh(1+.5*(z+plane))
            mask = u > 0
            u = u[mask]
            dv = np.sinh(u)/np.sinh(b*u)
            v = np.sinh((b//2-1)*u)/np.sinh(b*u/2)
            force += 4*dv.sum()
            info += np.log1p(dv/v).sum()
        # One zero momentum by continuous extension of the bridge formulas.
        values.append((4*pi**-2*b**4*(force+4/b)/n**3,
                       16*pi**-2*b**4*(info+log(1+1/(b-2)))/n**3))
    print("Gaussian ratios at B=8,16,32,64", np.round(values, 5).tolist())
    check(all(abs(a-1) < .12 for a in values[-1])
          and all(values[0][i] > values[1][i] > values[2][i] > values[3][i] for i in (0, 1)),
          "Gaussian force and information approach the fourth-power benchmark")


if __name__ == "__main__":
    rng = np.random.default_rng(68019)
    colors(rng)
    shells(rng)
    row(rng)
    transfer(rng)
    oscillator()
