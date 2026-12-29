"""GE272. Exact finite controls for the cell dimensions, erasures and hidden sums."""
from fractions import Fraction as Q
from itertools import combinations, product


def step(x, i):
    return tuple(v + int(i == j) for j, v in enumerate(x))


def cell(h, restore_tree=False):
    # Independent incidence enumeration. GF(2) full rank implies real full rank.
    free = {}
    active = set()
    for x in product(range(h + 1), repeat=4):
        for i in range(4):
            if x[i] == h or any(x[j] in (0, h) for j in range(4) if j != i):
                continue
            active.add((x, i))
            if i == 3 and x[3] < h - 1 and not restore_tree:
                continue
            free[x, i] = 1 << len(free)
    assert len(active) == 4 * h * (h - 1)**3
    pivots = {}
    for x in product(range(h + 1), repeat=4):
        for i, j in combinations(range(4), 2):
            if max(x[i], x[j]) == h:
                continue
            row = 0
            for e in ((x, i), (step(x, i), j), (step(x, j), i), (x, j)):
                row ^= free.get(e, 0)
            while row:
                k = row.bit_length() - 1
                if k not in pivots:
                    pivots[k] = row
                    break
                row ^= pivots[k]
    return len(free), len(pivots)


def mask_check(s, h):
    # Three transverse coordinates specify membership for any link direction.
    q = (s - 1) // (4 * h)
    masks = [{(4*j + r)*h for j in range(q)} for r in range(4)]
    fine = set(range(0, s, h))
    assert all(mask <= fine for mask in masks)
    assert all(4*h <= s - max(mask) + min(mask) <= 8*h for mask in masks)
    hit_three = False
    for x in product(range(s), repeat=3):
        hit = [any(t in grid for t in x) for grid in masks]
        assert sum(hit) < 4
        hit_three |= all(hit[:3])
    assert hit_three  # Three erasures can keep a literal link.


def b(h):
    return Q(3*(3*h + 1)*(h-1)**3, 2*h**4)


def pair(rho, tilt):
    # tilt is exp(a*x), here rational. Entries are unnormalized.
    p = (1 + rho)/2
    states = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    w = [p*tilt, 1-p, 1-p, p/tilt]
    w = [t/sum(w) for t in w]

    def dot(y, z):
        return sum(a*b*c for a, b, c in zip(y, z, w))

    def proj(y, r):
        ans = {}
        for val in (1, -1):
            ids = [i for i, x in enumerate(states) if x[r] == val]
            ans[val] = sum(w[i]*y[i] for i in ids) / sum(w[i] for i in ids)
        return tuple(ans[x[r]] for x in states)

    v = [Q(u+z, 2) for u, z in states]
    mean = dot(v, [1]*4)
    y = tuple(t - mean for t in v)
    z0, z1 = proj(y, 0), proj(y, 1)
    cor = (2*p-1)/(p**2 + p*(1-p)*(tilt + 1/tilt) + (1-p)**2)
    d = (1 + cor)/2
    assert tuple((a+b)/2 for a, b in zip(z0, z1)) == tuple(d*t for t in y)
    norm = dot(y, y)
    err = norm - dot(z0, z0)
    assert err == (1-d)*norm
    if tilt == 1:
        assert norm == p and err == (1-rho**2)/4
    z = y
    for j in range(1, 11):
        z = proj(z, (j-1) % 2)
        loss = norm - dot(y, z)
        assert 0 <= loss <= 2*j*err
        if j == 2:
            assert loss > j*err  # Dropping the factor two fails.
    return d, norm


def affinity_check():
    # Atom weights under two actual opposite tilts with exp(x)=2.
    # Make cardinalities perfect squares to compare square roots exactly.
    from math import isqrt

    def root(q):
        r = Q(isqrt(q.numerator), isqrt(q.denominator))
        assert r*r == q
        return r

    # Two independent signs. The fine record keeps the first only.
    base = [(a, b) for a, b in product((-1, 1), repeat=2)]
    plus = [Q(2)**(a + 2*b) for a, b in base]
    minus = [1/v for v in plus]
    plus = [v/sum(plus) for v in plus]
    minus = [v/sum(minus) for v in minus]
    full = sum(root(x*y) for x, y in zip(plus, minus))
    fine = sum(root(sum(plus[i:i+2])*sum(minus[i:i+2])) for i in (0, 2))
    assert fine == Q(4, 5)
    assert fine/full == Q(17, 8)  # cosh(2 log 2) from the removed sign.
    assert fine/full != Q(17, 8)**2  # Squaring the density ratio is wrong.


def main():
    affinity_check()
    for h in range(2, 6):
        dim = (3*h + 1)*(h-1)**3
        assert cell(h) == (dim, dim)
        assert cell(h, True) == (dim + (h-1)**4, dim)
    for s, h in [(18, 2), (32, 3), (48, 4)]:
        mask_check(s, h)
    for h in (8, 16, 64, 128):
        assert b(h) == Q(9, 2) - Q(12, h) + Q(9, h*h) - Q(3, 2*h**4)
        assert 9 - Q(9, h) < h*(b(4*h) - b(h)) < 9
        assert abs(3*(Q(9, 2)-b(h))/4 - Q(9, h)) < Q(7, h*h)
    for h in (8, 64):
        count = 31
        for tilt in (Q(1), Q(65, 64), Q(64, 65)):
            rows = [pair(1-(1+Q(i, count+1))/h**2, tilt)
                    for i in range(1, count+1)]
            assert len(set(d for d, _ in rows)) == count
            assert min(d for d, _ in rows) > 1-Q(2, h*h)
            assert max(v/count for _, v in rows) <= Q(1, count)
            assert sum(v/count for _, v in rows) > Q(97, 100)
    print("GE272 exact controls passed: ranks, masks, coefficients, tilted projections, hidden sum")


if __name__ == "__main__":
    main()
