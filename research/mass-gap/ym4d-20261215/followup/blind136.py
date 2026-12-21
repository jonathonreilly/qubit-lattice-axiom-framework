"""Checks the graph order and the two-coordinate test in CB136."""
from fractions import Fraction as F
from itertools import product
from math import sqrt


def order(s):
    h = 2 * (s // 16)
    origin = (0, 0, 0)
    tree, wraps, vertices = set(), [], {origin}
    known = set()
    cycles = []
    def step(v, i):
        return tuple((x + (j == i)) % s for j, x in enumerate(v))
    def edge(a, b):
        for i in range(3):
            if step(a, i) == b:
                return a, i
            if step(b, i) == a:
                return b, i
        raise AssertionError("nonadjacent path points")
    for i in range(3):
        def point(x, y=0, z=0):
            return tuple((x, y, z)[(k - i) % 3] for k in range(3))
        path = [point(x) for x in range(s // 2)]
        plane = [(y, z) for z in range(h)
                 for y in (range(h) if z % 2 == 0 else reversed(range(h)))]
        for j in range(h):
            path.extend(point(s // 2 + j, y, z)
                        for y, z in (plane if j % 2 == 0 else reversed(plane)))
        path.extend(point(x) for x in range(s // 2 + h, s))
        assert len(set(path)) == len(path) == s + h**3 - h
        assert vertices.intersection(path) == {origin}
        vertices.update(path)
        edges = {edge(a, b) for a, b in zip(path, path[1:])}
        tree.update(edges)
        wraps.append(edge(path[-1], origin))
        cycles.append(edges | {wraps[-1]})
    points = list(product(range(s), repeat=3))
    for v in points:
        if v not in vertices:
            i = next(i for i in range(3) if v[i])
            tree.add((v[:i] + (v[i]-1,) + v[i+1:], i))
    assert len(tree) == s**3 - 1
    known.update(tree)
    known.update(wraps)
    faces = [{(v, i), (step(v, i), j), (v, j), (step(v, j), i)}
             for v in points for i in range(3) for j in range(i)]
    for cycle in cycles:
        assert len(cycle) >= h**3
        # Greedy lower from the product of four-link face adjacencies.
        assert all(len(cycle & other) == 0 for other in cycles if other != cycle)
    while True:
        old = len(known)
        for f in faces:
            missing = f - known
            if len(missing) == 1:
                known.update(missing)
        if old == len(known):
            break
    assert old == 3 * s**3
    print("closed all links on", s, "with cycles", list(map(len, cycles)))


def signs():
    # One two-state reversible redraw factor in normalized Haar coordinates.
    for z in [F(0), F(1, 10), F(99, 100), F(1)]:
        Z = 1 + z*z
        averaged_square = ((1 + z)**2 + (1 - z)**2) / 2
        square_average = ((1 + z + 1 - z) / 2)**2
        assert averaged_square / Z == 1
        assert square_average == 1
        if z:
            assert square_average / Z < 1
        for p in [1e-9, 0.01, 0.3, 0.5]:
            u = (sqrt(p), sqrt(1-p))
            v = (-u[1], u[0])
            q = [(a*a + float(z*z)*b*b)/float(Z) for a, b in zip(u, v)]
            B = [[(u[i]*u[j] + float(z)*v[i]*v[j])**2 / float(Z)
                  - q[i]*q[j] for j in range(2)] for i in range(2)]
            assert float(Z)*sum(abs(b) for row in B for b in row) + 1e-12 >= float(4*z*z/(1+z)**2)
    assert 8 * F(400, 399)**2 < F(805, 100)
    assert F(805, 100) * F(9, 11)**18 < F(1, 4)
    print("sign control, rare neutral witnesses and constants passed")


if __name__ == "__main__":
    for side in (16, 32):
        order(side)
    signs()
