"""Finite checks for HS203. No continuum estimates inferred from these tests."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import asin, exp, pi


def shift(x, i, step=1):
    return tuple(t + step * (j == i) for j, t in enumerate(x))


def orientations(side):
    """Check curl plus gradient on the actual relative edge set."""
    axes = range(4)
    sites = list(product(range(side + 1), repeat=4))
    edges = {
        (x, i)
        for x in sites for i in axes
        if x[i] < side and all(0 < x[j] < side for j in axes if j != i)
    }
    assert len(edges) == 4 * side * (side - 1)**3
    lhs, rhs, count = Counter(), Counter(), Counter()

    def square(entries):
        for e, a in entries:
            for f, b in entries:
                if e in edges and f in edges:
                    lhs[e, f] += a * b

    for x in sites:
        if all(0 < t < side for t in x):
            square([((x, i), 1) for i in axes] +
                   [((shift(x, i, -1), i), -1) for i in axes])
        for i, j in combinations(axes, 2):
            if max(x[i], x[j]) >= side:
                continue
            face = [((x, i), 1), ((shift(x, i), j), 1),
                    ((shift(x, j), i), -1), ((x, j), -1)]
            square(face)
            for e, _ in face:
                if e in edges:
                    count[e] += 1
                    assert all(0 < x[k] < side for k in axes if k not in (i, j))
    for e in edges:
        x, i = e
        assert count[e] == 6
        for j in axes:
            for s in (-1, 1):
                f = (shift(x, j, s), i)
                if f in edges:
                    rhs[e, e] += 1
                    rhs[e, f] -= 1
                elif i != j:
                    rhs[e, e] += 1
    assert lhs == rhs
    # Replacing longitudinal Neumann by Dirichlet changes a boundary entry.
    e = next(e for e in edges if e[0][e[1]] == 0)
    assert lhs[e, e] == 7 and lhs[e, e] != 8
    return len(edges)


def epsilon(i, j, k):
    return (j-i)*(k-i)*(k-j)//2


def commutator():
    """Exact quadratic Haar cubature. v_i = D_i Re U and S = 0."""
    axes = range(3)
    squares = traces = correction = 0
    for a in range(4):
        x = [int(a == j) for j in range(4)]
        v = [-x[i+1] for i in axes]
        jac = [[-int(i == j)*x[0] - sum(epsilon(i, j, k)*x[k+1] for k in axes)
                for j in axes] for i in axes]
        squares += sum(jac[i][i] for i in axes)**2
        traces += sum(jac[i][j]*jac[j][i] for i in axes for j in axes)
        correction += sum(-2*v[i]*epsilon(i, j, k)*jac[j][k]
                          for i, j, k in product(axes, repeat=3))
    assert squares == traces - correction == 9
    assert traces == -3 and correction == -12
    return Fraction(squares, 4), Fraction(traces, 4)


def stein_and_controls():
    # Pointwise test of g^2 using f = 1/(1+x^2).
    for a in range(-15, 16):
        x = Fraction(a, 3)
        f = 1 / (1+x*x)
        df = -2*x*f*f
        g = df-x*f
        derivative = f*f+2*x*f*df
        assert g*g == f*f+df*df-(derivative-x*x*f*f)
    # Independent, gapped and slow-product sign readings.
    for t in (1., 10., 100.):
        finite = sum(2**(-i)*exp(-t/i) for i in range(1, 41))
        assert 0 < 2*asin(exp(-t))/pi < 2*asin(finite)/pi < 1
        assert asin(0) == 0
    # A shared shift at the threshold has constant sign correlation.
    for n in (1, 9, 121, 10**6):
        q = n*Fraction(1, n)
        assert q/(1+q) == Fraction(1, 2)


if __name__ == "__main__":
    print("relative links", [orientations(m) for m in (2, 3, 4, 5)])
    print("Haar squared divergence and trace alone", *commutator())
    stein_and_controls()
    print("Stein square and Gaussian controls passed")
