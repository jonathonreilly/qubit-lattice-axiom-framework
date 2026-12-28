"""DS254. Exact finite probes of the moment argument and its limitations."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from random import Random

ONE = (Q(1), Q(0), Q(0), Q(0))


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def inv(x):
    return (x[0], -x[1], -x[2], -x[3])


def shift(z, i, a=1):
    t = list(z)
    t[i] += a
    return tuple(t)


def sheet_test():
    """Transport the plaquette created at every signed adjacent exchange."""
    rng = Random(254)
    edges = {}

    def walk(z, word):
        h = ONE
        for k in word:
            i = abs(k)-1
            w = shift(z, i, 1 if k > 0 else -1)
            key = (min(z, w), i)
            if key not in edges:
                a = [Q(3, 5), 0, 0, 0]
                a[rng.randrange(1, 4)] = rng.choice((-1, 1))*Q(4, 5)
                edges[key] = tuple(a)
            y = edges[key]
            h = mul(h, y if k > 0 else inv(y))
            z = w
        return z, h

    start = (0, 0, 0, 0)
    word = [3, 3, -2, -2, 1, 1, -3, -3, 2, 2, -1, -1]
    end, target = walk(start, word)
    assert end == start
    exact = bare = reversed_order = ONE
    count = 0
    while True:
        idx = next((j for j in range(len(word)-1)
                    if abs(word[j]) > abs(word[j+1])), None)
        if idx is None:
            break
        z, frame = walk(start, word[:idx])
        a, b = word[idx:idx+2]
        end, face = walk(z, (a, b, -a, -b))
        assert end == z
        factor = mul(mul(frame, face), inv(frame))
        bare = mul(bare, face)
        reversed_order = mul(factor, reversed_order)
        exact = mul(exact, factor)
        word[idx:idx+2] = [b, a]
        count += 1
    assert walk(start, word) == (start, ONE)
    assert exact == target and bare != target and reversed_order != target
    print("signed swaps", count, "omitted frames and reversed products rejected")


def cells(n, j):
    for dirs in combinations(range(4), j):
        for z in product(*(range(n) if i in dirs else range(1, n)
                           for i in range(4))):
            yield dirs, z


def inc(dirs, z):
    for k, i in enumerate(dirs):
        rest = dirs[:k]+dirs[k+1:]
        yield (rest, shift(z, i)), (-1)**k
        yield (rest, z), -(-1)**k


def d(n, j, x):
    return {p: sum(s*x.get(q, 0) for q, s in inc(*p))
            for p in cells(n, j+1)}


def adj(n, j, x):
    y = dict.fromkeys(cells(n, j), 0)
    for p, v in x.items():
        for q, s in inc(*p):
            if q in y:
                y[q] += s*v
    return y


def norm2(x):
    return sum(a*a for a in x.values())


def relative_test(n):
    rng = Random(254+n)
    w = {p: rng.randint(-7, 7) for p in cells(n, 1)}
    y = d(n, 1, w)
    u = adj(n, 1, y)
    v = d(n, 0, adj(n, 0, w))
    h = {p: u[p]+v[p] for p in w}
    assert norm2(d(n, 2, y)) == 0
    assert norm2(h) == norm2(u)+norm2(v)
    # Independently sum squared differences of y in its tensor slots.
    cost = 0
    longitudinal = 0
    for dirs in combinations(range(4), 2):
        for i in range(4):
            slot = 0
            for z in product(*(range(1, n) if j == i and i in dirs else
                               range(n) if j == i or j in dirs else
                               range(1, n) for j in range(4))):
                if i in dirs:
                    slot += (y[dirs, z]-y[dirs, shift(z, i, -1)])**2
                else:
                    slot += (y.get((dirs, shift(z, i)), 0)
                             -y.get((dirs, z), 0))**2
            if i in dirs:
                longitudinal += slot
            else:
                assert max(a*a for (orient, z), a in y.items()
                           if orient == dirs) <= n*slot
            cost += slot
    assert cost == norm2(u) and cost <= norm2(h)
    assert cost-longitudinal != norm2(u)
    print("relative cochain energy", n, cost, "dropped slots rejected")


def fourth_test():
    # One residue group with conditionally independent signs. The common
    # exterior amplitude means that unconditional second moments do not factor.
    n = 6
    samples = [(a, e) for a in (0, 2) for e in product((-1, 1), repeat=n)]
    actual = Q(sum((a*sum(e))**4 for a, e in samples), len(samples))
    m2 = Q(sum(a*a for a, e in samples), len(samples))
    m4 = Q(sum(a**4 for a, e in samples), len(samples))
    pairs = 3*n*(n-1)
    assert actual == n*m4+pairs*m4
    assert actual != n*m4+pairs*m2**2
    # Reusing each sign within a block of four invalidates the calculation
    # with 4*n independent entries, even given the amplitude.
    assert 4**4*actual > (4*n+3*4*n*(4*n-1))*m4
    print("conditional fourth moment", actual, "false independence rejected")


def cycle_test(n=5):
    # Exact instance of the two-branch kernel with rational full eigenvalue.
    alpha, v, rate = Q(1, 64), Q(1, 2), Q(7, 8)
    q = (rate-alpha*v**n)/(1-alpha)
    signs = list(product((-1, 1), repeat=n))
    law = {x: ((1-alpha)*(1+q*prod(x))
               +alpha*prod(1+v*e for e in x))/2**n for x in signs}
    assert sum(law.values()) == 1 and min(law.values()) > 0
    for k in range(1, n+1):
        for subset in combinations(range(n), k):
            value = sum(p*prod(x[i] for i in subset) for x, p in law.items())
            assert value == (rate if k == n else alpha*v**k) and value > 0
    for row in signs:
        data = defaultdict(Q)
        full = defaultdict(Q)
        for x, p in law.items():
            z = tuple(a*b for a, b in zip(x, row))
            order = [0]+(list(range(1, n)) if z[0] > 0
                         else list(range(n-1, 0, -1)))
            data[tuple(z[i] for i in order[:-1])] += p
            full[z] += p
        assert len(data) == 2**(n-1)
        assert min(data.values()) >= (1-alpha)/2**(n-1)
        assert min(full.values()) < (1-alpha)/2**n
    print("cycle spectrum and adaptive transcript passed", n)


if __name__ == "__main__":
    sheet_test()
    for side in (3, 4, 5):
        relative_test(side)
    fourth_test()
    cycle_test()
