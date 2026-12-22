"""Finite controls for round 153i. Run with Python 3, -B -W error, assertions on."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, cos, dist, exp, factorial, fsum, log2, pi, sin, sqrt, tanh
import os
import resource
import sys
import time


def memory():
    size = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    size *= 1 if sys.platform == "darwin" else 1024
    assert size < 1_900_000_000
    return size


def stage_points(end, width):
    start = (0, 0)
    points = [start]
    for stage in range(width.bit_length()):
        x, y = tuple((1 if a >= 0 else -1) * ((abs(a) << stage) // width)
                     for a in end)
        points.extend([(x, points[-1][1]), (x, y)])
    return points


def add_run(chain, p, q, sign=1):
    if p == q:
        return
    axis = int(p[0] == q[0])
    assert p[1-axis] == q[1-axis]
    if p[axis] > q[axis]:
        return add_run(chain, q, p, -sign)
    for k in range(p[axis], q[axis]):
        x, y = (p[0], k) if axis else (k, p[1])
        chain[x, y, axis] += sign


def perimeter(chain, x, y, sign):
    chain[x, y, 0] += sign
    chain[x+1, y, 1] += sign
    chain[x, y+1, 0] -= sign
    chain[x, y, 1] -= sign


def geometry():
    tested = missed = 0
    for w in (2, 4, 8, 16, 32, 64):
        h = max(w // 8, 1)
        paths = {v: stage_points(v, w)
                 for v in product(range(-h, w+h), repeat=2)}
        counts = Counter()
        for p, a in paths.items():
            if min(p) >= 0 and max(p) < w:
                for u, v in zip(a, a[1:]):
                    add_run(counts, u, v)
            for direction in (0, 1):
                neighbor = (p[0]+1-direction, p[1]+direction)
                if neighbor not in paths:
                    continue
                b = paths[neighbor]
                chain = Counter()
                strips = Counter()
                for u, v, z, t in zip(a, a[1:], b, b[1:]):
                    add_run(chain, u, v)
                    add_run(chain, t, z)
                    assert dist(u, z) <= 1 and dist(v, t) <= 1
                    if u[direction] != z[direction]:
                        axis = 1-direction
                        for k in range(min(u[axis], v[axis]), max(u[axis], v[axis])):
                            step = 1 if v[axis] > u[axis] else -1
                            if direction == 0:
                                perimeter(strips, u[0], k, -step)
                            else:
                                perimeter(strips, k, u[1], step)
                if strips != chain:
                    missed += 1
                add_run(chain, p, neighbor)
                assert chain == strips
                tested += 1
        assert sum(counts.values()) == w*w*(w-1)
        load = sum(n*n for n in counts.values()) / w**4
        assert load <= 8*(1+log2(w))
        memory()
    assert missed == tested
    print("neighbor chains, missing final bond failures", tested, missed)


def mul(a, b):
    s, x, y, z = a
    t, i, j, k = b
    return (s*t-x*i-y*j-z*k, x*t+s*i+y*k-z*j,
            y*t+s*j+z*i-x*k, z*t+s*k+x*j-y*i)


def adj(q):
    a, b, c, d = q
    return a, -b, -c, -d


def unit(q):
    r = sqrt(sum(x*x for x in q))
    return tuple(x/r for x in q)


def prodq(seq):
    v = (1., 0., 0., 0.)
    for q in seq:
        v = mul(v, q)
    return v


def quat(i):
    return unit(tuple(sin(.367*(i+1)*(j+2)) for j in range(4)))


def expq(angle):
    a, b, c = unit((1, -2, 3))
    return cos(angle), a*sin(angle), b*sin(angle), c*sin(angle)


def mean(values):
    return tuple(fsum(row)/len(values) for row in zip(*values))


def rotate(theta, wrong=False):
    length = 8
    prefix = expq(0)
    result = expq(0)
    for i in range(length):
        if i == length//2:
            prefix = mul(prefix, quat(51))
            result = mul(result, quat(51))
        rot = prodq([adj(prefix), expq(theta/length), prefix])
        before, after = [], []
        for j in range(4):
            src, u, tgt = [quat(100*i+3*j+t) for t in range(3)]
            before.append(prodq([src, u, adj(tgt)]))
            if i < length//2:
                shifted = prodq([adj(src), rot, src, u])
            elif wrong:
                shifted = prodq([u, adj(src), adj(rot), src])
            else:
                shifted = prodq([u, adj(tgt), adj(rot), tgt])
            after.append(prodq([src, shifted, adj(tgt)]))
        reverse = i >= length//2
        p0, p1 = unit(mean(before)), unit(mean(after))
        prefix = mul(prefix, adj(p0) if reverse else p0)
        result = mul(result, adj(p1) if reverse else p1)
    return dist(result, mul(expq(theta), prefix))


def polar(u):
    m = mean(u)
    x = 1 - sum(t*t for t in m)
    return tuple(t*(1+x/2+3*x*x/8) for t in m)


def angles():
    clean = max(rotate(a) for a in (-1.2, -.1, .3, 2.1))
    wrong = max(rotate(a, True) for a in (-1.2, -.1, .3, 2.1))
    assert clean < 1e-12 and wrong > 1e-3
    print("rotation error and incorrect reverse frame", clean, wrong)
    left, right = quat(41), quat(19)

    def join(t, both):
        frames = [expq(t)]*3 + [expq(0)]*5
        a = polar([mul(left, adj(v)) for v in frames])
        b = polar([mul(v, right) if both else right for v in frames])
        return mul(a, b)

    step = 1e-5
    paired, unpaired = [dist(join(step, b), join(-step, b))/(2*step)
                        for b in (True, False)]
    assert paired < 1e-9 and abs(unpaired - 3/8) < 1e-9
    print("shared frame derivative and one-sided control", paired, unpaired)


def features():
    err = 0
    for x, y, beta, p in product((-.6, .35), (.23, -.2), (.85, 3.), (1, 3, 7)):
        def at(u, n):
            # Apply (d/du divided by beta minus the frozen value u)^p.
            return sqrt(beta**n / factorial(n))*fsum(
                comb(p, k)*(-u)**(p-k)*u**(n-k)*factorial(n)
                / factorial(n-k) / beta**k for k in range(min(n, p)+1))
        direct = fsum(at(x, n)*at(y, n) for n in range(80))*exp(-beta*x*y)
        terms = [(factorial(p)/factorial(p-k))**2 *
                 (-(x-y)**2)**(p-k) / (factorial(k)*beta**k)
                 for k in range(p+1)]
        assert terms[0] < 0
        err = max(err, abs(direct-fsum(terms))/sum(map(abs, terms)))
    assert err < 1e-12
    print("odd Gram formula scaled error", err)
    slacks, deficits = [], []
    for beta in (.4, 1., 2., 5.):
        # On two spins, g(x)=(3x-x^3)/2=x, g' vanishes on both.
        # The odd normalized eigenvalue follows by diagonalizing the 2x2 kernel.
        eig = (exp(beta)-exp(-beta))/(exp(beta)+exp(-beta))
        assert abs(eig-tanh(beta)) < 1e-14
        bound = eig + 9*eig/(2*beta**2) + 3/(2*beta**3)
        slacks.append(bound-1/eig)
        deficits.append(1/eig-eig)
    assert min(slacks) > 0 and min(deficits) > 0
    print("inverse slack and omission failure, minima", min(slacks), min(deficits))


def score():
    worst = 0
    failure = []
    # Haar class integral with density proportional to exp(beta*x).
    for beta in (.3, 1., 2.5, 7., 20.):
        theta = [(j+.5)*pi/512 for j in range(512)]
        data = [(cos(t), sin(t)**2*exp(beta*cos(t))) for t in theta]
        z = fsum(w for _, w in data)

        def avg(fn):
            return fsum(w*fn(x) for x, w in data)/z

        def div(x):
            return -2*beta*(1-x*x)+6*x

        pairing = avg(lambda x: 2*x*div(x))
        grad = avg(lambda x: 4*(1-x*x))
        lhs = avg(lambda x: 4*beta**2*(1-x*x)**2)
        hess = avg(lambda x: 4*beta*x*(1-x*x))
        correction = avg(lambda x: 16*(4*x*x-1))
        worst = max(worst, abs(avg(div)), abs(pairing-grad),
                    abs(lhs-hess-correction))
        failure.append(abs(lhs-hess))
    assert worst < 1e-11 and min(failure) > 1e-6
    print("weighted score error and min omitted correction", worst, min(failure))


def heat():
    # Exact positive reversible three-state example. Only state 2 is reported.
    f = Fraction
    mu = (f(1, 2), f(1, 3), f(1, 6))
    p = ((f(5, 6), f(1, 6), 0),
         (f(1, 4), f(5, 8), f(1, 8)),
         (0, f(1, 4), f(3, 4)))
    cells = ((0, 1), (2,))
    ix = range(3)
    assert all(sum(row) == 1 and row[i] >= f(1, 2) for i, row in enumerate(p))
    assert all(mu[i]*p[i][j] == mu[j]*p[j][i] for i, j in product(ix, repeat=2))

    def multiply(a, b):
        return tuple(tuple(sum(x*y for x, y in zip(row, col))
                           for col in zip(*b)) for row in a)

    def compress(a):
        return tuple(tuple(sum(mu[i]*a[i][j] for i in u for j in v)
                           / sum(mu[i] for i in u) for v in cells) for u in cells)

    def trace(a):
        return sum(row[i] for i, row in enumerate(a))

    power = p
    compressed = compress(p)
    wrong = compressed
    for n in range(1, 10):
        actual = trace(compress(power))
        direct = 2*sum(mu[i]*power[i][j] for cell in cells
                       for i, j in product(cell, repeat=2))
        assert actual / 3 <= direct <= 5*actual / 3
        assert 1 < actual < trace(power)
        if n > 1:
            assert trace(wrong) < actual
        if n == 2:
            print("exact projected trace and prematurely projected value",
                  actual, trace(wrong))
            assert actual == sum(mu[i]*sum(p[i][j] for j in c)**2 /
                                 sum(mu[j] for j in c)
                                 for i in ix for c in cells)
        power = multiply(power, p)
        wrong = multiply(wrong, compressed)


def nested():
    # 24-cell cubature. Sign symmetry kills odd powers and the degree-four
    # diagonal and mixed coordinate moments are 1/8 and 1/24.
    nodes = [tuple(float(i == j)*s for i in range(4))
             for j in range(4) for s in (-1, 1)]
    nodes.extend(product((-.5, .5), repeat=4))
    assert sum(z[0]**4 for z in nodes) == 3
    assert sum(z[0]**2*z[1]**2 for z in nodes) == 1

    def chi(n, q):
        a, b = 0., 1.
        for _ in range(n):
            a, b = b, 2*q[0]*b-a
        return b

    error = canceled = 0.
    for seed in range(10):
        a, b, c, d, g = [quat(89*seed+i) for i in range(5)]
        p = prodq([a, c, adj(b), adj(d)])
        q = prodq([a, g, adj(b), adj(d)])
        v = mul(adj(c), g)
        canceled = max(canceled, abs(mul(adj(p), q)[0]-v[0]))
        for i in range(6):
            for j in range(6-i):
                actual = fsum(chi(i, y)*chi(j, mul(y, v)) for y in nodes)/24
                target = chi(j, v)/(j+1) if i == j else 0.
                error = max(error, abs(actual-target))
    assert error < 1e-12 and canceled < 1e-12
    # Same scalar data but different relative classes.
    p, q = nodes[2], nodes[4]
    assert p[0] == q[0] == 0
    assert mul(adj(p), p)[0] == 1 and mul(adj(p), q)[0] == 0
    print("nested cancellation and scalar projection errors", canceled, error)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    started = time.monotonic()
    print("Python", sys.version.split()[0], "nice", os.getpriority(os.PRIO_PROCESS, 0))
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 1
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
        assert os.environ[key] == "1"
    geometry()
    angles()
    features()
    score()
    heat()
    nested()
    print("elapsed seconds", round(time.monotonic()-started, 3), "peak bytes", memory())
