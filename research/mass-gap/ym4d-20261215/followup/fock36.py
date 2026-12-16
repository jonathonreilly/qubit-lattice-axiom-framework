"""FK36. Compare a Taylor expansion with labeled link contractions over Q."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, prod


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def multiply(left, right):
    out = {}
    for a, u in left.items():
        for b, v in right.items():
            key = tuple(i+j for i, j in zip(a, b))
            out[key] = out.get(key, 0) + u*v
    return {k: v for k, v in out.items() if v}


def taylor(point, slope, count):
    # Re(A conjugate(B)) is the ambient dot product of two quaternions.
    a, b = point
    zero = (0,)*8
    factor = {zero: 1+slope*dot(a, b)}
    for i, u in enumerate(b+a):
        factor[tuple(int(j == i) for j in range(8))] = slope*u
    for i in range(4):
        factor[tuple(int(j % 4 == i) for j in range(8))] = slope
    q = {zero: 1}
    for _ in range(count):
        q = multiply(q, factor)
    return q


def contract(y, x, left, right, count, beta):
    q, r = taylor(y, left, count), taylor(x, right, count)
    full = dropped = 0
    for alpha in q.keys() & r.keys():
        term = q[alpha]*r[alpha]/beta**sum(alpha)
        # Coefficients are derivatives divided by alpha factorial.
        dropped += term
        full += term*prod(factorial(k) for k in alpha)
    return full, dropped


def matchings(count):
    # Each left factor may remain free or choose one unused right partner.
    empty = (-1,)*count
    for partners in product(range(-1, count), repeat=count):
        active = [v for v in partners if v >= 0]
        if len(set(active)) != len(active):
            continue
        for colors in product(range(4), repeat=len(active)):
            l, r = list(empty), list(empty)
            it = iter(colors)
            for i, j in enumerate(partners):
                if j >= 0:
                    l[i] = r[j] = next(it)
            yield l, r, len(active)


def vertex(p, slope, a, b):
    if a < 0 and b < 0:
        return 1+slope*dot(*p)
    if b < 0:
        return slope*p[1][a]
    if a < 0:
        return slope*p[0][b]
    return slope*int(a == b)


def labeled(y, x, left, right, count, beta):
    records = list(matchings(count))
    total = 0
    for (a, c, m), (b, d, n) in product(records, repeat=2):
        factors = (vertex(y, left, i, j) for i, j in zip(a, b))
        value = prod(factors)
        if value:
            value *= prod(vertex(x, right, i, j) for i, j in zip(c, d))
            total += value/beta**(m+n)
    return total


def main():
    x = ((1, 0, 0, 0), (Q(3, 5), Q(4, 5), 0, 0))
    y = ((0, Q(4, 5), Q(3, 5), 0), (Q(1, 2),)*4)
    assert all(dot(p, p) == 1 for p in x+y)
    tested = detected = 0
    for j, beta in [(1, Q(11)), (2, Q(10**7))]:
        for left, right in product((Q(1, 9), Q(-1, 9)), repeat=2):
            full, dropped = contract(y, x, left, right, j, beta)
            assert full == labeled(y, x, left, right, j, beta)
            empty = ((1+left*dot(*y))*(1+right*dot(*x)))**j
            assert Q(1, 2) < full/empty < Q(3, 2)
            if j == 1:
                # One contracted link contributes the opposite link's overlap.
                first = dot(x[0], y[0])+dot(x[1], y[1])
                assert full-empty == left*right*(first/beta+4/beta**2)
            else:
                detected += full != dropped
            tested += 1
    assert detected == 4
    print("Exact two-link comparisons", tested)
    print("Missing matching multiplicities detected", detected)


if __name__ == "__main__":
    main()
