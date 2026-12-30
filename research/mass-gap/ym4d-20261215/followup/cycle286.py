"""CY286 exact finite graph checks, including a harmful short cycle."""
from collections import defaultdict, deque
from fractions import Fraction as F
from math import prod


def edge(x, y):
    return min(x, y), max(x, y)


def adjacency(edges):
    g = defaultdict(set)
    for x, y in edges:
        g[x].add(y)
        g[y].add(x)
    return g


def simple_cycles(edges, h):
    g, out = adjacency(edges), set()

    def visit(path):
        if len(path) == h:
            if path[0] in g[path[-1]]:
                out.add(frozenset(edge(x, y) for x, y in zip(path, path[1:] + path[:1])))
            return
        for y in g[path[-1]]:
            if y > path[0] and y not in path:
                visit(path + [y])

    for x in g:
        visit([x])
    return out


def prune(edges, h):
    g = adjacency(edges)
    keep = set()
    for start, goal in edges:
        dist = {start: 0}
        queue = deque([start])
        while queue:
            x = queue.popleft()
            for y in g[x]:
                if edge(x, y) != (start, goal) and y not in dist:
                    dist[y] = dist[x] + 1
                    queue.append(y)
        if dist.get(goal, h) + 1 > h//2:
            keep.add((start, goal))
    return keep


def hashimoto_trace(edges, h):
    g = adjacency(edges)
    total = 0
    for start in ((x, y) for x in g for y in g[x]):
        row = {start: 1}
        for _ in range(h):
            nxt = defaultdict(int)
            for (x, y), count in row.items():
                for z in g[y]:
                    if z != x:
                        nxt[(y, z)] += count
            row = nxt
        total += row.get(start, 0)
    return total


# Enumerate every subgraph of K_3,3 with unequal rational probabilities.
edges = [(x, y) for x in range(3) for y in range(3, 6)]
p = {e: F(i+1, 11) for i, e in enumerate(edges)}
families = {h: simple_cycles(edges, h) for h in (4, 6)}
assert [len(families[h]) for h in (4, 6)] == [9, 6]
sums = defaultdict(F)
for mask in range(1 << len(edges)):
    sub = {e for i, e in enumerate(edges) if mask >> i & 1}
    weight = prod(p[e] if e in sub else 1-p[e] for e in edges)
    sums[0] += weight
    for h in (4, 6, 8):
        remaining = prune(sub, h)
        assert hashimoto_trace(remaining, h) == 2*h*len(simple_cycles(remaining, h))
        count = len(simple_cycles(sub, h))
        sums[h] += weight * count
        sums[-h] += weight * count * (count-1)
assert sums[0] == 1
for h, cycles in families.items():
    expected = sum(prod(p[e] for e in c) for c in cycles)
    planted = sum(prod(p[e] for e in c) * prod(p[e] for e in other-c)
                  for c in cycles for other in cycles if other != c)
    assert sums[h] == expected
    assert sums[-h] == planted


def ring(first, length):
    return {edge(first+i, first+(i+1) % length) for i in range(length)}


# Traversing a square twice survives the unfiltered trace.
short, long = ring(0, 4), ring(10, 8)
assert hashimoto_trace(short | long, 8) == 8+16
assert hashimoto_trace(prune(short | long, 8), 8) == 16
assert hashimoto_trace(short, 20) == 8
# A shared edge can destroy the requested cycle, absent the plant argument.
touch = long | {(10, 20), (20, 21), (11, 21)}
assert len(simple_cycles(touch, 8)) == 1
assert hashimoto_trace(prune(touch, 8), 8) == 0

# Diagonal moment interpolation, tested without fractional powers.
g = adjacency(touch)
for x in g:
    row = {x: 1}
    moments = [1]
    for j in range(1, 15):
        nxt = defaultdict(int)
        for y, count in row.items():
            for z in g[y]:
                nxt[z] += count
        row = nxt
        moments.append(row.get(x, 0))
    for r in range(4, 15, 2):
        for a in range(2, r, 2):
            assert ((moments[a]*moments[r-a])**(r-2)
                    <= moments[2]**r * moments[r]**(r-4))
print("CY286 512 graph laws, first and planted moments, pruning and interpolation passed")
