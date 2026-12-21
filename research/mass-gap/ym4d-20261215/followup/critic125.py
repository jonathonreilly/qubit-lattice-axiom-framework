"""Finite algebra checks for CR125. No Wilson integrals or empirical inputs."""

from fractions import Fraction as Q
from itertools import product
from math import exp, expm1, log, sqrt


def reset(a, b, lag, r):
    return (1 + a*b*r**lag)/2


def delay_test():
    # A centered sign on a reversible two-state chain.
    m, n, r = 32, 7, Q(31, 32)
    buffer = m // 8
    signs = (-1, 1)

    def corr(lag):
        return sum(Q(a*b, 2)*reset(a, b, lag, r)
                   for a, b in product(signs, repeat=2))

    direct = sum(corr(4*m + 2*buffer + i+j) - corr(8*m + 2*buffer + i+j)
                 for i, j in product(range(n), repeat=2)) / (n*n)
    smooth = sum(r**i for i in range(n)) / n
    factor = r**(m//4)*smooth**2*(r**(4*m)-r**(8*m))
    assert factor == direct
    assert direct != smooth**2*(r**(4*m)-r**(8*m))
    assert direct != r**(m//4)*sum(r**(2*i) for i in range(n))/n * (
        r**(4*m)-r**(8*m))

    # Spatial smoothing, computed once from pairs and once from distances.
    norm2 = sum(corr(abs(i-j)) for i, j in product(range(n), repeat=2))/n**2
    distances = [sum(Q((a-b)**2, 2)*reset(a, b, j, r)
                     for a, b in product(signs, repeat=2)) for j in range(n)]
    loss = sum((n-j)*distances[j] for j in range(1, n))/n**2
    assert 1 - norm2 == loss > 0
    for j in range((n+1)//2, n):
        k = (2*m+j-1)//j
        assert corr(k*j) < Q(1, 2)
        assert 1 <= 2-2*corr(k*j) <= k*k*distances[j]
    return float(direct), float(loss)


def roots():
    # Illustration of the two different upper roots, independent of calibration.
    xi, delta = 0.2, 1/16

    def old(x):
        return exp(-4*x) * -expm1(-4*x)

    def full(x):
        return old(x)*exp(-x/4)*(-expm1(-xi*x)/(xi*x))**2

    def root(f):
        left, right = log(2)/4, 8.
        assert f(left) > delta > f(right)
        for _ in range(60):
            mid = (left+right)/2
            if f(mid) > delta:
                left = mid
            else:
                right = mid
        return (left+right)/2

    star, smoothed = root(old), root(full)
    assert 0 < smoothed < star
    assert abs(star + log((1-sqrt(1-4*delta))/2)/4) < 1e-12
    assert abs(full(smoothed)-delta) < 1e-12
    return star, smoothed


def weight_test():
    # Uniform reference row. The extension changes the first sign's density.
    # The past reports its noisy value and the second sign, hiding the third.
    states = list(product((-1, 1), repeat=3))
    letters = list(product((-1, 1), repeat=2))
    ell = {x: Q(4+3*x[0], 5) for x in states}
    channel = {(x, a): Q(2+x[0]*a[0], 4) * (a[1] == x[1])
               for x in states for a in letters}
    joint = {(x, a): ell[x]**2*channel[x, a]/8
             for x in states for a in letters}
    law = {a: sum(joint[x, a] for x in states) for a in letters}
    assert sum(law.values()) == 1
    by_projection = []
    by_columns = []
    for j in range(3):
        # Condition phi_j/l on the report in the true extension.
        v = {a: sum(joint[x, a]*x[j]/ell[x] for x in states)/law[a]
             for a in letters}
        by_projection.append(sum(law[a]*v[a]**2 for a in letters))
        # Trace using normalized indicator columns of T.
        c = {a: sum(x[j]*ell[x]*channel[x, a] for x in states)/8
             for a in letters}
        by_columns.append(sum(c[a]**2/law[a] for a in letters))
    assert by_projection == by_columns
    assert by_projection[2] == 0
    assert all(0 < h < 1 for h in by_projection[:2])
    assert sum(by_projection) < 3
    wrong = [sum(sum(joint[x, a]*x[j] for x in states)**2 / law[a]
                 for a in letters) for j in range(3)]
    assert wrong != by_projection
    return tuple(map(str, by_projection))


if __name__ == '__main__':
    print('delayed difference and spatial loss', delay_test())
    print('illustrative upper roots', roots())
    print('projected weights', weight_test())
