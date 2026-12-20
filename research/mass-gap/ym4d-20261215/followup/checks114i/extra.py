"""Additional checks of nested trees and the action coefficient. Numeric lock required."""
import itertools as it
import math
from collections import defaultdict, deque

from check import expq, inverse, memory, multiply, np, step


def tree(side):
    """Join dyadic children by shortest elementary edges between middle corners."""
    points = set(it.product(*(range(d) for d in side)))
    graph = defaultdict(list)
    scale = 2
    while scale // 2 < max(side):
        cells = defaultdict(set)
        for v in points:
            anchor = tuple(t // scale * scale for t in v)
            bits = tuple(int(t % scale >= scale // 2) for t in v)
            cells[anchor].add(bits)
        for x, children in cells.items():
            def center(b):
                return tuple(min(t + scale // 2 - 1 + u, d - 1) for t, u, d in zip(x, b, side))
            for b in sorted(children):
                if not any(b):
                    continue
                a = list(b)
                a[a.index(1)] = 0
                v, w = center(a), center(b)
                assert v in points and w in points and math.dist(v, w) == 1
                graph[v].append(w)
                graph[w].append(v)
        scale *= 2
    parent = {(0,)*4: None}
    queue = deque(parent)
    while queue:
        v = queue.popleft()
        for w in graph[v]:
            if w not in parent:
                parent[w] = v
                queue.append(w)
    assert set(parent) == points and sum(map(len, graph.values())) == 2 * (len(points) - 1)

    def path(x):
        while x is not None:
            yield x
            x = parent[x]

    ratio = 0
    for v in sorted(points):
        left = set(path(v))
        for i in range(4):
            w = step(v, i)
            if w in points:
                h = 2 * (w[i] & -w[i])
                distance = len(left.symmetric_difference(path(w)))
                ratio = max(ratio, distance / h)
    assert ratio <= 15
    print("nested tree", side, "vertices", len(points), "max edge stretch/scale", ratio)
    memory()


def face():
    # Long opposite logarithms coincide. The commutator still detects the short pair.
    v = np.array([1., 0., 0.])
    w = np.array([0., 1., 0.])
    errors = []
    for h in (4, 64, 1024, 16384):
        lam = 10_000
        x = expq(math.sqrt(h)*v/lam)
        y = expq(w/lam)
        c = multiply(multiply(x, y), multiply(inverse(x), inverse(y)))
        loss = lam * np.linalg.norm(c - (1, 0, 0, 0))
        exact = 2 * lam * math.sin(math.sqrt(h)/lam) * math.sin(1/lam)
        errors.append(abs(loss-exact))
        assert 1.99 < loss * lam / math.sqrt(h) <= 2.000001
    assert max(errors) < 1e-10
    print("opposite long links nonzero commutator, error below 1e-10")


def periodic(side):
    # Eliminate the actual periodic face-edge matrix. No Fourier mode formula is used.
    v = list(it.product(range(side), repeat=4))
    idx = {x: 4*i for i, x in enumerate(v)}
    pivots = {}
    for x in v:
        for i, j in it.combinations(range(4), 2):
            y = tuple(t % side for t in step(x, i))
            z = tuple(t % side for t in step(x, j))
            row = sum(1 << k for k in (idx[x]+i, idx[x]+j, idx[y]+j, idx[z]+i))
            while row:
                l = row.bit_length()
                if l not in pivots:
                    pivots[l] = row
                    break
                row ^= pivots[l]
    rank = len(pivots)
    assert rank == 3*(len(v)-1)
    # Real rank is at least this binary rank. The gradients and four constants
    # give the reverse inequality. Half a chi-square has variance rank/2.
    print("torus", side, "rank", rank, "Gaussian action variance/site", format(1.5*rank/len(v), ".8f"))
    memory()


def conditional_sphere():
    # Check the one-link modulus in AT114i by quadrature on the conditional sphere.
    x, w = np.polynomial.legendre.leggauss(80)
    errors = []
    for k, s, u in it.product((3., 12., 30.), (.08, .5, .99), (.4, 5., 28.)):
        d = w * np.exp(k*s*(x-1))
        z = d @ np.exp(1j*u*s*x) / d.sum()
        rhs = (1 + (math.sin(u*s)/math.sinh(k*s))**2) / (1 + (u/k)**2)
        errors.append(abs(abs(z)**2-rhs))
    assert max(errors) < 1e-11
    print("conditional sphere modulus error below 1e-11")


def rare():
    # Independent uniforms from the conditional single-link construction in DA114i.
    # Compare finite characteristic functions with Gaussian and compensated Poisson.
    t = 1.7
    target = np.exp(np.exp(1j*t)-1-1j*t)
    for n in (100, 1000, 10000):
        c = np.exp(-1j*t) * (1 + (np.exp(1j*t)-1)/n)**n
        assert abs(c-target) <= 2/n
        assert abs(c-np.exp(-t*t/2)) > .15
    print("rare array distinguishes the compensated Poisson and normal limits")


if __name__ == "__main__":
    for dims in ((4, 4, 4, 4), (7, 9, 5, 3), (1, 2, 6, 17)):
        tree(dims)
    face()
    for s in (3, 4, 6):
        periodic(s)
    conditional_sphere()
    rare()
    print("finite controls only")
