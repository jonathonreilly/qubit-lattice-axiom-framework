"""Finite controls of BP72 and DR72. Natural logs except in the wire model."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import log
import sys

from wall import budget, entropy


def copies():
    # Hidden spin, a noisy central bit, and a separate noisy two-bit readout.
    # Use the same central and outer marginal channels in four independent draws.
    def kernel(a, b, u):
        return a if b == u else 1

    def readout(odds, hidden):
        return {v: F(kernel(odds, v, hidden), 1+odds) for v in (0, 1)}

    def mutual(table, a, b):
        return entropy(table, a)+entropy(table, b)-entropy(table, a+b)

    n = 0
    for x, y, z in product((1, 2, 9), repeat=3):
        tab = Counter()
        for h in (0, 1):
            a, b, c = [readout(o, h) for o in (x, y, z)]
            outer = {2*i+j: b[i]*c[j] for i, j in product((0, 1), repeat=2)}
            for i, j, k, l in product(a, a, outer, outer):
                tab[h, i, j, k, l] += a[i]*a[j]*outer[k]*outer[l]/2
        assert sum(tab.values()) == 1
        p = mutual(tab, (1,), (2,))
        q = mutual(tab, (3,), (4,))
        r = mutual(tab, (1,), (3,))
        s = mutual(tab, (0,), (1,))
        both = mutual(tab, (1, 2), (3, 4))
        assert 4*r-2*p-q-1e-12 <= both <= 2*s-p+1e-12
        n += 1
    all_equal = {(a,)*5: 1 for a in (0, 1)}
    unit = mutual(all_equal, (1,), (2,))
    assert 4*unit > 2*unit+unit and abs(unit-log(2)) < 1e-13
    print("four-copy bounds", n, "channels and both missing-term controls")


def record(t, x, width):
    return {(i - sign*t, sign) for i in range(x, x+width) for sign in (-1, 1)}


def ballistic():
    w = 12
    u = record(0, 0, w)
    for t in range(1, 4*w):
        assert len(u & record(t, 0, w)) == 2*max(w-t, 0)
    for t in (w, 8*w, 37*w):
        r, l = (record(t, x, w) for x in (t, -t))
        pair = r | l
        p = len(u & record(t, 0, w))
        q = len(pair & (record(0, -t, w) | record(0, t, w)))
        j = len(u & pair)
        assert p == q == 0 and len(u & r) == w and j == 2*w
        assert 4*j > 2*len(u)+p+q
        for n in (2, 4, 9):
            # Staggered shifts by t along the plane, instead of 2t as in DR72.
            row = set().union(*(record(0, i*t, w) for i in range(n)))
            other = set().union(*(record(t, i*t, w) for i in range(n)))
            assert len(row & other) == 2*(n-1)*w
    print("wire model in bits", "budget", len(u), "aligned", p, "outer pair", q,
          "one shift", len(u & r), "two shifts", j, "four-copy inequality fails")


def displaced():
    # All interval endpoints are half-open. The spectator area is one.
    for cube in (2, 3, 4):
        m = cube**3
        b = 2
        d = m*b
        v = cube*b
        grid = set().union(*(record(i*b, -1, b) for i in range(1, m)))
        assert len(grid) == 2*(m-1)*b
        one = record(d//2, -1, b)
        narrow = record(0, -cube, v) | record(d, -cube, v)
        assert one.isdisjoint(narrow)
        for N in (1, 3, 11):
            L = (N+3)*d
            for start in (-L+cube, -cube):
                wide = record(0, start, L) | record(d, start, L)
                assert grid <= wide and one <= wide
            X = record(0, -L, L-v) | record(d, -L, L-v)
            Y = record(-N*d, v, L-v) | record((N+1)*d, v, L-v)
            assert len(grid-X) <= 4*(v+b) and len(grid-Y) <= 4*(v+b)
            assert len(X & Y) >= len(grid)-8*(v+b)
    print("middle strip and displaced grids", 9, "wire comparisons passed")


def bridge():
    # Stationary binary Markov rows. Compute conditional entropy in two ways,
    # with unequal exterior gaps. A process with a hidden second-order constraint
    # shows why the intervening-record hypothesis cannot simply be omitted.
    for gaps in ((1, 1), (4, 1, 1, 4), (5, 2, 3, 1, 6)):
        n = len(gaps)
        law = Counter()
        for row in product((0, 1), repeat=n+1):
            p = F(1, 2)
            for i, g in enumerate(gaps):
                p *= (1+(-1)**(row[i] ^ row[i+1])*F(1, 2)**g)/2
            law[row] = p

        def h(g):
            p = (1+2.**(-g))/2
            return -p*log(p)-(1-p)*log(1-p)

        actual = entropy(law, tuple(range(n+1))) - entropy(law, (0, n))
        assert abs(actual - sum(map(h, gaps)) + h(sum(gaps))) < 1e-12
        assert abs(actual - sum(map(h, gaps))) > 0.5
    xor = {(i, j, i ^ j): 1 for i, j in product((0, 1), repeat=2)}
    cond = entropy(xor, (0, 1, 2))-entropy(xor, (0, 2))
    assert abs(cond) < 1e-12 and abs(cond-log(2)) > 0.6
    print("bridge entropy for 3 partitions, missing end and non-Markov controls rejected")


if __name__ == "__main__":
    budget()
    bridge()
    displaced()
    copies()
    ballistic()
    print("peak bytes", budget(), file=sys.stderr)
