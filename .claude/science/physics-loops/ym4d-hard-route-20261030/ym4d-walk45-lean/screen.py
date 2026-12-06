"""Exact fraction screen that chose the direct certificate. This is design evidence."""
from fractions import Fraction as Q
from generate import graph, key
import numpy as np

SPATIAL_SIZES = (11, 13, 17, 19, 23, 25, 27, 29, 31, 35, 37, 39, 41, 45, 47,
                 49, 51, 53, 55, 57, 59, 61, 63, 67, 71, 73, 79, 89, 101, 127, 151)


def returns(q, bits, depth, rules):
    bins = 1 << bits
    reverse = np.empty((192, q, bins), dtype=np.int32)
    indices = np.arange(bins)
    for a, (rev, shift, u, su, v, sv) in enumerate(rules):
        source_cells = (np.arange(q) - shift) % q
        tags = np.array([
            key(32*((int(j)+su)%q)+u, bits) ^ key(32*((int(j)+sv)%q)+v, bits)
            for j in source_cells])
        reverse[rev] = (a*q + source_cells[:, None])*bins + (tags[:, None] ^ indices)
    results = []
    for root in (0, 4):
        values = np.zeros_like(reverse, dtype=np.uint64)
        values[root, 0, 0] = 1
        row = []
        for n in range(1, depth+1):
            before = values.ravel()[reverse].reshape(32, 6, q, bins)
            values = (before.sum(axis=1)[:, None] - before).reshape(192, q, bins)
            if n % 2 == 0:
                row.append((int(values[root, 0, 0]), int(values[root, 0].max())))
        results.append(row)
    return results


def node(rows, column):
    return [0] + [4*a[column] + 2*b[column] for a, b in zip(*rows)]


def collision(counts, r):
    return 6*5**r + 16*sum((r-i)*5**(r-i-1)*counts[i] for i in range(2, r))


def test(ordinary, zeros, peaks, r, x):
    rho, kappa = Q(154, 225), Q(7153, 2250)
    w = 25*x*x
    tail = (1+w+w*w)/(1-(1-3*(1-rho)/625)*w**3)
    ds, dz = collision(ordinary, 12), collision(zeros, r)
    u = 2*(sum(ordinary[i]*x**(2*i) for i in range(2, 12)) + ds*x**24*tail) - 48*x**6
    z = 2*(sum(zeros[i]*x**(2*i) for i in range(2, r)) + dz*x**(2*r)*tail)
    h = 4*(x**4 + sum(peaks[i]*x**(2*i) for i in range(4, r)) + dz*x**(2*r)*tail)
    if 2*u >= 1:
        return None
    p = z + u*h/(1-2*u)
    c = Q(1 + int((p+x**14)*10**7), 10**7)
    length = kappa*c
    margin = x*(1-length+length**2/2-length**3/6) - Q(38,195)
    return margin, x, c


def main():
    rules = graph()[3]
    ordinary = node(returns(257, 0, 22, rules), 0)
    passing = []
    for bits in (7, 8, 9):
        for q in SPATIAL_SIZES:
            if q*(1 << bits) > 26000:
                continue
            rows = returns(q, bits, 20, rules)
            zeros, peaks = node(rows, 0), node(rows, 1)
            for r in (8, 9, 10, 11):
                trials = (test(ordinary, zeros, peaks, r, Q(j,10000)) for j in range(1974,1991))
                margin, x, c = max(t for t in trials if t is not None)
                lower = (margin*10**9).__floor__()
                print(q, bits, r, lower, x, c)
                if margin > 0:
                    passing.append((q*(1<<bits)*(2*r-1), q, bits, r, x, c))
    print("Lowest number of stored coefficients per arc:", min(passing))


if __name__ == "__main__":
    main()
