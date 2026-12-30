"""Rational finite controls for RB301. Use Python 3 with assertions enabled."""
from fractions import Fraction as Q
from itertools import product


def check(p, K, f, g):
    n = len(f)
    pairs = list(product(range(n), repeat=2))
    assert sum(p) == 1 and all(sum(row) == 1 for row in K)
    assert all(K[i][j] >= 0 and K[i][j]*p[i] == K[j][i]*p[j] for i, j in pairs)
    assert sum(x*y for x, y in zip(p, f)) == 0
    v = sum(x*y*y for x, y in zip(p, f))
    pred = [sum(x*y for x, y in zip(row, f)) for row in K]
    r = sum(x*y*z for x, y, z in zip(p, f, pred))/v
    delta = 1 - sum(x*y*y for x, y in zip(p, pred))/v
    w = mean = D = L = change = disagreement = absolute = Q(0)
    for i, j in pairs:
        A = f[i]-f[j]
        w0 = p[i]*p[j]*A*A/(2*v)
        w += w0
        absolute += p[i]*p[j]*abs(A)
        m = Q(0)
        for k, l in pairs:
            B = f[k]-f[l]
            den = A*A + B*B
            c = Q(2*A*B, den) if den else Q(0)
            mass = K[i][k]*K[j][l]
            assert -1 <= c <= 1
            m += mass*c
            L += w0*mass*(1-c*c)
            if den:
                change += p[i]*p[j]*mass*(A*A-B*B)**2/(4*den*v)
        mean += w0*m
        D += w0*(1-m*m)
        disagreement += w0*2*((1+m)/2)*((1-m)/2)
    assert w == 1 and mean == r and D == 2*disagreement
    assert L == change and g/3 <= L <= min(D, 2*(1-r))
    assert delta/2 <= D <= 1-r*r <= 2*delta
    assert 3*absolute**2 <= 4*v
    return L, D, delta


def rare(p, r):
    pi = [1-p, p]
    K = [[(1-r)*pi[j]+r*(i == j) for j in range(2)] for i in range(2)]
    L, D, loss = check(pi, K, [-p, 1-p], 1-r)
    assert D == loss == 1-r*r
    if 0 < r < 1:
        assert D > L  # private randomization with one shared future is different


def hidden(p, refresh):
    pi = [1-p, p/2, p/2]
    r = Q(3, 4)
    a = (1+r)/2
    K0 = [[1, 0, 0], [0, a, 1-a], [0, 1-a, a]]
    K = [[(1-refresh)*x+refresh*y for x, y in zip(row, pi)] for row in K0]
    L, D, loss = check(pi, K, [0, 1, -1], refresh)
    if refresh == p:
        assert L <= 3*p < loss/2 and D-L > Q(1, 10)
    elif refresh == 1:
        assert D-L <= 2*p and loss == 1
    check(pi, K, [-p, 1-p, 1-p], refresh)
    check(pi, K, [-p, 2-p, -p], refresh)


if __name__ == "__main__":
    assert __debug__
    for p in (Q(1, 2), Q(1, 103), Q(1, 10**24)):
        for r in (Q(0), Q(7, 8), 1-Q(1, 10**19), Q(1)):
            rare(p, r)
        if p < Q(1, 100):
            hidden(p, p)
            hidden(p, Q(1))
    print("RB301 reversal, conditioning, amplitude, atoms and hidden classes passed")
