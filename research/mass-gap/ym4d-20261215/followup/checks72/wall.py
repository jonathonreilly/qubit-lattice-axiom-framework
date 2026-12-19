"""Finite tests of DW72 and ZP72. Only the transport test uses SU(2)."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import fsum, log
import os
import resource
import sys


def budget():
    if not __debug__:
        raise RuntimeError("Assertions are required")
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[key] == "1"
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    assert peak < 2_000_000_000
    return peak


def marginal(table, cols):
    out = Counter()
    for row, weight in table.items():
        out[tuple(row[i] for i in cols)] += weight
    return out


def entropy(table, cols):
    vals = marginal(table, cols)
    mass = sum(vals.values())
    return -fsum(float(p/mass)*log(float(p/mass)) for p in vals.values() if p)


def info(table, i, j, given=()):
    def h(indices):
        return entropy(table, indices + given)
    return h((i,)) + h((j,)) - h((i, j)) - h(())


def zhang_yeung(table):
    def ic(i, j, k):
        return info(table, i, j, (k,))
    return (2*ic(0, 1, 2) + ic(0, 2, 1) + ic(1, 2, 0) + ic(0, 1, 3)
            + info(table, 2, 3) - info(table, 0, 1))


def diagonal():
    # Exact square law with free sides and edge weight 3 for equal spins.
    # Ordered coordinates are (t,x). The diagonal is t=x.
    grid = list(product(range(4), repeat=2))
    edges = [(i, j) for i, (t, x) in enumerate(grid)
             for j, (u, y) in enumerate(grid) if i < j and abs(t-u)+abs(x-y) == 1]
    h = [grid.index((i, i)) for i in range(4)]
    loc = [(0, 2), (1, 2), (3, 2), (2, 1)]
    a, b, c, d = (grid.index(v) for v in loc)
    rc, rd = (grid.index((x, t)) for t, x in loc[2:])
    joint, cond = Counter(), {}
    for row in product((0, 1), repeat=16):
        weight = 3**sum(row[i] == row[j] for i, j in edges)
        joint[tuple(row[i] for i in (a, b, c, d, rd))] += weight
        key = tuple(row[i] for i in h)
        cond.setdefault(key, Counter())[row[a], row[b], row[rc], row[rd]] += weight
    # Use three draws from one side given the separator.
    # The fourth coordinate in loc lies above t=x, so rd is on the lower side.
    triple = Counter()
    for law in cond.values():
        den = sum(law.values())**2
        for xy, p in marginal(law, (0, 1)).items():
            for z, q in marginal(law, (2,)).items():
                for v, r in marginal(law, (3,)).items():
                    triple[xy + z + v] += Fraction(p*q*r, den)
    for indices in ((0, 1, 2), (0, 1, 3)):
        assert marginal(triple, indices) == marginal(joint, indices)
    assert marginal(triple, (2, 3)) == marginal(joint, (2, 4))
    assert marginal(triple, (2, 3)) != marginal(joint, (2, 3))
    slack = zhang_yeung(triple)
    assert slack >= -1e-12
    print("4x4 spin law", sum(joint.values()), "three marginals exact",
          "wrong pairing rejected", "ZY slack %.9f" % slack)


def copies():
    # An observed bit transmitted twice through independent flip channels.
    table = {(a, b, h): (3 if a == h else 1)*(3 if b == h else 1)
             for a, b, h in product((0, 1), repeat=3)}
    f, c = info(table, 0, 2), info(table, 0, 1)
    assert abs(2*f - c - entropy(table, (2,)) + entropy(table, (0, 1, 2))
               - entropy(table, (0, 1))) < 1e-12
    assert c + entropy(table, (2,)) > 2*f > c + f
    equal = {(0,)*4: 1, (1,)*4: 1}
    assert abs(zhang_yeung(equal)) < 1e-12
    assert zhang_yeung(equal)-info(equal, 2, 3) < -0.69
    print("third copy f %.9f c %.9f" % (f, c), "reduced budget and missing CD rejected")


def walls(n):
    # Two fair rows. Each second-row bit but the last is a noisy copy of
    # the next first-row bit. Equal-position pairs carry no internal signal.
    table = {row: 3**sum(row[i+1] == row[n+i] for i in range(n-1))
             for row in product((0, 1), repeat=2*n)}
    x, y = tuple(range(n)), tuple(range(n, 2*n))
    full = entropy(table, x+y)
    total = sum(entropy(table, (i, n+i)) for i in x)-full
    gain = entropy(table, x)+entropy(table, y)-full-sum(info(table, i, n+i) for i in x)
    one = log(2)+0.75*log(0.75)+0.25*log(0.25)
    assert abs(total-gain) < 1e-12 and abs(total-(n-1)*one) < 1e-12
    assert total > 0 and abs(total-n*one) > 0.1
    print("wall count", n-1, "total %.9f" % total, "reversed sign and extra wall rejected")


def transports():
    # Unit quaternions, with scalar followed by the three vector coordinates.
    def inv(p):
        return (p[0], -p[1], -p[2], -p[3])

    def mul(p, q):
        a, b, c, d = p
        e, f, g, h = q
        return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
                a*g+c*e+d*f-b*h, a*h+d*e+b*g-c*f)

    group = [tuple(sign*int(i == k) for i in range(4))
             for sign, k in product((-1, 1), range(4))]
    wrong = 0
    for a, b, c, d in product(group, repeat=4):
        # a,b run clockwise from one middle vertex. c,d complete the loop.
        loop = mul(mul(mul(a, b), c), d)[0]
        plus, minus = mul(a, b), mul(inv(d), inv(c))
        gaussian = sum((u+v)**2 for u, v in zip(plus, minus))/2 - 2
        assert gaussian == loop-1
        wrong += sum(u*v for u, v in zip(plus, mul(inv(c), inv(d)))) != loop
    assert wrong > 0
    print("SU(2) diagonal Gaussian 4096 loops", wrong, "wrong-order mismatches")


def positions():
    count = 0
    for w in (9, 20, 31):
        for b in (4*w, 9*w+1, 17*w):
            seen = set()
            for j in range(b//(2*w)):
                level = b + j*w
                for x in range(1, w):
                    assert 0 < x+level and b < x+level < 2*b
                    assert x+level < level+w
                    pos = (x+level, (level+w)-level)
                    assert pos[1] == w and b < pos[0] < b+b//2 and pos not in seen
                    seen.add(pos)
                    count += 1
    print("reflected positions", count, "coplanar and disjoint")


if __name__ == "__main__":
    budget()
    copies()
    transports()
    walls(5)
    diagonal()
    positions()
    print("finite controls passed")
    print("peak bytes", budget(), file=sys.stderr)
