"""Exact finite checks for LC185i and the prescribed-line estimate."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import factorial, prod

axes = range(4)
residues = list(product(range(2), repeat=4))
directions = tuple(map(int, "0023312112133200"))
masks = (0, 3, 5, 6)


def step(x, i, sign=1):
    return tuple(t + sign * (k == i) for k, t in enumerate(x))


def residue(x):
    return tuple(t % 2 for t in x)


def colour(x, i):
    p = sum((t % 2) << k for k, t in enumerate(x))
    (m,) = (m for m in masks if directions[p ^ m] == i)
    return m


def bond(x, i, j):
    word = [(x, i), (step(x, i), j), (step(x, j), i), (x, j)]
    by_mask = {colour(*e): (e, sign) for e, sign in zip(word, (1, 1, -1, -1))}
    assert len(by_mask) == 4
    (a, sa), (b, sb) = by_mask[0], by_mask[3]
    return a, b, -sa * sb


@lru_cache(None)
def neighbours(a):
    x, i = a
    adj = set()
    for j in axes:
        if i != j:
            for site in (x, step(x, j, -1)):
                u, v, _ = bond(site, i, j)
                assert a in (u, v)
                adj.add(v if u == a else u)
    assert len(adj) == 6
    return tuple(adj)


def geometry():
    links = [(x, i) for x in residues for i in axes]
    constraints = defaultdict(list)
    for x in residues:
        for i in axes:
            assert colour(x, i) == colour(step(x, i), i)
        for i, j in combinations(axes, 2):
            (u, a), (v, b), sign = bond(x, i, j)
            e, f = (residue(u), a), (residue(v), b)
            constraints[e].append((f, sign))
            constraints[f].append((e, sign))
    signs = {}
    for e in constraints:
        if e in signs:
            continue
        signs[e] = 1
        stack = [e]
        while stack:
            u = stack.pop()
            for v, s in constraints[u]:
                if v not in signs:
                    signs[v] = signs[u] * s
                    stack.append(v)
                assert signs[v] == signs[u] * s
    assert len(signs) == 32
    roots = [(residues[0], 0), (residues[0], 1)]
    orbits = [set(), set()]
    maps = 0
    for perm in permutations(axes):
        for offset in residues:
            def move(x, i):
                y = tuple(x[perm[k]] ^ offset[k] for k in axes)
                return y, perm.index(i)
            pairs = {(colour(*a), colour(*move(*a))) for a in links}
            if len(pairs) == 4 and all((u < 4) == (v < 4) for u, v in pairs):
                maps += 1
                for r, orbit in zip(roots, orbits):
                    orbit.add(move(*r))
    assert maps == 32 and list(map(len, orbits)) == [32, 32]
    assert not orbits[0].intersection(orbits[1])
    print("faces, sign constraints, maps, orbits", 96, 96, maps, *map(len, orbits))


def walks():
    # Sum squares of open endpoint counts. Remove the common reverse tail
    # at the join, then the tail at the base (use vertex transitivity).
    root = (residues[0], 0)
    paths = Counter({(None, root): 1})
    closed, cyclic, prices = {}, {}, {}
    for i in range(1, 13):
        nxt = Counter()
        for (u, v), count in paths.items():
            for w in neighbours(v):
                if w != u:
                    nxt[v, w] += count
        paths = nxt
        ends = Counter()
        for (_, w), count in paths.items():
            ends[w] += count
        assert ends.total() == 6 * 5 ** (i - 1)
        square = sum(n * n for n in ends.values())

        def tails(table):
            return sum(4 * 5 ** (j - 1) * table[i - j] for j in range(1, i))
        closed[i] = square - ends.total() - tails(closed)
        cyclic[i] = closed[i] - tails(cyclic)
        if i % 2 == 0:
            assert ends[root] == closed[i // 2]
        if i >= 2:
            prices[2 * i] = cyclic[i] if i <= 7 else square
    assert list(prices.values()) == [
        4, 168, 1428, 29440, 536620, 10214792, 330253218, 6553835398,
        133293520786, 2764437834174, 58260088966154]
    print("counts", prices)
    return prices


def spin_bound(prices):
    b, q, d = F(17, 25), F(89, 500), F(7, 250)
    p = b / (4 + b*b / (6 + b*b/8))
    h = 6*b
    assert (h / (4 + h*h / (6 + h*h/8)))**2 < F(1, 2)
    assert b*b/24 < p*p and p < q * (1 - 2*d)
    rate = 6*b * (F(1, 4) - 5*b*b / (192 + 432*b*b))
    assert 5*b/4 < rate < F(".999") < 1 < 6*b/4
    assert 15*b*b/(192 + 432*b*b) < F(1, 4)

    def costs(x):
        # Sum geometric and arithmetic-geometric progressions from l=26.
        r = (5*x)**2
        first = 72 * prices[24] * x**26
        z = sum(2*n*x**k for k, n in prices.items()) + first/(1-r)
        w = sum(2*k*n*x**k for k, n in prices.items())
        return z, w + first * (26 - 24*r)/(1-r)**2
    z, w = costs(q)
    assert z < F(".02754") < d and w < F(".213")
    hessian = 4*w/(1-2*w)
    assert hessian < F(3, 2)
    assert costs(F(".19"))[0] > d
    print("spin row, Z, W, Hessian", *map(float, (rate, z, w, hessian)))


def stars():
    b, v, y = F(".42"), F(".263"), F(".35")
    h, w, s = 6*b, F(".041"), F(".289")
    den = 1 - w*(F(1, 4) + h*h/16)
    assert 125*b**4/96 < w and den > F(".973") and s*s > F(1, 12)
    assert ((1-w/2)/4 + s*w/2)/den + s*w*w/(4*den**2) < v
    fourth = sum(h**(2*k) / factorial(2*k)
                 * prod(F(2*i+1, 2*i+4) for i in range(k+2)) for k in range(6))
    fourth += 2*h**12 / factorial(12)
    assert fourth/(1+h*h/8) < F(".33") < 3*(den*y)**2
    for pinned, (linear, remainder) in enumerate(((F(".255"), F(".26")), (v, y))):
        direct, indirect = 0, 0
        for k in range(500):
            r, u = b*k/100, b*(k+1)/100
            lead = linear * (F(1, 4) - r*r/(96 + 6*r*r))
            direct = max(direct, b*u*(lead + remainder*2*b*u/96))
            indirect = max(indirect, b*b*(lead + remainder*(2*b*u/96 + 2*b*u**3/768)))
        star = direct + 10*indirect
        charge = (6-pinned)*star + pinned*v*b
        assert charge < F(".996")
        if pinned:
            assert v*b < star and 6*star > 1
            assert direct < F(".0554") and indirect < F(".0118")
        print("star case", pinned, *map(float, (direct, indirect, charge)))


if __name__ == "__main__":
    geometry()
    spin_bound(walks())
    stars()
