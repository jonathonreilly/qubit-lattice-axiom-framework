"""Exact finite controls for the cube and the two distant projections."""
from collections import Counter
from fractions import Fraction as Q
from math import prod
from itertools import combinations, product


def shift(x, i, sign=1):
    return tuple(y + sign * (j == i) for j, y in enumerate(x))


def face(x, i, j):
    return {(x, i): 1, (shift(x, i), j): 1,
            (shift(x, j), i): -1, (x, j): -1}


def incident(edge):
    x, i = edge
    return {(y, min(i, j), max(i, j))
            for j in range(4) if j != i for y in (x, shift(x, j, -1))}


def cube():
    faces = [face(shift((0, 0, 0, 0), k, t), i, j)
             for i, j in combinations(range(3), 2)
             for k in [3 - i - j] for t in range(2)]
    edges = set().union(*faces)
    assert len(edges) == 12
    all_faces = set().union(*(incident(e) for e in edges))
    counts = Counter(len(edges.intersection(face(*p))) for p in all_faces)
    assert counts == {1: 48, 4: 6}
    for x, i in edges:
        extra = (shift(x, 3), i)
        paired = [e for e in edges if incident(extra) & incident(e)]
        assert paired == [(x, i)]
    signs = set()
    for values in product((-1, 1), repeat=12):
        field = dict(zip(sorted(edges), values))
        signs.add(tuple(prod(field[e] for e in f) for f in faces))
    assert len(signs) == 32 and all(s.count(-1) % 2 == 0 for s in signs)
    shapes = Counter()
    for p, q in combinations(range(6), 2):
        a, b = faces[p], faces[q]
        common = a.keys() & b.keys()
        orient = 1
        if common:
            e, = common
            orient = a[e] * b[e]
        r = {e: a.get(e, 0) + orient * b.get(e, 0) for e in edges}
        size = sum(x*x for x in r.values())
        curls = [sum(t*r[e] for e, t in f.items()) for f in faces]
        shape = (size, tuple(sorted(map(abs, curls))))
        shapes[shape] += 1
        max_form = max(4*size + sum(t*x*x for t, x in zip(s, curls))
                       for s in signs if s[p] == s[q] == -1)
        assert max_form == (-8 if common else 0)
        # On either unit direction of the isometric plane with a=3/5,
        # the mixed map has transverse column norm one.
        mixed_sqr = Q(3, 5)**2 + Q(4, 5)**2
        delta = (-Q(2, 6) + 6*Q(1, 36))*mixed_sqr
        assert (max_form + delta)/(size + Q(1, 36)) <= -Q(6, 361)
        if not common:
            assert max_form + (Q(2, 6) + 6*Q(1, 36))*mixed_sqr > 0
    assert shapes == {(8, (0, 0, 0, 0, 4, 4)): 3,
                      (10, (0, 0, 1, 1, 5, 5)): 12}
    print("cube", dict(shapes), "even sign patterns", len(signs))


def wilson_sheets():
    lengths = (7, 4, 4, 4)
    k = 3
    count = Counter()
    for x in product(*(range(t) for t in lengths)):
        for i, j in combinations(range(4), 2):
            edges = [(tuple(u % t for u, t in zip(y, lengths)), e)
                     for y, e in face(x, i, j)]
            sign = prod(-1 if e == 1 and y[1] == 0 and 1 <= y[0] <= k
                        else 1 for y, e in edges)
            assert (sign == -1) == ((i, j) == (0, 1)
                                    and x[1] == 0 and x[0] in (0, k))
            if sign == -1:
                count.update(edges)
    assert max(count.values()) == 1
    print("negative Wilson faces", sum(count.values())//4)


def projections():
    # Interacting chain. At fixed middle spin, endpoints are independent.
    states = list(product((-1, 1), repeat=3))
    weight = {(x, y, z): (3 + x*y)*(4 + 2*y*z) for x, y, z in states}

    def avg(v):
        return Q(sum(weight[s]*v[s] for s in states), sum(weight.values()))

    def mul(*vectors):
        return {s: prod(v[s] for v in vectors) for s in states}

    def h(i, v):
        out = {}
        for s in states:
            u = s[:i] + (-s[i],) + s[i+1:]
            out[s] = Q(weight[u], weight[u]+weight[s]) * (v[s] - v[u])
        return out

    f = {(x, y, z): x + z + x*z + x*y - y*z for x, y, z in states}
    a = {(x, y, z): Q(2+x+y, 4) for x, y, z in states}
    b = {(x, y, z): Q(2+z-y, 4) for x, y, z in states}
    left, right = mul(a, h(0, f)), mul(b, h(2, f))
    mixed = h(0, h(2, f))
    target = avg(mul(a, b, mixed, mixed))
    assert target > 0 and target == avg(mul(h(0, left), h(2, right)))
    assert target != avg(mul(left, right))
    print("distant projections", target, "without recentering", avg(mul(left, right)))


if __name__ == "__main__":
    cube()
    wilson_sheets()
    projections()
