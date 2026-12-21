"""Two preliminary updates at the Wilson replica joins, in eighths."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
import os
import resource
import sys


def budget():
    assert __debug__ and sys.platform == "darwin"
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[var] == "1"
    nice = os.getpriority(os.PRIO_PROCESS, 0)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert nice > 0 and 0 < rss < 1_000_000_000
    return nice, rss


def exact():
    p = 1/(4+F(7, 5)**2/6)
    assert p/(6+F(7, 5)**2/8)/4 > F(1, 128)
    d = F(7, 44)
    assert F(1, 16)+d*d+d/5 < 2*(p-F(1, 6))
    # Check the coefficient in the divergence and the integrated ODE.
    for s, r in product((F(-1), F(-1, 2), F(1, 5), F(1)), (F(1, 4), F(7, 5))):
        assert (r*(1-s*s)-5*s) == (r-s*4-r*s*s)-s
        assert (-2*r*s-5)/(5-2*r)+1 <= 0
    assert (1-F(7, 20)**2)/12800 > F(1, 16000)
    z = 1+F(8, 10**7)
    assert (1-F(1, 16000))*z*z+64*(z-1) < 1
    assert (1-F(1, 16000))*z*z+100*(z-1) > 1
    print("chord, tilt, refresh and contraction margins, oversized degree detected")


def join(phase, remote, p):
    n, b, cap = 4, 8, 4
    right = cap+phase+1
    def move(z, axis, k=1):
        x, y, w = z
        return x+k*(axis == 0), (y+k*(axis == 1)) % b, (w+k*(axis == 2)) % b

    def exchange(t, z, a, sheet, change):
        if t == 0:
            return sheet ^ (2*z[0]+(a == 0) <= phase+change)
        return sheet ^ (remote and t == n//2)

    def edge(t, z, a, sheet, change=None):
        if change is not None:
            sheet = exchange(t, z, a, sheet, change)
        return (t, z, a, sheet)

    terms = defaultdict(Counter)
    def record(face, weight):
        assert len(set(face)) == 4
        if weight:
            for i in face:
                terms[i][face] += weight

    for t, x, y, w, sheet in product(range(n), range(-cap, right+1), range(b),
                                      range(b), range(2)):
        z = x, y, w
        tp = (t+1) % n
        for a, c in combinations(range(3), 2):
            if a == 0 and x == right:
                continue
            sides = ((z, a), (move(z, a), c), (move(z, c), a), (z, c))
            record(tuple(edge(t, v, j, sheet) for v, j in sides), 4)
            for change, mass in enumerate((4-p, p)):
                record(tuple(edge(tp, v, j, sheet, change) for v, j in sides), mass)
        for a in range(3):
            if a == 0 and x == right:
                continue
            for change, mass in enumerate((4-p, p)):
                record((edge(t, z, a, sheet), edge(t, move(z, a), 3, sheet),
                        edge(tp, z, a, sheet, change), edge(t, z, 3, sheet)), 2*mass)

    degree = fail = 0
    def test(center, leaf):
        common = [weight for face, weight in terms[center].items() if leaf in face]
        return len(common) == 1 and common[0] >= 4

    for i, table in terms.items():
        t, z, a, sheet = i
        degree = max(degree, len({e for f in table for e in f})-1)
        assert sum(table.values()) <= 48
        change = int(p > 2)
        tp = (t+1) % n
        if a == 3:
            first = edge(tp, z, 1, sheet, change)
            second = edge(tp, move(z, 1, -1), 1, sheet, change)
        else:
            first = edge(tp, z, a, sheet, change)
            second = edge((t-1) % n, z, a, exchange(t, z, a, sheet, change))
            if tp == 0 and p != 2:
                fail += not test(i, edge(tp, z, a, sheet, 1-change))
        assert first != second and test(i, first) and test(i, second)
        assert not any(second in f for f in terms[first])
    assert degree <= 64
    if p != 2:
        assert fail > 0
    budget()
    return len(terms), degree, fail


if __name__ == "__main__":
    budget()
    exact()
    rows = [join(*params) for params in product((0, 1), (False, True), range(5))]
    print(len(rows), "cap geometries and interpolations at n=4 b=8 cap=4")
    print(sum(row[0] for row in rows), "link centers, greatest degree", max(r[1] for r in rows))
    print(sum(row[2] for row in rows), "low-weight choices rejected")
    print("nice, peak RSS bytes", budget(), file=sys.stderr)
