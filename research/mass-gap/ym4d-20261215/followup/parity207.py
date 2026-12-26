"""Finite PA207 controls. Standard library, no Wilson data or simulation."""

from fractions import Fraction as Q
from itertools import product
from math import ceil, exp, log, prod, log1p


def signs(n):
    return product((-1, 1), repeat=n)


def posteriors():
    # Exact finite display of count differences. Product ratio is 9 per excess.
    n = 6
    k = (1, -2, 1, 2, 1, -1)
    odds = [Q(9)**d for d in k]
    m = [(o-1)/(o+1) for o in odds]
    states = list(signs(n))
    weights = {x: prod(o if b == 1 else 1 for o, b in zip(odds, x)) for x in states}
    ze = sum(w for x, w in weights.items() if prod(x) == 1)
    z = sum(weights.values())
    a = 1+prod(m)
    assert 2*ze/z == a
    for i in range(n):
        for j in range(i+1, n):
            def average(f, even=True):
                return sum(w*f(x) for x, w in weights.items()
                           if not even or prod(x) == 1) / (ze if even else z)
            def cov(even):
                return (average(lambda x: x[i]*x[j], even)
                        - average(lambda x: x[i], even)*average(lambda x: x[j], even))
            b = prod(m[t] for t in range(n) if t not in (i, j))
            assert cov(True) == b*(1-m[i]**2)*(1-m[j]**2)/a**2 != 0
            assert cov(False) == 0
            assert a*cov(True)**2 >= b*b*(1-m[i]**2)**2*(1-m[j]**2)**2/8
            assert a*cov(True)**2 != cov(True)**2


def transfer():
    n = 4
    even = [x for x in signs(n) if prod(x) == 1]
    for x in even:
        for y in even:
            # Feature contraction at all eight count types, then the constant.
            exponent = Q(-n)
            for i, j in zip(x, y):
                for component in range(4):
                    for sigma in (-1, 1):
                        l = 1 + Q(sigma * i * (component == 0), 2)
                        h = 1 + Q(sigma * j * (component == 0), 2)
                        exponent += 2*(l*h-1)
            assert exponent == sum(i*j-1 for i, j in zip(x, y))

    # Count all four-step paths at M=1 including the unconstrained reference.
    def z(states):
        t = [[exp(sum(i*j-1 for i, j in zip(x, y))) for x in states] for y in states]
        tt = [[sum(a*b for a, b in zip(row, col)) for col in t] for row in t]
        return sum(a*a for row in tt for a in row)
    ze = z(even)
    assert ze > len(even)
    assert ze/len(even) < (1+exp(-2))**(3*n)
    assert ze/z(list(signs(n))) >= 1/16


def poisson(t):
    # Independent evaluation of conditional moments under the mixture and tilt.
    def table(mean):
        p = [exp(-mean)]
        for i in range(1, 100):
            p.append(p[-1]*mean/i)
        assert abs(sum(p)-1) < 1e-13
        return p

    p9, p1, p3 = [table(t*a) for a in (9, 1, 3)]
    first = second = tilt1 = tilt3 = equal = 0.
    for i in range(100):
        for j in range(100):
            p, q = p9[i]*p1[j], p1[i]*p9[j]
            if p+q:
                # Variance = 4pq/(p+q)^2 with a stable order of evaluation.
                var = 4*(p/(p+q))*(q/(p+q))
                first += (p+q)*var/2
                second += (p+q)*var**2/2
            sech = 2/(3.**(i-j)+3.**(j-i))
            weight = exp(-4*t)*p3[i]*p3[j]
            tilt1 += weight*sech
            tilt3 += weight*sech**3
            if i == j:
                equal += weight
    assert abs(first-tilt1) < 1e-13
    assert abs(second-tilt3) < 1e-13
    assert second >= equal >= first/3
    assert exp(-10*t) <= first <= exp(-4*t)
    return first


if __name__ == '__main__':
    posteriors()
    transfer()
    for t in (.03, .4, 1., 2.):
        g, g1 = poisson(t), poisson(t+.1)
        assert g >= g1 >= exp(-1)*g
    n = 400
    long_pairs = sum(n for j in range(n) if n/3 <= min(j, n-j) <= n/2)
    assert long_pairs > n*n/4
    # The same block pairs stay far in the interleaved construction.
    m = ceil(12*log(n))
    for b in (4, 12, 100):
        side = b*n*m
        for j in range(n):
            d = min(j, n-j)
            if n/3 <= d <= n/2:
                assert d*b*m-(m-1) >= side/4
        assert (b-1)*n*log1p(exp(-2*m)) <= log(2)
    print('PA207: transfer, parity posterior, erased constraint and Poisson tilt passed')
