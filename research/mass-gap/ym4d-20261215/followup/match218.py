"""Exact finite controls for MC218. Run with python3 -I match218.py."""

from fractions import Fraction as F
from itertools import combinations, product


def transpose(a):
    return list(map(list, zip(*a)))


def inner(v, w):
    return sum(x * y for x, y in zip(v, w))


def multiply(a, b):
    return [[inner(row, col) for col in transpose(b)] for row in a]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def eliminate(a):
    n = len(a)
    matrix = [[F(x) for x in row + right] for row, right in zip(a, identity(n))]
    det = F(1)
    for i in range(n):
        for j in range(i, n):
            if matrix[j][i]:
                break
        else:
            raise ValueError("singular test matrix")
        if j != i:
            matrix[i], matrix[j] = matrix[j], matrix[i]
            det = -det
        pivot = matrix[i][i]
        det *= pivot
        matrix[i] = [x / pivot for x in matrix[i]]
        for k in range(n):
            if k != i:
                matrix[k] = [x - matrix[k][i] * y
                             for x, y in zip(matrix[k], matrix[i])]
    return det, [row[n:] for row in matrix]


def cells(k):
    return [(x, axes) for x in product(range(2), repeat=4)
            for axes in combinations(range(4), k) if not any(x[i] for i in axes)]


def step(x, i, h):
    return tuple(a + (h if j == i else 0) for j, a in enumerate(x))


def exterior(k):
    low = {e: j for j, e in enumerate(cells(k))}
    rows = []
    for x, axes in cells(k + 1):
        row = [0] * len(low)
        for j, i in enumerate(axes):
            other = axes[:j] + axes[j + 1:]
            row[low[x, other]] = -(-1) ** j
            row[low[step(x, i, 1), other]] = (-1) ** j
        rows.append(row)
    return rows


def projection_and_tilt():
    # Coordinate-order tree from 0000. Remaining columns are unconstrained links.
    edges = cells(1)
    active = [k for k, (x, (i,)) in enumerate(edges) if any(x[i + 1:])]
    d = exterior(1)
    b = [[row[k] for k in active] for row in d]
    gram = multiply(transpose(b), b)
    det, inv = eliminate(gram)
    proj = multiply(multiply(b, inv), transpose(b))
    assert len(active) == 17 and det > 0
    assert multiply(proj, proj) == proj
    assert multiply(transpose(d), proj) == transpose(d)
    assert not any(any(row) for row in multiply(exterior(2), proj))
    # Stein contact in the second colon product is d*P = d*. It is not zero.
    assert any(any(row) for row in multiply(transpose(d), proj))

    # A single link curl has exactly three signed nonzeros. Choose disjoint
    # opposite links. The normalized directions lie in the image of b, so
    # each must achieve equality in the one-color Gaussian bound.
    keys = [((0, 0, 0, 0), (0,)), ((0, 1, 1, 1), (0,))]
    paths = [transpose(d)[edges.index(key)] for key in keys]
    assert all(inner(v, v) == 3 for v in paths)
    assert not any(x * y for x, y in zip(*paths))
    theta = F(1, 8)

    def ratio(directions):
        a = identity(len(d))
        for v in directions:
            for i, x in enumerate(v):
                for j, y in enumerate(v):
                    a[i][j] -= 2 * theta * x * y / 3
        new = multiply(multiply(transpose(b), a), b)
        return eliminate(new)[0] / det

    good = ratio(paths)
    bad = ratio([paths[0], paths[0]])
    assert good == (1 - 2 * theta) ** 2
    assert bad == 1 - 4 * theta < good
    print("curl rank", len(active), "tilted determinant ratios", good, bad)


def laplace(fun, x):
    return sum(2 * fun(x) - fun(step(x, i, -1)) - fun(step(x, i, 1))
               for i in range(4))


def averaging_and_contacts():
    # The averaging identity is algebraic for any finitely supported b.
    # A harmonic fourth-degree example tests the lattice correction term.
    origin = (0,) * 4
    b = {x: F(7 - sum(abs(a) for a in x), 47)
         for x in product(range(-1, 2), repeat=4)}
    a = {x: int(x == origin) - laplace(lambda y: b.get(y, 0), x)
         for x in product(range(-2, 3), repeat=4)}
    assert sum(a.values()) == 1 and a[origin] != 1

    def harmonic(z):
        x, y = z[:2]
        return x ** 4 + y ** 4 - 6 * x ** 2 * y ** 2 - 2 * x ** 2

    def nonharmonic(z):
        return harmonic(z) + 2 * z[0] ** 2

    for center in [(1, 3, 0, 0), (-2, 3, 1, 0)]:
        for fun in [harmonic, nonharmonic]:
            def shifted(x):
                return fun(tuple(u + v for u, v in zip(x, center)))

            average = sum(w * shifted(x) for x, w in a.items())
            residual = sum(w * laplace(shifted, x) for x, w in b.items())
            assert average + residual == fun(center)
            assert (average == fun(center)) == (fun is harmonic)
    # If an internal covariance contraction is left at contact,
    # convolution by an average at both ends changes its value.
    assert sum(v * v for v in a.values()) != 1
    print("Green identity and nonharmonic control, contact factor", sum(v*v for v in a.values()))


def fourth_differences():
    weights = (1, -4, 6, -4, 1)
    for n in (3, 5, 11):
        for x, y in product([F(0), F(1, 5), F(5, 7), F(1)], repeat=2):
            direct = sum(w * x ** (n + j) * y ** (n - j)
                         for j, w in zip(range(-2, 3), weights))
            assert direct == (x * y) ** (n - 2) * (x - y) ** 4
    # A fourth difference on a diagonal uses both coefficient slots.
    f = lambda t: F((t + 2)**2, 3)
    g = lambda t: F((t - 2)**2, 5)
    direct = sum(w*f(t)*g(t) for t, w in zip(range(-2, 3), weights))
    one = sum(w*f(t) for t, w in zip(range(-2, 3), weights))
    assert direct == F(24, 15) and one == 0
    print("fourth difference on the two slots", direct)


if __name__ == "__main__":
    projection_and_tilt()
    averaging_and_contacts()
    fourth_differences()

