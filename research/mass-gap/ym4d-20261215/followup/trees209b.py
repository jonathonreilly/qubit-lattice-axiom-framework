"""TR209b exact finite checks. These graphs are intentionally small."""
from collections import defaultdict, deque
from fractions import Fraction as F
from itertools import product


def make_graph(edges):
    graph = defaultdict(dict)
    for x, y, sign in edges:
        graph[x][y] = graph[y][x] = sign
    return graph


def predict(graph, left, right, a, c):
    """BFS with multiplicity. At a unique geodesic transport the left sign."""
    x0, sign = left
    y0, _ = right
    distance, number, parent = {x0: 0}, {x0: 1}, {}
    queue = deque([x0])
    while queue:
        x = queue.popleft()
        for y in graph[x]:
            if y not in distance:
                distance[y], parent[y], number[y] = distance[x] + 1, x, 0
                queue.append(y)
            if distance[y] == distance[x] + 1:
                number[y] += number[x]
    if distance.get(y0) != a + c or number[y0] != 1:
        return 0
    path = [y0]
    while path[-1] != x0:
        path.append(parent[path[-1]])
    path.reverse()
    for i in range(a):
        sign *= graph[path[i]][path[i+1]]
    return sign


def segments(graph, path, length):
    if length == 0:
        yield path
        return
    x, s = path[-1]
    for y, sign in graph[x].items():
        if len(path) == 1 or y != path[-2][0]:
            yield from segments(graph, path + [(y, s * sign)], length - 1)


def bridges():
    tree = make_graph(((y - 1) // 2, y, (-1)**y) for y in range(1, 31))
    by_left, by_right = defaultdict(set), defaultdict(set)
    count = 0
    for x, s, length in product(tree, (-1, 1), range(2, 5)):
        for path in segments(tree, [(x, s)], length):
            for a in range(1, length):
                c = length - a
                expected = path[a][1]
                assert predict(tree, path[0], path[-1], a, c) == expected
                by_left[path[0], a, c].add(expected)
                by_right[path[-1], a, c].add(expected)
                count += 1
    assert count and max(map(len, by_left.values())) == 2
    assert max(map(len, by_right.values())) == 2
    # A backtrack can give the same two full endpoints for opposite signs.
    assert tree[0][1] == -tree[0][2]
    assert predict(tree, (0, 1), (0, 1), 1, 1) == 0
    # A cycle defeats uniqueness even for nonbacktracking segments.
    cycle = make_graph([(0, 1, 1), (1, 2, 1), (2, 3, -1), (3, 0, -1)])
    paths = list(segments(cycle, [(0, 1)], 2))
    assert len(paths) == 2 and {p[-1] for p in paths} == {(2, 1)}
    assert {p[1][1] for p in paths} == {1, -1}
    assert predict(cycle, (0, 1), (2, 1), 1, 1) == 0
    print("tree bridge/split cases", count)


def extra_reading():
    # Two original states suffice to check the channel extension.
    states = list(product((-1, 1), repeat=2))
    error = F(1, 16)

    def channel(x, z):
        return error if z != x else 1 - error

    def transition(u, v):
        x, _ = u
        y, z = v
        return F(3 if x == y else 1, 4) * channel(y, z)

    pi = {u: channel(*u) / 2 for u in states}
    for u, v in product(states, repeat=2):
        assert pi[u] * transition(u, v) == pi[v] * transition(v, u)
    for u in states:
        assert sum(transition(u, v) for v in states) == 1
        assert sum(transition(u, v) * v[0] for v in states) == u[0] * F(1, 2)
        for sign in (-1, 1):
            assert sum(transition(u, (sign, z)) * (z - sign * (1 - 2*error))
                       for z in (-1, 1)) == 0
    risk = sum(pi[x, z] * (x - z)**2 for x, z in states)
    assert risk == 4 * error
    print("extra-coordinate squared error", risk)


if __name__ == "__main__":
    bridges()
    extra_reading()
