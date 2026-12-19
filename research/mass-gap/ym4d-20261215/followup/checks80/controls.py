"""Finite controls for round 80. No sampled input or infinite-volume inference."""

from fractions import Fraction as Q
from itertools import product
from math import fsum, log, sqrt
import os
import resource
import sys


def check(value):
    if not value:
        raise AssertionError("failed finite control")


def close(x, y):
    check(abs(x - y) <= 2e-12 * (1 + abs(x) + abs(y)))


def resources():
    check(sys.flags.optimize == 0)
    check(os.getpriority(os.PRIO_PROCESS, 0) >= 10)
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
        check(os.environ[var] == "1")
    unit = 1 if sys.platform == "darwin" else 1024
    check(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * unit < 1_500_000_000)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def measured_heat():
    # This five-cycle is positive definite since 7 - 8 cos(pi/5) > 0.
    # A nonnegative Gram decomposition would require trace >= 40 by
    # triangle-freeness and the arithmetic-geometric mean on each edge.
    cycle = [[7 if i == j else 4 if (i-j) % 5 in (1, 4) else 0
              for j in range(5)] for i in range(5)]
    vectors = list(product(range(2), repeat=5))[1:] + [(7, 1, 3, 10, 2)]
    count = 0
    for mat in (cycle, [[1] * 5 for _ in range(5)],
                [[i*j + (i == j) for j in range(5)] for i in range(5)]):
        for b in vectors:
            powers = [b]
            for _ in range(10):
                powers.append([dot(row, powers[-1]) for row in mat])
            for a in vectors:
                h2 = dot(a, a) * dot(b, b)
                m = [dot(a, w) for w in powers]
                for n in range(1, 10):
                    check(h2 * m[n+1]**(2*n) >= m[n]**(2*n+2))
                    count += 1
    # Without positive semidefiniteness the swap has m1=1 and m2=0.
    swap = [[0, 1], [1, 0]]
    check(swap[0][1] == 1 and dot(swap[0], swap[1]) == 0)
    print("OS80 integer inequalities", count, "swap violates one-step")


def replacement():
    # Direct enumeration with a uniform three-point reference on W.
    # The two halves are independent given W. Each sends a noisy bit.
    states = range(3)
    bits = range(2)
    q = [Q(i*i, 14) for i in (1, 2, 3)]
    channel = [[Q(v, 11), 1-Q(v, 11)] for v in (1, 5, 8)]
    report = [[Q(5, 6), Q(1, 6)], [Q(1, 4), Q(3, 4)]]
    prob = [[sum(channel[x][u]*report[u][t] for u in bits)
             for t in bits] for x in states]

    def ratio(x, z, u):
        return Q(z+1, x+1) * channel[z][u] / channel[x][u]

    def change(x, u, v):
        return sum(ratio(x, z, u)*ratio(x, z, v) for z in states) / 3

    true = sum(q[x]*channel[x][u]*channel[x][v]*change(x, u, v)
               for x, u, v in product(states, bits, bits))
    check(true == 1)
    joined = sum(q[x]*channel[x][u]*channel[x][v]*report[u][t]*report[v][t]
                 * change(x, u, v)/prob[x][t]
                 for x, u, v, t in product(states, bits, bits, bits))
    variance = Q(0)
    single = double = 0.
    for t in bits:
        pt = sum(q[x]*prob[x][t] for x in states)
        r = [p[t]/pt for p in prob]
        c2 = dot(q, [w*w for w in r])
        expression = sum(c2/w - 2 + w for w in r)/3
        squared = Q(0)
        for x, z in product(states, repeat=2):
            mean = sum(channel[x][u]*report[u][t]*ratio(x, z, u)
                       for u in bits)/prob[x][t]
            squared += q[x]*r[x]*(mean - Q(z+1, x+1))**2 / 3
        check(squared == expression)
        variance += pt * squared
        single += pt * sum(q[x]*r[x]*sqrt(r[x]) for x in states)
        for s in bits:
            rr = [p[t]*p[s] for p in prob]
            pts = dot(q, rr)
            double += sum(q[x]*rr[x]*float(rr[x]/pts)**0.2 for x in states)
    check(joined - 1 == variance > 0)
    check(1 < single <= 1 + variance/2)
    check(1 < double <= single**0.8)
    print("MH80 and RM80 exact excess", variance)
    print("one-sided and joint moments %.10f %.10f" % (single, double))


def divergence(p, q):
    return fsum(t*log(t/q[k]) for k, t in p.items())


def surface():
    # Two coupled spins per slice with a reversible positive transfer.
    # Summing the final exterior gives the (b,x,y) experiment.
    spins = (-1, 1)
    raw = {}
    for b, x, y, c in product(spins, repeat=4):
        raw[b, x, y, c] = 3**((b == x)+(c == y))*5**(x == y)*2**(b == c)
    total = sum(raw.values())
    joint = {k: v/total for k, v in raw.items()}

    def marginal(*indices):
        out = {}
        for record, val in joint.items():
            key = tuple(record[i] for i in indices)
            out[key] = out.get(key, 0.) + val
        return out

    def entropy(*indices):
        return -fsum(p*log(p) for p in marginal(*indices).values())

    def transfer(x, y):
        return (5 if x == y else 1)/6

    p, q = marginal(0, 1, 2), marginal(1, 2)
    mu, pi = marginal(0), marginal(1)
    f = {(b, x): sqrt(v/mu[b,]) for (b, x), v in marginal(0, 1).items()}
    r = {(b, y): (2*f[b, y]+f[-b, y])/3 for b, y in f}
    ref = {(b, x, y): mu[b,]*f[b, x]*transfer(x, y)*r[b, y] for b, x, y in p}
    ref0 = {(x, y): sqrt(pi[x,]*pi[y,])*transfer(x, y) for x, y in q}
    last = {(b, y): mu[b,]*v*v for (b, y), v in r.items()}
    for table in (ref, ref0, last):
        check(0 < fsum(table.values()) <= 1+1e-13)
    iy = entropy(0, 1)+entropy(1, 2)-entropy(1)-entropy(0, 1, 2)
    ix = entropy(0, 2)+entropy(1, 2)-entropy(2)-entropy(0, 1, 2)
    check(iy > 0 and ix > 0)
    rhs = divergence(q, ref0)+(iy+ix+divergence(marginal(0, 2), last))/2
    close(divergence(p, ref), rhs)
    cmi = entropy(0, 1)+entropy(0, 2)-entropy(0)-entropy(0, 1, 2)
    e = fsum(v*log(transfer(*k)) for k, v in q.items())
    close(cmi, e+entropy(0, 1)-entropy(0)+divergence(q, ref0)+ix)
    print("SE80 conditional costs %.10f %.10f" % (iy, ix))
    # FC80 with common asymmetric weights. Direct sum versus the purity.
    for t in (0., .02, .4, .95, 1.):
        weights = {-1: t, 1: 1-t}
        w = {(x, y): weights[x]*weights[y]*transfer(x, y)**2 for x, y in q}
        z = fsum(w.values())
        nu = {x: sum(w[x, y] for y in spins)/z for x in spins}
        gram = {(x, y): sum(mu[b,]*f[b, x]*r[b, y] for b in spins)
                /sqrt(pi[x,]*pi[y,]) for x, y in q}
        mean = fsum(w[k]*gram[k]**2 for k in w)/z
        purity = fsum(nu[x]*nu[y]*gram[x, y]**2 for x, y in w)
        check(mean+1e-13 >= purity)
    print("FC80 reflected comparisons", 5)


if __name__ == "__main__":
    resources()
    measured_heat()
    replacement()
    surface()
    resources()
    print("all controls passed")
    print("nice", os.getpriority(os.PRIO_PROCESS, 0), "peak RSS raw",
          resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, file=sys.stderr)
