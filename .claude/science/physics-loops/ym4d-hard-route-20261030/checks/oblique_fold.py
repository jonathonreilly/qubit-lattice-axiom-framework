"""Exact checks of two patches of the SU(2) cubical exchange.

Run with python3 checks/oblique_fold.py. This exercises rational Wilson
fields and both arrangements of the links, without evaluating any integrals.
"""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from random import Random


@lru_cache(maxsize=32768)
def multiply(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def inverse(p):
    a, b, c, d = p
    return a, -b, -c, -d


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


basis = [tuple(int(i == j) * s for i in range(4))
         for j in range(4) for s in (1, -1)]
one = basis[0]
labels = list(product((0, 1), basis))


def run(n, r, seed):
    sites = [(r+1, 0, 0, z % n) for z in (-3, 3)]
    beta = Q(5, 2)
    rotation = tuple(Q(x, 25) for x in (23, 8, 4, 4))
    check(multiply(rotation, inverse(rotation)) == one, "rotation norm")
    check(2-2*rotation[0] == 1/beta**2, "chord")

    def step(x, k, sign=1):
        return tuple((a+sign*(j == k)) % n for j, a in enumerate(x))

    def swap(edge):
        x, a = edge
        if max(min(i, n-i) for i in x) > r:
            return edge
        return (x[1], x[0], x[2], x[3]), (1, 0, 2, 3)[a]

    def star(x):
        return {(y, k) for k in range(4) for y in (x, step(x, k, -1))}

    def incident(edge):
        x, a = edge
        return {(y, min(a, b), max(a, b)) for b in range(4) if a != b
                for y in (x, step(x, b, -1))}

    def word(face):
        x, a, b = face
        return (x, a), (step(x, a), b), (step(x, b), a), (x, b)

    rng = Random(seed)

    @lru_cache(maxsize=None)
    def initial(edge):
        if seed == 0:
            return one
        coords = rng.sample(rotation, 4)
        return tuple(rng.choice((-1, 1))*v for v in coords)

    def changed(choices, edge):
        u = initial(edge)
        x, a = edge
        for v, (rotate, h) in zip(sites, choices):
            if rotate and edge == (v, 2):
                u = multiply(rotation, u)
            if v == x:
                u = multiply(h, u)
            if v == step(x, a):
                u = multiply(u, inverse(h))
        return u

    def logs(reflected):
        def read(e):
            return swap(e) if reflected else e

        def faces(x):
            return set().union(*(incident(read(e)) for e in star(x)))

        left, right = map(faces, sites)
        check(left.isdisjoint(right), "shared face")
        words = [tuple(map(read, word(p))) for p in sorted(left | right)]
        for s in sites:
            check(sum((s, 2) in t for t in words) == 6, "link incidence")

        def score(choices):
            vals = {e: changed(choices, e) for t in words for e in t}
            value = 0
            for e, f, g, h in words:
                p = multiply(vals[e], vals[f])
                q = multiply(vals[h], vals[g])
                value += multiply(p, inverse(q))[0] - 1
            return beta*value

        a = {(i, j): score((i, j)) for i in labels for j in labels}
        k = labels[0]
        check(all(a[i, j]+a[k, k] == a[i, k]+a[k, j]
                  for i, j in a), "nonadditive log")
        return [[a[i, k] for i in labels], [a[k, i] for i in labels]]

    def span(xs):
        return max(xs)-min(xs)

    for left, right in zip(logs(False), logs(True)):
        check(span(left) <= 6, "true log weight")
        check(len(set(left)) <= 2, "gauge change")
        diff = [b-a for a, b in zip(left, right)]
        mixed = [diff[8+i]-diff[i] for i in range(8)]
        # The unchanged five faces cancel. The original sixth face
        # contributes a common shift, independent of the gauge choice.
        center = sum(mixed)/8
        check(sum((x-center)**2 for x in mixed) == 2, "quaternion coordinate norm")
        check(span(mixed) >= 1 and span(diff) >= Q(1, 2), "likelihood")
        print(n, r, seed, "true span", span(left), "likelihood span", span(diff))


if __name__ == "__main__":
    for sample in ((22, 7, 0), (22, 7, 1), (25, 8, 2)):
        run(*sample)
