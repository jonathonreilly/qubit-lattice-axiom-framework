"""NS258. Exact incidence enumeration and endpoint checks. Python 3, no packages."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product

D = range(4)


def shift(v, i, step=1):
    return tuple(t + step * (j == i) for j, t in enumerate(v))


def fixed(v):
    return int("0023312112133200"[sum((t % 2) << i for i, t in enumerate(v))])


def residue(e):
    v, i = e
    return (tuple(t % 2 for t in v), i)


def face(v, i, j):
    edges = [(v, i), (shift(v, i), j), (shift(v, j), i), (v, j)]
    live = frozenset((w, d) for w, d in edges if d != fixed(w))
    assert len(live) == 3
    return live


@lru_cache(None)
def triangles(e):
    v, i = e
    return [face(w, i, j) for j in D if i != j for w in (v, shift(v, j, -1))]


@lru_cache(None)
def adj(e):
    live = frozenset.union(*triangles(e)) - {e}
    assert len(live) == 12
    return live


def incidence():
    reps = []
    for v in product(range(2), repeat=4):
        assert fixed(shift(v, fixed(v))) == fixed(v)
        for i, j in combinations(D, 2):
            face(v, i, j)
        reps.extend((v, i) for i in D if i != fixed(v))
    inside, ctr, leaf = Counter(), Counter(), Counter()
    rejected = 0
    for e in reps:
        chosen = []
        for four in combinations(triangles(e), 4):
            star = frozenset.union(*four)
            assert len(star) == 9
            n = sum(len(adj(i) & star) for i in star)
            assert n >= 24
            if n == 24:
                chosen.append(star)
            else:
                rejected += 1
        assert len(chosen) == 1
        for i in chosen[0]:
            inside[residue(i)] += 1
            for j in adj(i) - chosen[0]:
                (ctr if i == e else leaf)[residue(j)] += 1
    assert len(reps) == 48 and rejected == 14 * len(reps)
    for e in reps:
        assert (inside[e], ctr[e], leaf[e]) == (9, 4, 80)
    print("free representatives", len(reps), "rejected stars", rejected)
    print("coverage and two external counts", 9, 4, 80)


def bounds(beta):
    p = beta / 4
    h, H = 1 / (4 * (1 - p*p)), 1 / (4 * (1 - 4*p*p))
    c, C = 20*p*p*h, 20*p*p*H
    assert 4*c*C < 1
    K = (1 + 4*p + 4*(1+p)*c)*H/(1 - 4*c*C)
    J = (1+p)*h + c*K
    # Re-solve (4) at equality for a unit change in each field.
    for source, check in ((0, K), (1, J)):
        D0 = (H*(source == 0) + C*h*(source == 1))/(1-4*c*C)
        d = [h*(i == source)+c*D0 for i in range(1, 5)]
        assert D0 == H*(source == 0) + C*sum(d)
        assert D0 + sum(d) + p*sum(D0+x for x in d) == check
    return beta*(4*K+80*J)/9


if __name__ == "__main__":
    incidence()
    a = bounds(F(9, 25))
    assert F(995, 1000) < a < F(996, 1000)
    assert bounds(F(181, 500)) > 1
    assert 12*F(9, 25)/4 > 1  # single-link row sum
    print("alpha(9/25)", a, "alpha(181/500) > 1")
    # Direct tail domination at an explicit ordinary DP256 seed.
    M = 1_000_000
    exponent = (M//2 - 8)//3
    # .996^250 <= exp(-1) < 1/2.
    assert F(996, 1000)**250 < F(1, 2)
    assert 48*M*(2*M)**3*M**4*32 < 2**(exponent//250)
    print("log heat below 1/32 at M =", M, "and side", 2*M)
