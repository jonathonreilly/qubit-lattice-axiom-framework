"""Finite controls for FP251. Discrete groups, exact counts and a cap identity."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import dist, sqrt

G = tuple(permutations(range(3)))
one = G[0]


def mul(x, y):
    return tuple(x[i] for i in y)


def inv(x):
    return tuple(x.index(i) for i in range(3))


def rotate(x, a, b):
    return mul(mul(a, x), inv(b))


def forest():
    # A tree with one root fixed. The entries include distinct time offsets.
    edges = [(0, 1), (2, 0), (2, 3), (4, 2)]
    shifted = [rotate(G[j], G[5-j], G[2]) for j in range(len(edges))]
    counts = Counter()
    for free in product(G, repeat=4):
        frames = (G[2],) + free
        label = tuple(rotate(x, frames[a], frames[b])
                      for (a, b), x in zip(edges, shifted))
        counts[label] += 1
    assert len(counts) == len(G)**len(edges)
    assert set(counts.values()) == {1}
    # Two copies of the same edge in two time slots need not be independent.
    x = G[2]
    y = mul(G[4], x)
    repeated = [(rotate(x, a, b), rotate(y, a, b)) for a, b in product(G, repeat=2)]
    assert len(set(repeated)) < len(G)**2
    assert all(u != v for u, v in repeated)


def chain_and_cycle():
    # Three independent increments with different noncentral atoms, mixed
    # with Haar. Enumerate every gauge and every ordered path directly.
    atoms = (G[1], G[2], G[4])
    assert mul(atoms[0], atoms[1]) != mul(atoms[1], atoms[0])
    ordered = mul(mul(atoms[0], atoms[1]), atoms[2])
    for left, right in [(G[2], G[3]), (G[5], G[5])]:
        counts = Counter()
        for x, y, z in product(G, repeat=3):
            w = (1+6*(x == atoms[0])) * (1+6*(y == atoms[1])) * (1+6*(z == atoms[2]))
            for g, h in product(G, repeat=2):
                out = rotate(x, left, g), rotate(y, g, h), rotate(z, h, right)
                counts[out] += w
        total = sum(counts.values())
        assert len(counts) == 6**3
        for (u, v, w), count in counts.items():
            hit = mul(mul(u, v), w) == rotate(ordered, left, right)
            relative = F(count * 6**3, total)
            assert relative == 1 + F(6*hit-1, 2**3)
        assert len(set(counts.values())) > 1  # finite path not exactly Haar


def gauges_on_circle():
    # Two independent vertex gauges with the same binary convolution.
    # Each marked block uses a different fixed entry, chosen before rotation.
    k, gap, bias = 4, 5, F(2, 5)
    frame = list(product((-1, 1), repeat=2))
    increments = list(product((-1, 1), repeat=gap-1))
    def kernel(i, j):
        total = F(0)
        for inside in increments:
            path = (i,) + inside + (j,)
            val = F(1)
            for x, y in zip(path, path[1:]):
                val *= (1+bias*x*y)/2
            total += val
        return total
    weights = {(i, j): kernel(i[0], j[0])*kernel(i[1], j[1])
               for i, j in product(frame, repeat=2)}
    dev = (1+bias**gap)**2-1
    assert max(abs(4*t-1) for t in weights.values()) == dev
    counts = Counter()
    for rows in product(frame, repeat=k):
        w = F(1)
        for j in range(k):
            w *= weights[rows[j-1], rows[j]]
        observed = tuple(a*b*(-1)**j for j, (a, b) in enumerate(rows))
        counts[observed] += w
    z = sum(counts.values())
    assert z == (1+bias**(gap*k))**2 and z != 1
    for value in counts.values():
        ratio = 2**k * value/z
        assert ((1-dev)/(1+dev))**k <= ratio <= ((1+dev)/(1-dev))**k
    assert counts[(1,)*k]/z != F(1, 2**k)  # gap restoration cannot be omitted


def cap_geometry():
    x = (1., 0., 0., 0.)
    h = (0., 5/13, 0., 0.)
    peak = (12/13, 5/13, 0., 0.)
    for u in [x, peak, (-1., 0., 0., 0.), (0., 0., .6, .8), (0., -1., 0., 0.)]:
        length = dist(u, h)
        v = tuple((ui-hi)/length for ui, hi in zip(u, h))
        t = -v[1]*h[1]+sqrt(1-h[1]**2+(v[1]*h[1])**2)
        assert abs(t-length) < 1e-14
        assert abs(u[0]-length + length*dist(v, x)**2/2) < 1e-14
        if u != peak:
            assert 1/5 < dist(v, x)/dist(u, peak) < 5
    assert x[0]-dist(x, h) < peak[0]-dist(peak, h)


def residual():
    # The disfavored side changes with the residual bit. A fair aggregate
    # marginal alone would predict an incorrect long-trajectory cost.
    k = 10
    eps = F(1, 10000)
    phi = (eps, 1-eps)
    p = sum(phi)/2
    for scores in [phi, tuple(1-x for x in phi)]:
        assert sum(x**k for x in scores)/2 > F(49, 100) > p**k
        assert all(x <= 1-F(1, 4)+F(1, 4)*(x>F(3, 4)) for x in scores)


if __name__ == "__main__":
    forest()
    chain_and_cycle()
    gauges_on_circle()
    cap_geometry()
    residual()
    print("FP251 controls: tree, noncommuting path and cycle, gauge gaps, cap, residual")
