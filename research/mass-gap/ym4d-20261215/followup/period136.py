"""UR136. Finite geometry, local mean and null assignment checks. No field data."""

from collections import Counter
from itertools import product
from math import cos, exp, pi, sin, sqrt


def check_order(s):
    # An edge is (a,b,c,axis). Validate every proposed plaquette closure.
    edges = set()
    delayed = []
    incidence = {}

    def shift(site, axis, amount):
        out = list(site)
        out[axis] = (out[axis] + amount) % s
        return tuple(out)

    def face(site, i, j):
        return {site+(i,), site+(j,), shift(site, i, 1)+(j,), shift(site, j, 1)+(i,)}

    for site in product(range(s), repeat=3):
        for i, j in [(0, 1), (0, 2), (1, 2)]:
            f = face(site, i, j)
            for e in f:
                incidence.setdefault(e, []).append(f)

    def close(e):
        assert e not in edges
        assert any(f - edges == {e} for f in incidence[e])
        edges.add(e)

    for a, b, c in product(range(s), repeat=3):
        if a < s-1:
            edges.add((a, b, c, 0))
        if a == 0 and b < s-1:
            edges.add((a, b, c, 1))
        if a == b == 0 and c < s-1:
            edges.add((a, b, c, 2))
    assert len(edges) == s**3 - 1
    edges.update([(s-1, 0, 0, 0), (0, s-1, 0, 1), (0, 0, s-1, 2)])
    for b in range(1, s):
        for c in range(s):
            close((0, b, c, 2))
    for c in range(1, s):
        close((0, s-1, c, 1))
    for a, b, c in product(range(1, s), range(s), range(s)):
        close((a, b, c, 2))
    for a, b, c in product(range(1, s), range(s), range(0, s, 2)):
        close((a, b, c, 1))
    for a, b, c in product(range(1, s), range(s), range(1, s, 2)):
        if a % 2 and a <= s-3:
            delayed.append((a, b, c, 1))
        else:
            close((a, b, c, 1))
    for c in range(1, s):
        close((s-1, 0, c, 0))
    for b, c in product(range(1, s), range(s)):
        close((s-1, b, c, 0))
    assert len(delayed) == (s//2-1)*(s//2)*s
    for e in delayed:
        assert len(incidence[e]) == 4
        assert all(f - edges == {e} for f in incidence[e])
    for e in delayed:
        close(e)
    assert len(edges) == 3*s**3
    return len(delayed)


def check_separator(width, height):
    v = list(product(range(width), range(height)))
    i = v.index((width//2, 0))
    j = v.index((width//2, height-1))
    left = {k for k, (x, y) in enumerate(v)
            if x == 0 or (y in (0, height-1) and x <= width//2)}
    right = {k for k, (x, y) in enumerate(v)
             if x == width-1 or (y in (0, height-1) and x >= width//2)}
    side = [{k for k, (a, b) in enumerate(v) if abs(x-a)+abs(y-b) == 1} for x, y in v]
    corner = [{k for k, (a, b) in enumerate(v) if max(abs(x-a), abs(y-b)) == 1}
              for x, y in v]

    def reaches(start, end, legal, adj):
        reached = start & legal
        frontier = reached
        while frontier and not reached & end:
            frontier = (set().union(*(adj[k] for k in frontier)) & legal) - reached
            reached |= frontier
        return bool(reached & end)

    failures = 0
    all_cells = set(range(len(v)))
    for mask in range(1 << len(v)):
        good = {k for k in all_cells if mask >> k & 1}
        if not reaches({i}, {j}, good, side):
            failures += 1
            assert reaches(left, right, all_cells - good, corner)
    return failures, 1 << len(v)


def mean_gap(beta):
    # Five staples fixed at identity, one displaced. Both radial integrals
    # are in the exact S^3 measure, discretized here only for the check.
    d = sqrt((5 + sqrt(1-1/beta))**2 + 1/beta)
    def radial(step):
        a = b = 0.0
        for i in range(step):
            t = (i+0.5)*min(pi, 14 / sqrt(beta*d)) / step
            weight = exp(-2*beta*d*sin(t/2)**2)*sin(t)**2
            a += cos(t)*weight
            b += weight
        return (2/d)*a/b
    gap = radial(3000)
    assert abs(gap - radial(1500)) < 2e-10 and gap > 0.25
    return gap


def null_control(r, alphabet=4):
    # iid labels G and independent signs H. Disclose the unordered
    # multiset of complete pairs only in this finite control.
    sample = list(product(range(alphabet), (-1, 1)))
    total = (2*alphabet)**r
    signed = Counter()
    first, second, square = 0, 0, 0
    for rows in product(sample, repeat=r):
        tag = rows[0][0]
        same = [h for g, h in rows if g == tag]
        conditional_mean = sum(same) / len(same)
        unmarked_mean = sum(h for g, h in rows) / r
        diff = conditional_mean - unmarked_mean
        signed[tag] += diff
        first += diff**2
        second += (conditional_mean - rows[0][1])**2
        square += (rows[0][1] - unmarked_mean)**2
    assert all(abs(x)/total < 1e-12 for x in signed.values())
    assert abs(square/total - (1-1/r)) < 1e-12
    assert abs((first+second-square)/total) < 1e-12
    assert first > 0
    return first/total, second/total


if __name__ == '__main__':
    for s in [4, 6, 8, 10]:
        print('side, delayed', s, check_order(s))
    for size in [(3, 4), (5, 3)]:
        print('rectangle, separated, total', size, *check_separator(*size))
    for beta in (20, 100, 1000):
        print('beta, local scaled mean gap', beta, round(mean_gap(beta), 9))
    for r in (2, 3, 4):
        print('copies, conditional square, collision residual', r, *null_control(r))
    for bound in ((1-1/sqrt(2))/6, (1-sqrt(1-exp(-pi)))/6):
        print('ST134 obstruction', round(bound, 9))
        assert bound > 1/550
