"""HT252 finite controls. These finite identities do not test a continuum limit."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def generator(poly, n, axis):
    # Degree n monomials x^p y^(n-p). Only coefficients of i^0 and i^1 occur.
    real, imag = poly
    out = [[0]*(n+1), [0]*(n+1)]
    for p in range(n+1):
        for a, scalar in enumerate((real[p], imag[p])):
            if axis == 0:
                out[1-a][p] += (1-2*a)*(2*p-n)*scalar
            elif axis == 1:
                if p < n:
                    out[a][p+1] += (n-p)*scalar
                if p:
                    out[a][p-1] -= p*scalar
            else:
                if p < n:
                    out[1-a][p+1] += (1-2*a)*(n-p)*scalar
                if p:
                    out[1-a][p-1] += (1-2*a)*p*scalar
    return out


def casimir(d):
    traces = Counter()
    for p in range(d):
        start = [[int(i == p) for i in range(d)], [0]*d]
        total = [[0]*d for _ in range(2)]
        for a, b in product(range(3), repeat=2):
            q = generator(generator(start, d-1, a), d-1, b)
            traces[a, b] -= q[0][p]
            if a == b:
                for part, i in product(range(2), range(d)):
                    total[part][i] -= q[part][i]
        assert total == [[(d*d-1)*x for x in r] for r in start]
    for a, b in product(range(3), repeat=2):
        assert 3*traces[a, b] == d*(d*d-1)*int(a == b)


def weights(d):
    return list(range(1-d, d, 2))


def fusion(a, b):
    # Multiply weight polynomials and remove irreducibles by highest power.
    raw = Counter(i+j for i in weights(a) for j in weights(b))
    terms = []
    while raw:
        d = max(raw)+1
        terms.append(d)
        raw.subtract(weights(d))
        assert all(t >= 0 for t in raw.values())
        raw = +raw
    assert sum(terms) == a*b
    assert terms == list(range(a+b-1, abs(a-b), -2))
    return terms


def joint():
    # Three centered readings give a nonzero joint moment, since chi_2^2
    # contains chi_3. Compare forward conditioning with conditioning at center.
    for a, b, c in product(range(1, 8), repeat=3):
        left, right = Q(2, 3), Q(3, 5)
        val = sum(left**(j*j-1) * right**(c*c-1) * (1 in fusion(j, a))
                  for j in fusion(b, c))
        ref = (left**(a*a-1) * right**(c*c-1)
               * sum(1 in fusion(j, b) for j in fusion(a, c)))
        assert val == ref
        if (a, b, c) == (2, 3, 2):
            assert val > 0
            assert val != (left*right)**8


def tilt_moments(j, field):
    # Power series for the moments of exp(H u)(1-u^2)^(j-1/2)
    # divided by its H=0 integral, to degree 80. Coefficient-wise IBP below
    # avoids any numerical evaluation of the Bessel ratio.
    raw = [Q(1), Q(0)]
    for n in range(2, 86):
        raw.append(raw[n-2]*Q(n-1, 2*j+n))
    power = Q(1)
    old = Q(0)
    for k in range(81):
        if k:
            power *= Q(field, k)
        now = (2*j+1)*raw[k+1]*power
        assert now == field*old
        old = (raw[k]-raw[k+2])*power


def tails():
    for beta, gap in product((8, 36, 128), (1, 7, 128)):
        k2 = max(Q(1), Q(beta, gap))
        for d in range(2, 512):
            loss = gap*min(Q(d*d, beta), Q(d))
            if d*d >= k2:
                assert loss**2 * k2 >= d*d
    # A merely linear frequency exponent misses the square-root scale.
    assert Q(16, 256) < 1 and Q(16**2, 256) == 1


if __name__ == '__main__':
    for dimension in (1, 2, 3, 4, 7, 16, 35):
        casimir(dimension)
        tilt_moments(dimension, 7)
    joint()
    tails()
    print('HT252 Lie generators, fusion, joint moments, score identity and Fourier scales passed')
