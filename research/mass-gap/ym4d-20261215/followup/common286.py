"""CP286 deterministic controls for the common deletion and its limitations."""
from collections import defaultdict, deque


def edge(a, b):
    return min(a, b), max(a, b)


def ring(start, length):
    return {edge(start+i, start+(i+1) % length) for i in range(length)}


def adjacency(edges):
    graph = defaultdict(set)
    for a, b in edges:
        graph[a].add(b)
        graph[b].add(a)
    return graph


def prune(edges, threshold):
    graph, out = adjacency(edges), set()
    for a, b in edges:
        q, dist = deque([a]), {a: 0}
        while q:
            x = q.popleft()
            for y in graph[x]:
                if edge(x, y) != (a, b) and y not in dist:
                    dist[y] = dist[x]+1
                    q.append(y)
        if 1+dist.get(b, threshold) >= threshold:
            out.add((a, b))
    return out


def traces(edges, steps):
    graph, trace = adjacency(edges), [0]*(steps+1)
    for base in ((x, y) for x in graph for y in graph[x]):
        row = {base: 1}
        for j in range(1, steps+1):
            nxt = defaultdict(int)
            for (x, y), value in row.items():
                for z in graph[y]:
                    if z != x:
                        nxt[(y, z)] += value
            row = nxt
            trace[j] += row.get(base, 0)
    return trace


# Connected cycles beyond the requested distance and one isolated short cycle.
graph = ring(0, 6) | ring(50, 8) | ring(100, 4) | {(i, i+1) for i in range(5, 50)}
g = prune(graph, 6)
assert graph - g == ring(100, 4)
tr = traces(g, 32)
recovered = {}
for j in range(1, 33):
    prior = sum(2*h*v for h, v in recovered.items() if j % h == 0)
    count, residue = divmod(tr[j]-prior, 2*j)
    assert residue == 0 and count == int(j in (6, 8))
    recovered[j] = count
assert tr[24] == 12+16
assert not any(traces(prune(graph, 33), 32))

# Two cycles can be vertex-disjoint yet connected by a short traversable bridge.
barbell = ring(0, 6) | ring(6, 6) | {(5, 6)}
assert prune(barbell, 6) == barbell
assert traces(barbell, 14)[14] > 0  # No simple cycle in the barbell divides 14.

# The greedy list property checked on all subsets of the incident-edge pairs.
pairs = [(a, b) for a in range(5) for b in range(a+1, 5)]
for mask in range(1 << len(pairs)):
    family = [pair for i, pair in enumerate(pairs) if mask >> i & 1]
    degree = len(set().union(*family))
    seen, length = set(), 0
    for a, b in family:
        if a not in seen or b not in seen:
            seen.update((a, b))
            length += 1
    assert len(seen) == degree <= 2*length
print("CP286 common deletion, proper divisors, bridge obstruction and degree controls passed")
