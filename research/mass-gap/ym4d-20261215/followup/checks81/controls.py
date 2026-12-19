"""Round 81. Small finite laws and exact sphere integrals, no simulation."""

from decimal import Decimal, getcontext
from fractions import Fraction as Q
from itertools import product
from math import lcm
import os
import resource
import sys

getcontext().prec = 64


def resources():
    assert sys.flags.optimize == 0
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
        assert os.environ[var] == "1"
    unit = 1 if sys.platform == "darwin" else 1024
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * unit
    assert peak < 1_500_000_000
    return peak


def dec(x):
    return Decimal(x.numerator) / Decimal(x.denominator)


def mv(a, h):
    return [sum(u*v for u, v in zip(row, h, strict=True)) for row in a]


def mm(a, b):
    return [mv(list(zip(*b)), row) for row in a]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def square(a):
    # Use different positive multipliers at the two ends. All sums use
    # counting reference. U and the square root moment use Decimal.
    n = range(len(a))
    pairs = list(product(n, repeat=2))
    count = 0
    unequal = 0
    for l, h in product(product((1, 3, 11), repeat=len(a)), repeat=2):
        q = {(x, y): l[x]*a[x][y]*h[y] for x, y in pairs}
        mass = sum(q.values())
        q = {key: value / mass for key, value in q.items()}
        p = [sum(q[x, y] for y in n) for x in n]
        r = [sum(q[x, y] for x in n) for y in n]
        u2 = {(x, y): q[x, y]**2 / (p[x]*r[y]) for x, y in pairs}
        z = sum(u2.values())
        m = [sum(u2[x, y] for y in n) for x in n]
        v = [sum(u2[x, y] for x in n) for y in n]
        for x in n:
            assert sum(u2[x, y] * (r[y]*m[x]/q[x, y])
                       for y in n) == m[x]
        for y in n:
            assert sum(u2[x, y] * (p[x]*v[y]/q[x, y])
                       for x in n) == v[y]
        unequal += p != r
        for x, y in pairs:
            for t in n:
                # MV81, before the absolute values in (2).
                change = (q[t, y]*p[x])/(q[x, y]*p[t])
                lx = (q[t, y]*m[x])/(q[x, y]*m[t])
                assert change / lx == (m[t]*p[x])/(m[x]*p[t])
                assert change == (q[t, y]/(p[t]*v[y])) / (q[x, y]/(p[x]*v[y]))
        left = sum(dec(u2[x, y]) *
                   dec(q[x, y]**2 / (r[y]*p[x]*m[x]*v[y])).sqrt()
                   for x, y in pairs)
        right = dec(trace(a)) * max(dec(u2[x, y]).sqrt()/dec(a[x][y])
                                    for x, y in pairs)
        assert left <= right + Decimal("1e-58")
        count += 1
    assert unequal and count > unequal
    print("SQ81 and MV81 pairs of multipliers", count, "unequal marginals", unequal)


def ratios(a):
    n = range(len(a))
    powers = [a]
    for _ in range(8):
        powers.append(mm(powers[-1], a))
    count = 0
    for g in product((1, 3, 19, 211), repeat=len(a)):
        for k in range(1, 8):
            den = mv(powers[k-1], g)
            w = [g[x]/den[x] for x in n]
            assert sum(w) <= len(a)
            for m in range(k+2, 10):
                assert sum(powers[m-1][x][x]*w[x] for x in n) <= trace(powers[m-k-1])
                count += 1
    g = (1, 9)
    den = mv([[0, 1], [1, 0]], g)
    swap = sum(Q(g[i], den[i]) for i in range(2))/2
    assert swap > 1
    print("RA81 thermal ratio tests", count, "indefinite swap mean", swap)


def splice():
    # Coordinates (x,b) and (y,c). A lazy refresh on the entire row gives a
    # correlated, reversible, positive transition. Keep all normalizers.
    n = range(2)
    cells = list(product(n, repeat=4))
    mu = [Q(1, 3), Q(2, 3)]
    f = [[Q(3, 5), Q(4, 5)], [Q(4, 5), Q(3, 5)]]
    p = {(x, b): mu[b]*f[b][x]**2 for x, b in product(n, repeat=2)}
    rho = [sum(p[x, b] for b in n) for x in n]
    step = [[Q(4, 5), Q(1, 5)], [Q(1, 5), Q(4, 5)]]
    joint = {(x, b, y, c): p[x, b]*(3*int((x, b) == (y, c))+2*p[y, c])/5
             for x, b, y, c in cells}
    ext = {(b, c): sum(joint[x, b, y, c] for x, y in product(n, repeat=2))
           for b, c in product(n, repeat=2)}
    assert sum(joint.values()) == sum(ext.values()) == 1
    for b in n:
        assert sum(ext[b, c] for c in n) == mu[b]
    h = [[Q(2, 5), Q(1, 10)], [Q(1, 10), Q(2, 5)]]
    trial = {i: h[i[0]][i[2]]*ext[i[1], i[3]] for i in cells}
    scale = lcm(*(x.denominator for x in trial.values()))
    forward = backward = reduced = Q(1)
    negative = 0
    # Use M_* = ext for this test. Test equality of weighted log sums by
    # taking integer powers after clearing the trial denominators.
    for i in cells:
        x, b, y, c = i
        e = int(trial[i]*scale)
        seam = joint[i]/(f[b][x]*step[x][y]*f[c][y]*ext[b, c])
        k = h[x][y]/(Q(1, 2)*step[x][y])
        d0 = Q(1, 2)/f[b][x]**2
        d1 = Q(1, 2)/f[c][y]**2
        w = trial[i]/joint[i]
        assert w*w == (k/seam)**2*d0*d1
        negative += w*w != (k/seam)**2*d0**2
        forward *= (w/d0)**e
        backward *= (w/d1)**e
        reduced *= (k/seam)**e
    assert forward == backward == reduced and reduced > 1 and negative
    print("SP81 stationary cells", len(cells), "one-end substitution failures", negative)

    # EX81. Check the two posterior normalizations after either observation.
    channels = [
        [[Q(7, 8), Q(1, 8)], [Q(1, 8), Q(7, 8)]],
        [[Q(3, 4), Q(0), Q(1, 4)], [Q(0), Q(3, 4), Q(1, 4)]],
    ]
    checks = 0
    for channel in channels:
        for z in range(len(channel[0])):
            weights = [sum(p[x, b]*channel[x][z] for x in n) for b in n]
            post = [w/sum(weights) for w in weights]
            for xp in n if z == 2 else (z,):
                assert sum(weights[b]*((p[xp, b]/rho[xp])/post[b])
                           for b in n) == sum(weights)
                for x in n:
                    assert sum(p[x, b]*(post[b]/(p[x, b]/rho[x])) for b in n) == rho[x]
                checks += 1
    print("EX81 posterior pairs", checks)


def circle(a):
    # Enumerate full closed paths, then compare their actual first arc
    # against the Markov law made out of its measured one-step frequencies.
    n = range(len(a))
    for j in (2, 3, 4):
        arcs = {}
        one = {}
        for path in product(n, repeat=2*j):
            prob = Q(1)
            for i, x in enumerate(path):
                prob *= a[path[i-1]][x]
            for table, key in [(arcs, path[:j+1]), (one, path[:2])]:
                table[key] = table.get(key, Q(0)) + prob
        total = sum(arcs.values())
        pi = [sum(one[x, y] for y in n)/total for x in n]
        pow_j = a
        for _ in range(1, j):
            pow_j = mm(pow_j, a)
        assert sum(one.values()) == total == trace(mm(pow_j, pow_j))
        kd = Decimal(0)
        k1 = Decimal(0)
        missing = Decimal(0)
        for (x, y), h in one.items():
            normalized = dec(h/total)
            k1 += normalized*(normalized/(dec(pi[x]*pi[y]).sqrt()*dec(a[x][y]))).ln()
        for seq, h in arcs.items():
            x, z = seq[0], seq[-1]
            markov = pi[x]
            ref = dec(pi[x]*pi[z]).sqrt()
            for u, v in zip(seq, seq[1:]):
                markov *= one[u, v]/(total*pi[u])
                ref *= dec(a[u][v])
            assert abs(dec(h)/ref-dec(pow_j[z][x])/dec(pi[x]*pi[z]).sqrt()) < Decimal("1e-57")
            kd += dec(h/total)*(dec(h/total)/ref).ln()
            missing += dec(h/total)*dec(h/total/markov).ln()
        assert abs(kd-j*k1-missing) < Decimal("1e-57")
        assert 0 < j*k1 < kd < dec(trace(pow_j)/total).ln()
        print("SP81 circle length", 2*j, "strict Markov remainder", format(missing, ".9g"))


def add(a, b):
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
            for i in range(max(len(a), len(b)))]


def mul(a, b):
    c = [Q(0)]*(len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i+j] += u*v
    return c


def derivative(a):
    return [i*a[i] for i in range(1, len(a))]


def laplace(a):
    return add(mul([1, 0, -1], derivative(derivative(a))), mul([0, -3], derivative(a)))


def haar(a):
    # Even moments of coordinate zero of a unit quaternion.
    m = Q(1)
    out = a[0]
    for k in range(2, len(a), 2):
        m *= Q(k-1, k+2)
        out += m*a[k]
    return out


def scores():
    # A true latent label z has raw amplitude C_z=B*h_z. B is the
    # alternative. Split each half into a nonconstant two-outcome mixture.
    # Evaluate the two sides by Laplacians and squared first derivatives.
    for slope in (Q(1, 4), Q(-2, 3), Q(4, 5)):
        b = [1, slope]
        total = lhs = rhs = Q(0)
        for h in ([1, Q(-1, 3)], [1, Q(2, 5), Q(1, 5)]):
            a = mul(b, h)
            total += haar(mul(a, a))
            for sign in (-1, 1):
                ca = mul(a, [Q(1, 2), Q(sign, 8)])
                cb = mul(b, [Q(1, 2), Q(sign, 7)])
                lhs += haar(mul(mul(a, h), laplace(cb))) - haar(mul(a, laplace(ca)))
            d = mul(b, derivative(h))
            rhs += haar(mul([1, 0, -1], mul(d, d)))
        assert lhs == rhs > 0
        print("SC81 quaternion sphere slope", slope, "squared difference", rhs/total)


if __name__ == "__main__":
    resources()
    # Symmetric stochastic, positive by strict diagonal dominance.
    kernel = [[Q(i, 12) for i in row] for row in ((9, 1, 2), (1, 8, 3), (2, 3, 7))]
    square(kernel)
    ratios(kernel)
    splice()
    circle(kernel)
    scores()
    print("peak resident bytes", resources(), file=sys.stderr)
