"""Check the root boundary and visit factorials of equations (1) to (3).

One computation truncates the formal series. The other enumerates walks
on the six-regular tree, represented by reduced words in six involutions.
All output is aggregate rational data.
"""

from collections import Counter
from fractions import Fraction as Q
from math import factorial


DEPTH = 6
ONE = {(0, 0): Q(1)}


def multiply(p, q):
    out = Counter()
    for (n, j), a in p.items():
        for (m, k), b in q.items():
            if n+m <= DEPTH:
                out[n+m, j+k] += a*b
    return out


def transform(weight, kind):
    # Monomials are indexed by the powers of z and the radial coordinate.
    out = Counter(ONE) if kind == 'cavity' else Counter()
    for (n, j), c in weight.items():
        for a in range(1 if kind == 'cavity' else 0, DEPTH//2+1):
            degree = n + 2*a + (kind == 'spine')
            if degree > DEPTH:
                break
            if kind == 'cavity':
                out[degree, a] += c/(factorial(a)*factorial(a-1)*(j+a)*(j+a+1))
            elif kind == 'spine':
                out[degree, a] += 5*c/(factorial(a)**2*(j+a+1)*(j+a+2))
            else:
                out[degree, a] += c/(factorial(a)**2*(j+a+1))
    return out


def series_counts():
    f = ONE
    while True:
        f2 = multiply(f, f)
        f4 = multiply(f2, f2)
        f5 = multiply(f, f4)
        new = transform(f5, 'cavity')
        if f == new:
            break
        f = new
    total = Counter()
    for (n, j), c in multiply(f5, f).items():
        total[n] += c/(j+1)
    g = transform(f5, 'endpoint')
    for _ in range(DEPTH):
        for (n, j), c in multiply(f5, g).items():
            if n < DEPTH:
                total[n+1] += 6*c/((j+1)*(j+2))
        g = transform(multiply(f4, g), 'spine')
    return [total[n] for n in range(DEPTH+1)]


def walk_counts():
    by_denom = [Counter() for _ in range(DEPTH+1)]
    visits = Counter()

    def visit(vertex, depth, denom):
        by_denom[depth][denom] += 1
        if depth == DEPTH:
            return
        next_denom = denom*(visits[vertex]+2)
        visits[vertex] += 1
        for j in range(1, 7):
            other = vertex//7 if vertex % 7 == j else 7*vertex+j
            visit(other, depth+1, next_denom)
        visits[vertex] -= 1

    visit(0, 0, 1)
    return [sum(Q(k, d) for d, k in row.items()) for row in by_denom]


if __name__ == '__main__':
    series = series_counts()
    assert series == walk_counts()
    assert series[:5] == [1, 3, 9, Q(51, 2), Q(289, 4)]
    print('Root length coefficients through six, series and direct tree count:', *series)
