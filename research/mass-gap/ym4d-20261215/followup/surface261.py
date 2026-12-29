"""JS261 finite identities and adverse controls. No Wilson sampling."""
from fractions import Fraction as Q
from itertools import combinations, product


def dot(v, w):
    return sum(x*y for x, y in zip(v, w))


def multiply(a, b):
    return [[dot(row, col) for col in zip(*b)] for row in a]


def transpose(a):
    return [list(x) for x in zip(*a)]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def square_vector(v):
    return [a*b for a in v for b in v]


def cycle():
    # A reversible two-state transfer. Directed observations are asymmetric.
    p = [[Q(3, 4), Q(1, 4)], [Q(1, 4), Q(3, 4)]]
    gap = multiply(p, p)
    v = {(0, 0): (1, 0), (0, 1): (0, 1),
         (1, 0): (Q(3, 5), Q(4, 5)), (1, 1): (Q(4, 5), Q(-3, 5))}
    states = list(v)
    # Compute the auxiliary transfer independently of the path expansion.
    a = [[sum(p[x][i]*p[i][j]*p[j][y]*square_vector(v[i, j])[u]
              * square_vector(v[i, j])[t] for i, j in states)
          for y, t in product(range(2), range(4))]
         for x, u in product(range(2), range(4))]
    c = multiply(a, transpose(a))
    aa = multiply(a, a)
    direct = trace(multiply(c, c))
    assert direct != trace(multiply(aa, aa))
    total, independent, wrong = 0, 0, 0
    for record in product(states, repeat=4):
        rays = [v[pair[::-1] if k % 2 else pair]
                for k, pair in enumerate(record)]
        prob = iid = overlap = 1
        for k, (x, y) in enumerate(record):
            prob *= p[x][y] * gap[y][record[(k+1) % 4][0]]
            iid *= p[x][y] / 2
            overlap *= dot(rays[k], rays[(k+1) % 4])
        total += prob*overlap**2
        independent += iid*overlap**2
        wrong += prob*overlap
    assert total == direct and wrong != direct
    q = [[sum(p[x][y]*square_vector(v[x, y])[i]*square_vector(v[x, y])[j]/2
              for x, y in states) for j in range(4)] for i in range(4)]
    q2 = multiply(q, q)
    assert independent == trace(multiply(q2, q2))
    assert total <= trace(gap)**4 * independent


def coloring():
    vertices = list(product(range(3), range(2)))
    pairs = list(combinations(vertices, 2))
    valid = 0
    found_failure = False
    for mask in range(1 << len(pairs)):
        up = {v: 0 for v in vertices}
        down = dict(up)
        edges = []
        for k, (x, y) in enumerate(pairs):
            if (mask >> k) & 1:
                edges.append((x, y))
                for d in range(2):
                    if x[d] != y[d]:
                        a, b = (x, y) if x[d] < y[d] else (y, x)
                        up[a] |= 1 << d
                        down[b] |= 1 << d
        violation = any(up[x] & down[x] for x in vertices)
        collision = any(up[x] == up[y] for x, y in edges)
        if violation:
            found_failure |= collision
        else:
            valid += 1
            assert not collision
    assert valid > 1 and found_failure
    # Cross Gram with no ordered triple. A signed bound cannot be absolutized.
    n = 64
    w = [[(-1)**((i & j).bit_count()) for j in range(n)] for i in range(n)]
    assert all(dot(w[i], w[j]) == n*(i == j)
               for i in range(n) for j in range(n))
    signed = Q(sum(map(sum, w)), 8)
    absolute = Q(sum(abs(x) for row in w for x in row), 8)
    assert 2*n + 2*signed <= 4*n < absolute


def both_orientations():
    # Forward and reversed marks have different powers of the intervening lag.
    length, width, n = 18, 4, 9
    offset = length//2 - width
    assert 0 < offset < length-2*width
    x = Q(5, 7)
    lag = lambda i, j: ((i-j)*length+offset if i >= j
                        else (j-i)*length-offset-2*width)
    direct = sum(x**lag(i, j) for i in range(n) for j in range(n))
    left = sum((n-i)*x**(offset+i*length) for i in range(n))
    right = sum((n-i)*x**(i*length-offset-2*width) for i in range(1, n))
    assert direct == left + right
    assert direct != left + x**(2*width)*right
    assert left/n <= x**offset/(1-x**length)
    # Constant spectral mass arbitrarily near zero would violate this bound.
    y = Q(999, 1000)
    assert y**offset/(1-y**length) > 16


def phases():
    # Fourth roots only. All real and imaginary parts below are small integers.
    roots = (1, 1j, -1, -1j)
    energy = [[2, 0, 1, 0], [0, 1, 0, 3]]
    for law in energy:
        for order in (1, 2, 3, 4):
            probes = []
            for phase in range(4):
                actual = sum(law[p] * roots[((i-j)*(p+phase)) % 4]
                             for p in range(4) for i in range(order)
                             for j in range(order))
                amplitudes = [sum(roots[(i*(p+phase)) % 4]
                                  for i in range(order)) for p in range(4)]
                expected = sum(a*a.conjugate()*w
                               for a, w in zip(amplitudes, law))
                assert actual == expected and actual.real >= 0
                probes.append(actual.real)
            assert sum(probes) == 4*order*sum(law)
            if order == 4:
                assert probes == [16*law[(-x) % 4] for x in range(4)]
                assert probes != [probes[0]]*4


if __name__ == "__main__":
    cycle()
    coloring()
    both_orientations()
    phases()
    print("JS261 finite controls passed.")
