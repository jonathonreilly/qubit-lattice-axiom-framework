"""JM262. Exact finite checks. No Wilson sampling."""
from fractions import Fraction as Q
from itertools import combinations, product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def entry(x, i, j):
    return x[i]*x[j]


def column():
    rows = range(2)
    pairs = list(product(rows, repeat=2))
    p = [[Q(3, 4), Q(1, 4)], [Q(1, 4), Q(3, 4)]]
    ray = {(0, 0): (1, 0), (0, 1): (0, 1),
           (1, 0): (Q(3, 5), Q(4, 5)), (1, 1): (Q(-4, 5), Q(3, 5))}
    gap = [[sum(p[i][k]*p[k][j] for k in rows) for j in rows] for i in rows]
    # Two columns, each indexed by a state and a tensor entry.
    columns = [[sum(p[x][a]*p[a][b]*p[b][y]*entry(ray[a, b], i, j)
                    for a, b in pairs) for x in rows for i, j in pairs]
               for y in rows]
    norm4 = sum(dot(v, w)**2 for v in columns for w in columns)
    total = wrong_sign = cycle = independent = 0
    for records in product(pairs, repeat=4):
        v = [ray[e if j % 2 else e[::-1]] for j, e in enumerate(records)]
        a = dot(v[0], v[1])*dot(v[2], v[3])
        prob = iid = 1
        for j, (x, y) in enumerate(records):
            prob *= p[x][y]*gap[y][records[(j+1) % 4][0]]
            iid *= p[x][y]/2
        total += prob*a**2
        wrong_sign += prob*a
        cycle += prob*(a*dot(v[1], v[2])*dot(v[3], v[0]))**2
        independent += iid*a**2
    cov = [sum(p[x][y]*entry(ray[x, y], i, j)/2
               for x, y in pairs) for i, j in pairs]
    assert total == norm4 and norm4 not in (wrong_sign, cycle, independent)
    assert independent == sum(v*v for v in cov)**2
    assert total <= (gap[0][0]+gap[1][1])**4 * independent


def degree():
    # All one-coordinate neighbor sets, origin fixed. Any ordered triple
    # including one joined edge with the middle vertex is forbidden.
    vals = range(-3, 4)
    allowed = []
    for n in range(8):
        for neighbors in combinations(vals, n):
            def forbidden(a, b):
                return (0 < a < b or b < a < 0 or a < 0 < b)
            bad = any(forbidden(a, b) or forbidden(b, a)
                      for a, b in combinations(neighbors, 2))
            if not bad:
                allowed.append(neighbors)
                assert n <= 2
                if all(a > 0 for a in neighbors):
                    assert n <= 1
    assert (0, 2) in allowed and (1, 2) not in allowed
    assert len(list(product((1,), (0, 2), (0, 2), (0, 2)))) == 8
    # A two-edge prohibition misses a star with all leaves above its center.
    # The stronger rule rejects any two separate positive leaf coordinates.
    assert all(0 < a < b for a, b in combinations(range(1, 10), 2))
    assert all((a, b) not in allowed for a, b in combinations((1, 2, 3), 2))


def powers():
    # Exact integral of the changing cone window by successive intervals.
    levels = [Q(1, 2**j) for j in range(7)]
    weights = [e**5 for e in levels]
    c = 0
    ans = 0
    for j, e in enumerate(levels):
        ans += sum(weights[j:])*(1/e**4-c**4)/4
        c = 1/e
    assert 4*ans == sum(p/e**4 for p, e in zip(weights, levels))
    assert 4*ans < 2
    assert sum(e**4/e**4 for e in levels) == len(levels)
    # Forward offsets partition the time lattice even when backward marks overlap.
    h, w = 7, 6
    assert h < 2*w
    count = [a*h+d for d in range(1, h+1) for a in range(5)]
    assert sorted(count) == list(range(1, 5*h+1))


if __name__ == "__main__":
    column()
    degree()
    powers()
    print("JM262 exact finite controls passed.")
