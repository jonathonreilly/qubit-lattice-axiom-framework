"""DP252 finite controls. Exact rational arithmetic. No Wilson-limit fit."""

from fractions import Fraction as Q
from itertools import product


def torus(side, dim):
    # Compute the electric field by solving Kirchhoff's equations at all
    # vertices except a grounded one. Each listed oriented edge is paid once.
    vertices = list(product(range(side), repeat=dim))
    n = len(vertices)
    index = {v: i for i, v in enumerate(vertices)}
    edges = []
    for i, v in enumerate(vertices):
        for a in range(dim):
            w = list(v)
            w[a] = (w[a] + 1) % side
            edges.append((i, index[tuple(w)]))
    source, sink = edges[0]
    mat = [[Q(0)] * (n + 1) for _ in range(n)]
    for i, j in edges:
        mat[i][i] += 1
        mat[j][j] += 1
        mat[i][j] -= 1
        mat[j][i] -= 1
    mat[source][-1] = Q(1)
    mat[sink][-1] = Q(-1)
    # Ground vertex n-1. The reduced Laplacian is positive definite.
    mat.pop()
    for k, row in enumerate(mat):
        pivot = row[k]
        assert pivot > 0
        row[:] = [a / pivot for a in row]
        for j, other in enumerate(mat):
            if j != k and other[k]:
                c = other[k]
                other[:] = [x - c*y for x, y in zip(other, row)]
    potential = [row[-1] for row in mat] + [Q(0)]
    divergence = [Q(0)] * n
    power = Q(0)
    for i, j in edges:
        current = potential[i] - potential[j]
        divergence[i] += current
        divergence[j] -= current
        power += current**2
    assert divergence == [int(i == source) - int(i == sink) for i in range(n)]
    assert power == potential[source] - potential[sink]
    # Independent answer by translation and permutation symmetry: every
    # diagonal of the gradient projector is its rank divided by edge count.
    assert power * len(edges) == n - 1
    assert power != Q(1, dim)  # dropping the constant mode changes finite size
    assert 2 * power * len(edges) != n - 1  # both orientations overcount


def mult(x, y):
    a, b, c, d = x
    w, i, j, k = y
    return (a*w-b*i-c*j-d*k, a*i+b*w+c*k-d*j,
            a*j-b*k+c*w+d*i, a*k+b*j-c*i+d*w)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def transported():
    units = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    samples = units + [(1, 0, 0, 0), (Q(1, 2),)*4,
                       (Q(3, 5), Q(-4, 5), 0, 0)]
    wrong = 0
    for x, y, b in product(samples, samples, units):
        ix = (x[0], -x[1], -x[2], -x[3])
        t = mult(ix, mult(b, x))
        bx, by = mult(b, x), mult(b, y)
        assert bx == mult(x, t)
        right = mult(y, t)
        assert 3*dot(by, bx) - 2*dot(right, bx) == dot(x, y)
        wrong += 3*dot(by, bx) - 2*dot(mult(y, b), bx) != dot(x, y)
        # Mixed term in the second derivative at an aligned pair of axes.
        assert dot(x, mult(b, right)) == -dot(x, y)
        assert -13*dot(x, y) - 12*dot(x, mult(b, right)) == -dot(x, y)
        assert sum(dot(mult(a, x), y)**2 for a in units) == 1-dot(x, y)**2
    assert wrong > 0  # omitting the transport cannot pass all identities


def signed_walk():
    # Directed square edges. Reverse traversal contributes a minus sign.
    edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    paths = [[1], [-4, -3, -2], [1, 2, 3, 4, 1]]
    weights = [Q(3, 4), Q(1, 2), Q(-1, 4)]
    assert sum(weights) == 1
    m = [0]*4
    first, second, vertical = [2, 5, -3, 1], [7, -2, 1, 9], [3, 5, 6, -8]
    delta = 0
    for path, weight in zip(paths, weights):
        old, new = 0, vertical[0] - vertical[1]
        vertex = 0
        for step in path:
            i = abs(step) - 1
            sign = 1 if step > 0 else -1
            start, end = edges[i][::sign]
            assert vertex == start
            vertex = end
            old += sign*first[i]
            new += sign*second[i]
            m[i] += weight*sign
        assert vertex == 1
        delta += weight*(new-old)
    assert delta == sum(m[i]*(vertical[v]+second[i]-vertical[w]-first[i])
                        for i, (v, w) in enumerate(edges))
    assert delta != sum(m[i]*(second[i]-first[i]) for i in range(4))


def tails():
    # Weak concentration does not imply convergence of first moments.
    for cutoff in (8, 16, 128):
        eps = Q(1, cutoff)
        low = Q(1, 2)
        mean = (1-eps)*low + eps*cutoff
        inverse = (1-eps)/low + eps/cutoff
        assert mean > low + Q(3, 4) and mean*inverse > 1
        mark = (1-low/cutoff)**cutoff
        actual = (1-eps)*mark + eps*(1-Q(cutoff, cutoff))**cutoff
        assert abs(actual-mark) <= eps


if __name__ == '__main__':
    for d in (2, 3):
        for length in (3, 4):
            torus(length, d)
    transported()
    signed_walk()
    tails()
    print("DP252 finite network, transported generators, signed curls and tail controls passed")
