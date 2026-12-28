"""Exact finite controls for CW251. No Wilson sampling. Python 3 stdlib."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, pi

states = range(2)
I = ((1, 0), (0, 1))
O = ((0, 0), (0, 0))


def by(fun):
    return tuple(tuple(fun(i, j) for j in states) for i in states)


def mul(a, b):
    return by(lambda i, j: sum(a[i][l] * b[l][j] for l in states))


def add(a, b):
    return by(lambda i, j: a[i][j] + b[i][j])


def power(a, n):
    result = I
    for _ in range(n):
        result = mul(result, a)
    return result


def tr(a):
    return a[0][0] + a[1][1]


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def chain(p, r):
    return by(lambda i, j: r * (i == j) + (1-r) * (p, 1-p)[j])


def labels_and_restrictions():
    # True rows in the 3-site window emit labels through a noisy posterior.
    b, k, R = 8, 4, 1
    d = b // 2 - R
    p, r, noise = F(1, 1001), F(99999, 100000), F(1, 10**22)
    mu = (p, 1-p)
    P = chain(p, r)
    event = by(lambda x, u: noise if x != u else 1-noise)
    words = list(product(states, repeat=3))
    groups = sorted(set(min(u, u[::-1]) for u in words))
    paths = {}
    for u in words:
        def marked(i, j, center):
            return sum(P[i][x] * P[x][center] * P[center][y] * P[y][j]
                       * event[x][u[0]] * event[center][u[1]] * event[y][u[2]]
                       for x, y in product(states, repeat=2))
        halves = [by(lambda i, j: marked(i, j, x)) for x in states]
        total = add(*halves)
        for half in halves:
            ratios = [half[i][j]/total[i][j] for i, j in product(states, repeat=2)]
            assert max(ratios) <= 4 * min(ratios)
        paths[u] = mul(mul(power(P, d-1), total), power(P, d-1))
    # All reversal-invariant events, including events with indefinite kernel.
    full = power(P, b)
    B = tr(power(P, 2*b))
    Z = tr(power(P, b*k))
    best = F(0)
    found_indefinite = False
    for bits in product(states, repeat=len(groups)):
        keep = dict(zip(groups, bits))
        w = [O, O]
        for u in words:
            a = keep[min(u, u[::-1])]
            w[a] = add(w[a], paths[u])
        assert add(*w) == full
        for W in w:
            assert mu[0] * W[0][1] == mu[1] * W[1][0]
            mass = sum(mu[i] * sum(W[i]) for i in states)
            cap = r**(2*d) + (1-r**(2*d)) * mass
            shifted = by(lambda i, j: cap * (i == j) - W[i][j])
            assert det(shifted) >= 0 and tr(shifted) >= 0
            assert tr(power(W, 2)) <= B
            found_indefinite |= det(W) < 0
        best = max(best, min(tr(power(W, k)) for W in w)/Z)
    assert found_indefinite
    lower = r**(2*d) * (r**(2*R) - 68 * (R+1) * (1-r))
    assert 0 < lower**k / B <= best <= B*((1+r**(2*d))/2)**(k-2)
    assert best > F(49, 100)
    # Replacing a common trajectory by independent stationary windows fails.
    assert best > F(1, 2)**k
    return float(best)**(1/k)


def observed_bits():
    b, k = 6, 4
    for p, r in product([F(1, 2), F(1, 10**8)], [F(0), F(3, 4), F(99999, 100000), F(1)]):
        P = chain(p, r)
        # Directly enumerate the cyclic weights, using no Perron ends.
        stride = power(P, b)
        total = F(0)
        same = [F(0), F(0)]
        for row in product(states, repeat=k):
            val = F(1)
            for j in range(k):
                val *= stride[row[j-1]][row[j]]
            total += val
            if len(set(row)) == 1:
                same[row[0]] += val
        assert total == 1+r**(b*k)
        assert min(same) == (p+(1-p)*r**b)**k
        if p == F(1, 2) and r == 1:
            assert min(same)/total != 1  # missing cyclic denominator
        if p == F(1, 2) and 0 < r < 1:
            assert min(same) > r**(b*k)  # incorrect nodal equality
        if p < F(1, 10**6) and r == F(99999, 100000):
            assert min(same)/total > F(49, 100) > p
    # On every finite wait a tiny, nonzero slow weight eventually dominates.
    eps, r, a = F(1, 10**16), F(99999, 100000), F(1, 2)
    def corr(t):
        return eps*r**t + (1-eps)*a**t
    assert corr(b)/corr(0) < F(1, 40)
    assert corr(200+b)/corr(200) > F(99, 100)


def dispersion():
    # The lightest exact sign suffices for the lower, all bits for the upper.
    for L in (128, 1024):
        slow = exp(-2*pi/L)
        fast = exp(-1-2*pi/L)
        assert (1+slow)/2 > .97 and (1+fast)/2 < .685
        assert log(2) < 1  # bounded static heat cost


if __name__ == "__main__":
    observed_bits()
    dispersion()
    print("CW251 finite controls, noisy-window root", labels_and_restrictions())
