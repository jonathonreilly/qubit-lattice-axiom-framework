"""Finite diagnostics for defects138.md.  Run with python3 defects138.py.

Exact arithmetic throughout. The sign test compares an arbitrary folded
weight against the sum over its live interaction subsets. No continuum
claim and no sampling of large Wilson tori.
"""
from fractions import Fraction as Q
from itertools import product
from math import prod


def test_fold():
    # Three local signs plus a fourth face constrained to the same patch.
    # Two arbitrary one-copy weights on each support give a global even
    # product. The four-way term tests a genuine hyperedge.
    supports = [(0, 1), (1, 2), (2, 3), (0, 1, 2, 3)]
    signs = list(product((-1, 1), repeat=4))

    def single(z):
        return Q(5 + sum(z) + (1 if len(z) == 4 and z[0] == z[2] else 0), 5)

    def weight(z, edge):
        v = tuple(z[i] for i in edge)
        return single(v) * single(tuple(-x for x in v))

    floors = [min(weight(z, e) for z in signs) for e in supports]
    assert all(f > 0 for f in floors)
    total = corr = connected = 0
    for mask in product((0, 1), repeat=len(supports)):
        edges = [(1, 3)] + [e for e, bit in zip(supports, mask) if bit]
        pool = {0}
        for _ in range(4):
            for e in edges:
                if pool.intersection(e):
                    pool.update(e)
        value = current = 0
        for z in signs:
            if z[1] != z[3]:
                continue
            w = prod(weight(z, e)-f if bit else f
                     for e, f, bit in zip(supports, floors, mask))
            assert w >= 0
            value += w
            current += z[0]*z[2]*w
        if 2 in pool:
            connected += value
        else:
            assert current == 0
        total += value
        corr += current
    brute = {z: prod(weight(z, e) for e in supports)
             for z in signs if z[1] == z[3]}
    assert sum(brute.values()) == total
    assert sum(z[0]*z[2]*w for z, w in brute.items()) == corr
    assert 0 < abs(corr) <= connected < total
    # Dropping the opposite copy breaks the component symmetry already
    # for an isolated biased bit.
    assert single((1,)) != single((-1,))
    print("fold correlation and connection", corr/total, connected/total)


def test_prefix():
    # Full joint mass of coarse record, X, two Y coordinates.
    pts = list(product(range(2), repeat=4))
    raw = {(b, x, y, u): 1+7*(b == x)+5*(b == y)+3*(u == x == y)
           for b, x, y, u in pts}
    law = {t: Q(w, sum(raw.values())) for t, w in raw.items()}

    def mass(b=None, x=None, y=None, u=None):
        return sum(w for t, w in law.items()
                   if all(i is None or i == j
                          for i, j in zip((b, x, y, u), t)))

    eps = sum(abs(w-mass(b, x)*mass(b, None, y, u)/mass(b))
              for (b, x, y, u), w in law.items())/2
    error = 0
    for x, y in product(range(2), repeat=2):
        actual = mass(None, x, y, 1)
        via = sum(mass(b, x, y)*mass(b, None, y, 1)/mass(b, None, y)
                  for b in range(2))
        error += abs(actual-via)
    assert 0 < error <= 2*eps
    for p in [Q(1, 2), Q(1, 10**9)]:
        bit = (1-p, p)
        tv = sum(abs((bit[i] if i == j else 0)-bit[i]*bit[j])
                 for i, j in product(range(2), repeat=2))/2
        assert tv == 2*p*(1-p)
    print("joint TV and averaged last forecast TV", eps, error)


def test_nonabelian_tree():
    # A 3-root graph with two tree edges and one chord. Enumerate all
    # assignments of the quaternion subgroup Q8 of SU(2).
    group = (-4, -3, -2, -1, 1, 2, 3, 4)

    def mul(a, b):
        i, j = abs(a), abs(b)
        sign = 1 if a*b > 0 else -1
        if i == 1 or j == 1:
            return sign*i*j
        if i == j:
            return -sign
        return sign*(9-i-j)*(1 if (i, j) in [(2, 3), (3, 4), (4, 2)] else -1)

    def inv(a):
        return a if abs(a) == 1 else -a

    counts = {}
    wrong = 0
    for a, b, c in product(group, repeat=3):
        # Chord 0->2 parallel to path a then b.
        chord = mul(c, inv(mul(a, b)))
        assert mul(chord, mul(a, b)) == c
        assert mul(a, inv(a)) == 1 and mul(mul(a, b), inv(mul(a, b))) == 1
        counts[a, b, chord] = counts.get((a, b, chord), 0)+1
        wrong += mul(c, inv(mul(b, a))) != chord
    assert len(counts) == 512 and set(counts.values()) == {1}
    assert wrong > 0
    print("tree bijection and reversed-order errors", len(counts), wrong)


if __name__ == "__main__":
    test_fold()
    test_prefix()
    test_nonabelian_tree()


def test_relative_loss():
    # Leading minors after deleting the last endpoint. The off-diagonal
    # cofactor is 15**n. Compute the extremal polynomial separately.
    d0, d1 = 1, 17
    a = Q(1, 16)
    z = (1+a)/(1-a)
    t0, t1 = Q(1), z
    for n in range(1, 151):
        assert Q(15**n, d1) == 1/t1 == Q(2*15**n, 25**n + 9**n)
        d0, d1 = d1, 34*d1-225*d0
        t0, t1 = t1, 2*z*t1-t0
    print("Gaussian corner equalities", n)


if __name__ == "__main__":
    test_relative_loss()
