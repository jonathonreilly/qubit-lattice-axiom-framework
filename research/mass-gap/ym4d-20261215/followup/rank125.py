"""Exact rational controls for RK125, plus a rare-level scale check."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, log1p


def rank(matrix):
    a = [row[:] for row in matrix]
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[i], a[r] = a[r], a[i]
        for i in range(r+1, len(a)):
            v = a[i][j]/a[r][j]
            a[i] = [x-v*y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def norm(a):
    return sum(abs(x) for row in a for x in row)


def error(p, a):
    return sum(abs(x-y) for u, v in zip(p, a) for x, y in zip(u, v))


def sharp():
    for n in range(2, 9):
        p = [[Q(i == j, n) for j in range(n)] for i in range(n)]
        for k in range(n+1):
            f = [[x if i < k else Q(0) for x in v] for i, v in enumerate(p)]
            assert rank(f) == k and 1-error(p, f) == Q(k, n)
        # Averaging mutually orthogonal conditional rank-one tables costs n.
        assert rank(p) == n and error(p, p) < 1-Q(1, n)
        # A zero TV allowance would be invalid.
        # Move one diagonal atom onto an already occupied one: the best
        # support is now n-1 while the pair moved by 1/n in TV.
        v = [row[:] for row in p]
        v[0][0], v[1][1] = Q(0), Q(2, n)
        assert rank(v) == n-1 and error(p, v)/2 == Q(1, n)


def truncate():
    h, r, t = 2, 3, 4
    L = 2*(h+r)
    rows = list(product((0, 1), repeat=2))
    slab = list(product(rows, repeat=2))
    a, b = Q(24, 25), Q(93, 100)
    q = Q(1, 11)
    pi = {x: (q if x[0] else 1-q)*Q(1, 2) for x in rows}

    def k(j, x, y, cut=False):
        s = a**j * (Q(x[0] == y[0])/(q if x[0] else 1-q)-1)
        u = b**j * (2*(x[1] == y[1])-1)
        return 1+s+u if cut else (1+s)*(1+u)

    def z(j):
        return (1+a**j)*(1+b**j)

    nu = {(x, X): pi[x]*pi[X]*k(h, x, X) for x, X in slab}
    def table(cut):
        return [[nu[x, X]*nu[y, Y]*k(r, x, y, cut)*k(r, X, Y, cut)/z(L)
                 for y, Y in slab] for x, X in slab]

    P, F = table(False), table(True)
    assert norm(P) == 1 and rank(P) == 16
    assert any(x < 0 for row in F for x in row)
    assert rank(F) == 9 and 3 <= z(t)/b**t
    assert 1-error(P, F) <= rank(F)/z(L)
    assert error(P, F)**2 <= 4*z(t)**2*b**(2*r-t)/z(L)**2
    def project(A):
        return [[sum(A[i][j] for i in range(4*x, 4*x+4)
                     for j in range(4*y, 4*y+4)) for y in range(4)]
                for x in range(4)]

    B = project(F)
    assert rank(B) <= rank(F)
    assert error(project(P), B) <= error(P, F)


def rare():
    for S in (32, 64, 1024):
        tau = 4*log(S)
        x = exp(-tau/S**2)
        p = S**-10
        # Closing both arcs makes a rare stationary state common.
        assert (p+(1-p)*x)/(1+x) > .49 and p < 1.e-12
        assert S*log1p(x) > .68*S
        assert S*log1p(exp(-tau)) <= 1.00001/S**3


if __name__ == '__main__':
    sharp()
    truncate()
    rare()
    print('RK125 sharp diagonal, signed truncation, projection and rare controls passed')
