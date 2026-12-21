"""DF138. Exact two-resolution queue test, independent of the DS138 runner."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod


A = range(4)
edges = ((0, 1), (1, 2), (2, 3))


def snap(i):
    return 2*(i//2)


def face(k, x, y):
    return Q(80+(k+1)*(x+1)*(y+1))


def live(k, x, y):
    # The last face has a first-stage rejection term.
    return face(k, x, y)-(1+(x-y)**2 if k == 2 else 0)


def split(args, g, s):
    """Dyadic lower envelope on the live arguments. Return conditional masses."""
    assert 0 < s(*args) <= g(*args)
    yield 0, (), s(*args)/g(*args)
    cells = tuple(x//2 for x in args)
    coarse = list(product(*[(2*q, 2*q+1) for q in cells]))
    lower = min(g(*z)-s(*z) for z in coarse)
    upper = g(*args)-s(*args)
    assert 0 <= lower <= upper
    if lower:
        yield 1, cells, lower/g(*args)
    if upper > lower:
        yield 2, args, (upper-lower)/g(*args)


def enumerate_queue(x, queue, done, active, log, mass):
    remaining = queue-done
    if not remaining:
        description = tuple((j, x[j]//2) for j in sorted(done))
        yield (description, log), mass
        return
    e = min(remaining)
    incident = [k for k in sorted(active) if e in edges[k]]

    def visit(i, pending, current, events, weight):
        if i == len(incident):
            yield from enumerate_queue(x, pending, done | {e}, current, events, weight)
            return
        k = incident[i]
        args = [j for j in edges[k] if j not in done]

        def g(*values):
            v = dict(zip(args, values))
            return live(k, *(v.get(j, snap(x[j])) for j in edges[k]))

        def s(*values):
            v = dict(zip(args, values))
            v[e] = snap(x[e])
            return live(k, *(v.get(j, snap(x[j])) for j in edges[k]))/2

        # Earlier factors of 1/2 cancel in the conditional ratios and infimum ratios.
        for n, cells, prob in split(tuple(x[j] for j in args), g, s):
            entry = (e, k, n, cells)
            yield from visit(i+1, pending.union(args) if n else pending,
                             current-{k} if n else current,
                             events+(entry,), weight*prob)

    yield from visit(0, queue, active, log, mass)


def outer_rank_one(m):
    row = {x: sum(m[x, y] for y in A) for x in A}
    col = {y: sum(m[x, y] for x in A) for y in A}
    total = sum(row.values())
    return all(m[x, y]*total == row[x]*col[y] for x in A for y in A)


def group():
    return defaultdict(Q)


def queue_test():
    refined, coarsened, naive = (defaultdict(group) for _ in range(3))
    raw = group()
    saw_growth = saw_rejection = False
    for x in product(A, repeat=4):
        ends = x[0], x[3]
        weight = prod(face(k, x[i], x[j]) for k, (i, j) in enumerate(edges))
        raw[ends] += weight
        naive[x[1]//2][ends] += weight
        recovered = Q(0)
        for n, cells, prob in split(x[2:], lambda i, j: face(2, i, j),
                                  lambda i, j: live(2, i, j)):
            first = ((-1, 2, n, cells),)
            saw_rejection |= n != 0
            queue = {1, 2, 3} if n else {1}
            active = {0, 1} if n else {0, 1, 2}
            for (description, log), mass in enumerate_queue(
                    x, queue, set(), active, first, weight*prob):
                recovered += mass
                saw_growth |= not n and len(description) == 4
                refined[description, log][ends] += mass
                reduced = tuple((e, k, level) for e, k, level, _ in log)
                coarsened[description, reduced][ends] += mass
        assert recovered == weight
    assert saw_growth and saw_rejection
    assert all(outer_rank_one(table) for table in refined.values())
    assert any(not outer_rank_one(table) for table in naive.values())
    assert any(not outer_rank_one(table) for table in coarsened.values())
    for pair, expected in raw.items():
        assert sum(m[pair] for m in refined.values()) == expected
    return len(refined)


def end_test():
    """Only the far argument enters the final dyadic level."""
    blocks = defaultdict(group)
    raw = group()
    for x, y in product(A, repeat=2):
        g = lambda z: Q(13+(1+x)*(z+1))
        raw[x, y] = g(y)
        for n, cells, prob in split((y,), g, lambda z: Q(11)):
            blocks[n, cells][x, y] += prob*g(y)
    assert all(outer_rank_one(m) for m in blocks.values())
    assert all(sum(m[p] for m in blocks.values()) == w for p, w in raw.items())
    assert not outer_rank_one(raw)


def rare_test():
    # Two very long rare codewords are replaced by the same overflow symbol.
    def costs(marginal):
        tri, chisq = Q(0), Q(0)
        for x, y in product(range(len(marginal)), repeat=2):
            h = marginal[x]*marginal[y]
            f = (h+(marginal[x] if x == y else 0))/2
            assert f > 0
            tri += (f-h)**2/(2*(f+h))
            chisq += (f-h)**2/h
        return tri, chisq

    for exponent in (1000, 1024, 2048):
        eps = Q(1, 2**exponent)
        mean_length = 1-eps+exponent*eps
        assert 400*mean_length <= exponent-1
        full, chi = costs([1-eps, eps/2, eps/2])
        trimmed, smaller = costs([1-eps, eps])
        assert trimmed <= full <= eps
        assert chi-smaller == smaller == Q(1, 4) > 2*eps


if __name__ == "__main__":
    assert (1-Q(1, 11)-Q(1, 200))**2 > Q(4, 5)
    assert 6*(Q(1, 500)+Q(1, 1000)) < Q(1, 48)
    count = queue_test()
    end_test()
    rare_test()
    print("DF138 exact queue records", count)
    print("Recovered every raw configuration. Caught naive rounding, missing dyadic cells and a rare squared-likelihood tail.")
