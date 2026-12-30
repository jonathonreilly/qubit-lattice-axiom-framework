"""Finite checks for LE285. Standard library only, no Wilson trajectory data."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def stopping(weights):
    """Integrate the independent first-clock density against both outcomes."""
    void = [F(1)]
    for weight in weights:
        void = [x - weight * y for x, y in zip(void + [0], [0] + void)]
    assert sum(void) == 0
    # Integral of z^2 D(z) (-D'(z)) as a polynomial.
    val = sum(-x * j * y / (i + j + 2)
              for i, x in enumerate(void) for j, y in enumerate(void))
    a = val * sum(weights)**2 / 2
    b = val * sum(w*w for w in weights) / 2
    assert a + b >= F(1, 512)
    rho = [w / sum(weights) for w in weights]
    # Independent collision of two thermal labels.
    pair = sum(x*y for i, x in enumerate(rho) for j, y in enumerate(rho) if i == j)
    assert b / a == pair
    assert 2*b / a != pair  # omit the two rooted visits in the cycle intensity
    return b / (a+b)


def clocks():
    assert stopping([F(1)]) == F(1, 2)
    assert stopping([F(1), F(1)]) == F(1, 3)
    assert stopping([F(1), F(1, 1000)]) > F(97, 200)
    assert stopping([F(1), F(999, 1000)]) < F(41, 91)
    assert stopping([F(1), F(2, 5), F(1, 5)]) < F(41, 91)
    assert stopping([F(1)]*10) == F(1, 11)
    # Endpoint slacks in (2). Positive atanh series with an upper tail.
    log2hi = 2 * sum(F(1, (2*j+1) * 3**(2*j+1)) for j in range(5))
    log2hi += 2 * F(1, 11*3**11) * F(9, 8)
    assert log2hi < F(6932, 10000)
    p = 1 / (1 + F(32, 1000))
    assert p**2 + (1-p)**2 < F(97, 103)
    assert 1-log2hi-F(32, 1000)*(log2hi-F(1, 2)) > F(3, 10)
    p = F(200, 223)
    assert p**2 + (1-p)**2 < F(41, 50)


def dual(bits, width, period, twist):
    """Build dual graph without selecting a path via its predicted parity."""
    def u(x, t):
        return bits[x * period + t % period]

    graph = defaultdict(set)
    left, right = -1, -2

    def add(a, b):
        graph[a].add(b)
        graph[b].add(a)

    for x in range(width):
        for t in range(period):
            if u(x, t) ^ u(x, t+1) ^ (twist and t == period - 1):
                add((x-1, t) if x else left, (x, t) if x < width-1 else right)
            if x < width-1 and u(x, t) != u(x+1, t):
                add((x, t), (x, (t-1) % period))
    reached, queue = {left}, [left]
    for v in queue:
        for w in graph[v]:
            if w not in reached:
                reached.add(w)
                queue.append(w)
    return right in reached


def dual_tests():
    width, period = 3, 4
    misses = 0
    for bits in product(range(2), repeat=width*period):
        assert dual(bits, width, period, True)
        misses += not dual(bits, width, period, False)
    assert misses
    print("dual cylinders", 2**(width*period), "failures after deleting twist", misses)


# Quaternion subgroup Q8. Signed indices for 1, i, j, k.
GROUP = (1, -1, 2, -2, 3, -3, 4, -4)
TABLE = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))


def mul(x, y):
    return (1 if x*y > 0 else -1) * TABLE[abs(x)-1][abs(y)-1]


def inv(x):
    return x if abs(x) == 1 else -x


def mixed_faces(twist, temporal, perturb):
    """Two neighboring seam faces with shifts 0, right, 1, left."""
    result = set()
    for values in product(GROUP, repeat=2):
        def g(x, h, label):
            if x < 2:
                # When temporal[x] = 0 the mismatch is at the top.
                chosen = 1 - temporal[x]
                if perturb:
                    chosen ^= 1
                if h == chosen and label == (temporal[x] ^ (h*twist)):
                    return values[x]
            return GROUP[(3*x + 5*h + label) % len(GROUP)]

        def spatial(x, h, sheet):
            return mul(g(x, h, sheet), inv(g(x+1, h, sheet)))

        def time(x, sheet):
            return mul(g(x, 0, sheet), inv(g(x, 1, sheet ^ twist)))

        def face(x):
            b = spatial(x, 0, 0)
            r = time(x+1, temporal[x+1])
            h = spatial(x, 1, twist ^ 1)
            l = time(x, temporal[x])
            return mul(mul(b, r), mul(inv(h), inv(l)))

        result.add((face(0), face(1)))
    return result


def pivots():
    for a, b, c in product(GROUP, repeat=3):
        assert mul(a, inv(a)) == 1
        assert mul(mul(a, b), c) == mul(a, mul(b, c))
    for twist in (0, 1):
        for time_labels in product(range(2), repeat=3):
            assert mixed_faces(twist, time_labels, False) == set(product(GROUP, repeat=2))
            assert len(mixed_faces(twist, time_labels, True)) < len(GROUP)**2
    print("both seam conventions, 16 neighboring-face pairs, Q8 pivot defects caught")


def triangular(shape):
    """Check free entries by closing under ALL three-known-edge square rules."""
    dim = len(shape)
    sites = list(product(*(range(n) for n in shape)))

    def shift(x, i):
        return x[:i] + ((x[i]+1) % shape[i],) + x[i+1:]

    def square(x, i, j):
        return {(x, i), (x, j), (shift(x, i), j), (shift(x, j), i)}

    tree = {(x, i) for x in sites for i in range(dim)
            if not any(x[:i]) and x[i] < shape[i]-1}
    seeds = {(tuple(shape[i]-1 if i == j else 0 for j in range(dim)), i)
             for i in range(dim)}
    assert len(tree) == prod(shape)-1
    faces = [square(x, i, j) for x in sites for i in range(dim) for j in range(i)]
    all_edges = dim*prod(shape)

    def closure(known):
        last_size = -1
        while len(known) > last_size:
            last_size = len(known)
            for edges in faces:
                if len(edges-known) == 1:
                    known.update(edges)
        return len(known)

    assert closure(tree | seeds) == all_edges
    for omitted in seeds:
        assert closure(tree | (seeds - {omitted})) < all_edges
    print("triangular", shape, "free", len(tree | seeds), "solved", all_edges-len(tree | seeds))


def planted():
    """Exhaust 2 layers x 2 vertices. Test void factors and the two rotations."""
    rate = F(1, 4)
    # Vertex labels 0,1 on layer zero and 2,3 on layer one.
    arcs = [(i, j) for i in range(4) for j in range(4) if i//2 != j//2]

    def edges(vertices):
        return frozenset(zip(vertices, vertices[1:]+vertices[:1]))

    cycles = [edges([i, j]) for i in (0, 1) for j in (2, 3)]
    cycles += [edges([0, j, 1, 5-j]) for j in (2, 3)]
    selected = [0, 0]
    planted_mass = [0, 0]
    for flags in product(range(2), repeat=len(arcs)):
        present = {e for e, f in zip(arcs, flags) if f}
        born = [c for c in cycles if c <= present]
        mass = rate**len(present) * (1-rate)**(len(arcs)-len(present))
        doubles = sum(len(c) == 4 for c in born)
        singles = [c for c in born if len(c) == 2]
        paired = sum(len({u for u, v in c | d}) == 4
                     for i, c in enumerate(singles) for d in singles[:i])
        planted_mass[0] += paired*mass
        planted_mass[1] += doubles*mass
        if len(born) == 1 and doubles:
            selected[1] += mass
        if len(born) == 2 and paired:
            selected[0] += mass
    for i in range(2):
        assert 0 < selected[i] < planted_mass[i]
        assert planted_mass[i] == F(2*2, 2) * rate**4
    # Ignoring competing cycles forces equal rates even on this tiny graph.
    assert selected[0] != selected[1]
    print("planted masses", *planted_mass, "after all competitors excluded", *selected)


if __name__ == "__main__":
    clocks()
    planted()
    dual_tests()
    pivots()
    triangular((4, 4, 6))
    triangular((4, 4, 4, 6))
