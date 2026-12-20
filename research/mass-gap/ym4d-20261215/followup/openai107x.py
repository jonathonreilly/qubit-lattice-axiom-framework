"""DS107x finite diagnostics. Python standard library. No path simulation."""

from itertools import product
from math import exp, floor, log, prod, sqrt


def triangular(shape):
    """Tree in parent-before-child order and successive face solves."""
    d = len(shape)
    root = (0,) * d
    known = set()
    faces = set()

    def shift(x, i, k=1):
        y = list(x)
        y[i] = (y[i] + k) % shape[i]
        return tuple(y)

    def enter(e):
        assert e not in known
        known.add(e)

    def solve(x, i, j, e):
        p = (x, i, j)
        assert i < j and p not in faces
        edges = {(x, i), (x, j), (shift(x, i), j), (shift(x, j), i)}
        assert edges - known == {e}
        enter(e)
        faces.add(p)

    def recursive(i):
        if i == d:
            return []
        base_tree = recursive(i + 1)
        base = list(product(*([range(1)] * (i + 1)
                              + [range(r) for r in shape[i + 1:]])))
        tree = base_tree.copy()
        for h in range(shape[i] - 1):
            for a in base:
                e = (shift(a, i, h), i)
                enter(e)
                tree.append(e)
        for h in range(shape[i] - 1):
            for a in base:
                x = shift(a, i, h)
                for j in range(i + 1, d):
                    solve(x, i, j, (shift(x, i), j))
        enter((shift(root, i, -1), i))
        for a, j in base_tree:
            x = shift(a, i, -1)
            solve(x, i, j, (shift(x, j), i))
        return tree

    tree = recursive(0)
    vertices = {root}
    for x, i in tree:
        y = shift(x, i)
        assert x in vertices and y not in vertices
        vertices.add(y)
    n = prod(shape)
    assert len(vertices) == n and len(known) == d*n
    assert len(faces) == (d-1)*n + 1 - d
    return len(tree), len(faces)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def tr(a):
    return list(zip(*a))


def mm(a, b):
    return [[dot(x, y) for y in tr(b)] for x in a]


def trace_power(a, k):
    c = a
    for _ in range(k-1):
        c = mm(c, a)
    return sum(row[i] for i, row in enumerate(c))


def finite_kernel():
    # Discrete one-link alphabet in S^3, with unequal endpoint weights.
    # The bound on a corner uses the ambient exponential, not a unit-vector
    # dot-product extension off the sphere.
    beta = 7.
    alphabet = [(1., 0., 0., 0.), (.6, .8, 0., 0.),
                (0., .8, 0., .6), (0., 0., -1., 0.)]
    left = [1., .7, .4, .25]
    right = [.4, .6, .9, 1.]
    a, b = [], []
    n = len(alphabet)
    for i, u in enumerate(alphabet):
        prev = [0.]*n
        for d in range(5):
            h = 2**(-d)/(2*sqrt(beta))
            low = [h*floor(x/h) for x in u]
            # For this test no distinct alphabet points share a base cell.
            assert all(v == u or [h*floor(x/h) for x in v] != low
                       for v in alphabet)
            inc = []
            for j, v in enumerate(alphabet):
                r2 = sum(max((x-y)**2, (x+h-y)**2)
                         for x, y in zip(low, v))
                k = exp(-beta*r2/2)
                delta = k-prev[j]
                assert delta >= -1e-14
                dist = sqrt(sum((x-y)**2 for x, y in zip(u, v)))
                exact = exp(-beta*dist**2/2)
                assert -1e-12 <= 1-k/exact <= 2**(-d)*(sqrt(beta)*dist+1)+1e-12
                inc.append(right[j]*delta)
                prev[j] = k
            a.append([left[j] if j == i else 0. for j in range(n)])
            b.append(inc)
    approx = mm(tr(a), b)
    for i, u in enumerate(alphabet):
        for j, v in enumerate(alphabet):
            target = left[i]*right[j]*exp(-beta*(1-dot(u, v)))
            assert 0 <= approx[i][j] <= target+1e-14
    g = mm(mm(a, tr(a)), mm(b, tr(b)))
    s = mm(approx, tr(approx))
    for p in range(1, 5):
        assert abs(trace_power(g, p)-trace_power(s, p)) < 1e-13
    assert abs(approx[0][1]-approx[1][0]) > 1e-4
    return len(a)


def power_controls():
    for r in (.03, .7, .999999):
        for z in (r+(1-r)/3, max(0., r-(1-r)/3)):
            q = max(r, z)
            for j in (1, 3, 11, 1000, 10**6, 10**9):
                assert j*q**(j-1) <= 2*(1-r**j)/(1-r)+1e-8
                assert abs(z**j-r**j) <= abs(z-r)*j*q**(j-1)+1e-12
    eps = 1e-8
    def ratio(w):
        a, b = (1-eps)*exp(-2*w), eps*exp(-2*w*eps)
        return (a*exp(-1)+b*exp(-eps))/(a+b)
    assert ratio(0) < .37 and ratio(log(1/eps)) > .999999
    assert log(1+exp(-.0001)) < log(2)
    print("unit return before/after waiting %.6f %.6f" %
          (ratio(0), ratio(log(1/eps))))


if __name__ == "__main__":
    for shape in ((4,), (5, 4), (4, 5, 6), (2, 4, 4, 4), (4, 5, 4, 2)):
        print(shape, "tree and triangular faces", triangular(shape))
    print("one-link labels", finite_kernel(), "four Gram trace identities")
    power_controls()
    print("finite checks passed")
