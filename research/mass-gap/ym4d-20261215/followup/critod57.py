"""CO57. Sweep square centers and test signed displacement polynomials exactly."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product

# Doubled coordinates. An edge midpoint has one odd component, a square has two.
axes = range(4)
sigma = tuple(map(int, '0023312112133200'))


def kind(u):
    i, = (j for j in axes if u[j] % 2)
    p = sum(((u[j] // 2) % 2) << j for j in axes)
    assert sigma[p] != sigma[p ^ 3]
    assert sigma[p ^ (1 << sigma[p])] == sigma[p]
    return 'F' if sigma[p] == i else 'A' if sigma[p ^ 3] == i else 'R'


stars, incident = defaultdict(list), defaultdict(list)
for origin in product(range(-2, 4), repeat=4):
    for plane in combinations(axes, 2):
        center = tuple(2 * origin[i] + (i in plane) for i in axes)
        sides = [tuple(center[i] + step * (i == j) for i in axes)
                 for j in plane for step in [-1, 1]]
        assert sorted(map(kind, sides)) == list('AFRR')
        a, = (u for u in sides if kind(u) == 'A')
        pair = tuple(u for u in sides if kind(u) == 'R')
        stars[a].append(pair)
        for u in pair:
            incident[u].append(a)

rows = Counter()
for x in incident:
    if not all(0 <= v < 4 for v in x):
        continue
    assert len(incident[x]) == len(set(incident[x])) == 6
    assert all(len(stars[a]) == 6 for a in incident[x])
    pairs = [p for a in incident[x] for p in stars[a]]
    occurrences = Counter(y for p in pairs for y in p)
    private = Counter(sum(occurrences[y] == 1 for y in p) for p in pairs if x not in p)
    assert private == {1: 20, 2: 10}
    charges = [(y, 2970 if x in p else 644) for p in pairs for y in p if y != x]
    assert Counter(c for y, c in charges) == {2970: 6, 644: 60}
    for j in axes:
        hist = Counter()
        for y, c in charges:
            hist[y[j] - x[j]] += c
        assert max(map(abs, hist)) <= 4
        assert sum(k * v for k, v in hist.items()) == 0
        rows[tuple(hist[i] for i in range(-4, 5))] += 1

assert sum(rows.values()) == 32 * 4
for row, count in sorted(rows.items()):
    print(count, row)


def maximum(t):
    return F(21, 50)**2 / 10000 * max(
        sum(c * t**(s * k) for k, c in zip(range(-4, 5), row))
        for row in rows for s in [-1, 1])


q = F(107, 100)
assert maximum(F(1)) == F('0.9959544')
assert maximum(q) < F('0.9999') < 1 < maximum(F(43, 40))
print('maximum at 1.07:', maximum(q), 'at 1.075:', maximum(F(43, 40)))
M, L = 1024, 16
B = M - 2 * L
h = 8200 * B * (4 * M)**3 * q**(10-B)
assert 0 < h < 1
bound = 8 * h / (1-h)
assert bound < F(1, 10**9)
print('M=1024, n=4096, L=16. D below 1e-9, rational upper displayed approximately %.9g' % bound)
