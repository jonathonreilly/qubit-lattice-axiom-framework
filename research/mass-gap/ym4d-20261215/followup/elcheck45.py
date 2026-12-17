"""EC45. Exact controls for the block argument, no Wilson simulation."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def inner(x, y):
    return sum(a*b for a, b in zip(x, y))


def projection():
    # Real parts after multiplying on the right by 1, i, j, k.
    axis = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    x = (Q(1, 2), Q(-1, 2), Q(1, 2), Q(1, 2))
    y = (0, Q(3, 5), 0, Q(4, 5))
    real = lambda q, r: 2*q[0]*r[0] - inner(q, r)
    f = [real(x, r)+real(y, r) for r in axis]
    assert inner(f, f) == 2+2*inner(x, y)
    assert inner(f[:1], f[:1]) < inner(f, f)
    assert 2-Q(1, 4)-4*36*Q(1, 10000) > Q(3, 2)

    # All 4 spatial faces through a given x-link, with canonical
    # unoriented link identifiers even on the smallest even torus.
    for n in (4, 6, 8):
        o, end = (0, 0, 0), (1, 0, 0)
        edges = []
        for j, d in product((1, 2), (-1, 1)):
            side = tuple((d if k == j else 0) % n for k in range(3))
            corner = (1, *side[1:])
            path = (end, corner, side, o)
            edges.extend(tuple(sorted(uv)) for uv in zip(path, path[1:]))
        assert len(set(edges+[(o, end)])) == 13

    # Pair kernel on signs, with an arbitrary common one-site potential.
    # Integer a>=1 means exp(2*(beta-t))=a. A negative residual
    # coupling invalidates the step at equal potential.
    def dot_mean(a, weights):
        mass = {(i, j): weights[i]*weights[j]*(a if i == j else 1)
                for i, j in product((-1, 1), repeat=2)}
        return Q(sum(i*j*m for (i, j), m in mass.items()), sum(mass.values()))
    for a, w in product((1, 2, 17, 101), (1, 3, 8)):
        assert dot_mean(a, {-1: w, 1: 1}) >= 0
    assert dot_mean(Q(1, 2), {-1: 1, 1: 1}) < 0
    print("Four paths, neutral projection and residual sign control OK")


def block_check(k, rule):
    states = tuple(product((-1, 1), repeat=k))

    def flip(x, i):
        return x[:i]+(-x[i],)+x[i+1:]

    def residual(f, i):
        return {x: (f[x]-f[flip(x, i)])/2 for x in states}

    def dot(f, g):
        return sum(f[x]*g[x] for x in states)/len(states)

    fs = []
    for i in range(k):
        b = {x: Q(rule(x, i)) for x in states}
        f = {x: 1-2*b[x]/(b[x]+b[flip(x, i)]) for x in states}
        assert residual(f, i) == f
        fs.append(f)
    total = {x: sum(f[x] for f in fs) for x in states}
    diag = sum(dot(f, f) for f in fs)
    correction = 0
    for i in range(k):
        for j in range(i):
            a, b = residual(fs[i], j), residual(fs[j], i)
            assert dot(fs[i], fs[j]) == dot(a, b)
            correction += dot(a, a)+dot(b, b)
    assert dot(total, total) <= diag+correction
    return dot(total, total), correction


if __name__ == "__main__":
    projection()
    k = 6
    assert block_check(k, lambda x, i: x[i] > 0) == (k, 0)
    assert block_check(k, lambda x, i: prod(x) > 0) == (k*k, k*(k-1))
    result = block_check(k, lambda x, i: 8+x[i]*(2+x[(i+1) % k])+x[i-1])
    assert result[1] > 0
    print("Independent, shared parity and weighted block controls OK", *result)
