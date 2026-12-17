"""ER45. Exact finite controls for dependence, late prediction, and rank."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def cutoffs(rule, d=5):
    states = tuple(product((-1, 1), repeat=d))
    avg = lambda f: sum(f.values()) / len(states)

    def residual(f, i):
        return {x: (f[x]-f[x[:i]+(-x[i],)+x[i+1:]]) / 2 for x in states}

    def norm(f):
        return avg({x: f[x]**2 for x in states})

    b = [{x: Q(rule(x, i)) for x in states} for i in range(d)]
    fs = [residual(h, i) for i, h in enumerate(b)]  # opposite common sign
    p = min(h[x]-g[x] for h, g in zip(b, fs) for x in states)
    assert p > 0
    total = {x: sum(g[x] for g in fs) for x in states}
    for x in states:
        if sum(h[x] > 0 for h in b) < d*p/2:
            assert -total[x] >= d*p/2
    diag = sum(map(norm, fs))
    cross = 0
    for i, j in product(range(d), repeat=2):
        if i != j:
            cost = norm(residual(fs[i], j))
            assert cost <= norm(residual(b[i], j))
            cross += cost
    assert norm(total) <= diag + cross
    return norm(total), diag, cross


def late():
    # Scalar Gaussian prior variance v. Direct posterior precision,
    # compared to the integral of its squared resolvent by a rational primitive.
    for beta, v in product((2, 7, 64), (Q(1, 7), Q(3), Q(83))):
        a, b = Q(beta, 2), Q(beta)
        mmse = lambda t: 1 / (1/v + t)
        primitive = lambda t: v*v*t/(1+v*t)
        cost = primitive(b) - primitive(a)
        assert cost == mmse(a) - mmse(b)
        assert 0 < cost <= mmse(a) <= 1/a
    assert mmse(a) > 1/b  # the terminal noise budget cannot bound initial error


def rank():
    # Rank one K = (3/8) 11^T on 4r dimensions. Every central trace is
    # large, but the first deletion annihilates the whole matrix.
    r = 12
    d = 4*r
    entry = Q(3, 8)
    assert 4*entry == Q(3, 2)
    assert d*d*entry**2 == (d*entry)**2
    # Compress with I - 11^T/d, retaining d-1 orthogonal contrasts.
    assert all(sum((int(i == j) - Q(1, d))*entry for j in range(d)) == 0
               for i in range(d))
    # Same diagonal, completely different cost for the Frobenius bound.
    # On the diagonal model all d modes must be discarded.
    frob2 = d*entry**2
    assert frob2 < (Q(r, 2))**2 <= d*frob2
    # A noncommuting rank-eight coordinate projection of a 9x9 matrix
    # with diagonal 0.38 and off-diagonal 0.14, via exact row differences.
    a, b = Q(38, 100), Q(14, 100)
    top, tail = a+8*b, a-b
    assert 8*a >= 3 and tail < Q(1, 4)
    assert 8*a - 8*Q(1, 4) <= top
    assert top**2 + 8*tail**2 == 9*a**2 + 72*b**2


if __name__ == "__main__":
    assert cutoffs(lambda x, i: x[i] > 0) == (Q(5, 4), Q(5, 4), 0)
    assert cutoffs(lambda x, i: prod(x) > 0) == (Q(25, 4), Q(5, 4), 5)
    mix = cutoffs(lambda x, i: Q(5 + 2*x[i] + x[i]*x[i-1] + x[i-1], 10))
    assert mix[2] > 0
    print("Centered block controls, asymmetric costs", *mix)
    late()
    rank()
    print("Late prediction, rank concentration and noncommuting projection OK")
