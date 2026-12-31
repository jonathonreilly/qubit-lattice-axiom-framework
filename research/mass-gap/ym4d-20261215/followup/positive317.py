"""Exact finite controls for PC317. Run beside critic317.py."""
from fractions import Fraction as Q
from itertools import product

from critic317 import adjoint, contracts, join, matrix, scale, times


def leq_one(a):
    return all(min(row) >= 0 and sum(row) <= 1 for row in a)


def mass(a, mu):
    return sum(t*sum(row) for t, row in zip(mu, a))


def diag(v):
    return matrix(len(v), lambda i, j: v[i] if i == j else 0)


def times3(a, b, c):
    return times(times(a, b), c)


def run():
    negative = False
    for p, weight, t in product((Q(1, 8), Q(1, 2**13)),
                                (0, Q(1, 3), 1), (0, Q(1, 2), 1)):
        mu = [(p if i % 2 else 1-p)/3 for i in range(6)]
        eye = matrix(6, lambda i, j: i == j)
        h = matrix(6, lambda i, j: 3*mu[j] if i//2 == j//2 else 0)
        cycle = matrix(6, lambda i, j: 3*mu[j] if (i//2+1) % 3 == j//2 else 0)
        exact = join(scale(weight, h), scale(1-weight, eye))
        sub = matrix(6, lambda i, j: exact[i][j] *
                     (1-Q((i % 2)*(2+(j % 2)), 3)))
        r = scale(1-p, join(exact, scale(-1, sub)))
        low = scale(1-p, sub)
        e = diag([sum(row) for row in r])
        w = scale(t, cycle)
        assert times(h, w) == times(w, h) == w
        left = join(scale(p, eye), scale(-1, e))
        if min(min(row) for row in left) < 0:
            negative = True
        assert min(min(row) for row in times3(w, left, w)) >= 0
        a = join(low, times(e, w), times(w, r), times3(w, left, w))
        dual = adjoint(a, mu)
        assert leq_one(a) and leq_one(dual) and contracts(a, mu)
        assert 0 <= 1-mass(a, mu) <= 3*p*(1-mass(w, mu))
        if t == 1:
            # Without the p(W^2-W) correction a two-label move has negative mass.
            bad = join(a, scale(-p, times(w, w)), scale(p, w))
            assert min(min(row) for row in bad) < 0
        u = 1-mass(a, mu)
        if u:
            d = [1-sum(row) for row in a]
            c = [1-sum(row) for row in dual]
            a = join(a, matrix(6, lambda i,j: d[i]*mu[j]*c[j]/u))
        assert leq_one(a) and leq_one(adjoint(a, mu))
        assert mass(a, mu) == 1 and contracts(a, mu)
    assert negative


if __name__ == "__main__":
    run()
    print("PC317 compression, row and column bounds, deficit and Markov completion passed")
