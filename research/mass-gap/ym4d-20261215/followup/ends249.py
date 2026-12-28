"""EW249 exact finite controls. No simulation of Wilson trajectories."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def mul(a, b):
    r, x, y, z = a
    s, u, v, w = b
    return (r*s-x*u-y*v-z*w, r*u+x*s+y*w-z*v,
            r*v-x*w+y*s+z*u, r*w+x*v-y*u+z*s)


def conj(a):
    return (a[0], -a[1], -a[2], -a[3])


# A quaternion and its first derivative in an independent perturbation.
one = (1, 0, 0, 0)
zero = (0, 0, 0, 0)


def path(*factors):
    q, dq = one, zero
    for a, da in factors:
        q, dq = mul(q, a), plus(mul(q, da), mul(dq, a))
    return q, dq


def inverse(pair):
    return tuple(map(conj, pair))


def perturb(i):
    return one, (0, i % 7 - 2, i*i % 11 - 4, i % 5 - 3)


def score():
    # A noncentral unit quaternion with a non-involutive adjoint.
    root = (F(1, 2), F(1, 2), -F(1, 2), F(1, 2))
    a = [perturb(i+3) for i in range(4)]
    b = [perturb(i+20) for i in range(4)]
    q = [path(perturb(i+11), (root, zero)) for i in range(4)]
    mixed = zero
    for i in range(4):
        face, derivative = path(a[i], q[(i+1) % 4],
                                inverse(b[i]), inverse(q[i]))
        assert face == one
        mixed = plus(mixed, derivative)
    u, v = path(*a)[1], path(*b)[1]
    rotated = mul(mul(root, v), conj(root))
    assert mixed == plus(u, neg(rotated))
    assert mixed != plus(u, rotated)
    assert mixed != plus(u, neg(mul(mul(conj(root), v), root)))
    assert mixed != plus(plus(u, neg(rotated)), q[1][1])


def coverage():
    # Deleted edges of interior squares leave a connected graph.
    L = 16
    vertices = set(product(range(L), repeat=2))
    cuts = set()
    for i, j in product(range(2, L-3, 4), repeat=2):
        cycle = [(i, j), (i+1, j), (i+1, j+1), (i, j+1)]
        for x, y in zip(cycle, cycle[1:]+cycle[:1]):
            cuts.add(frozenset([x, y]))
    seen = {(0, 0)}
    stack = list(seen)
    while stack:
        x = stack.pop()
        for step in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            y = plus(x, step)
            if y in vertices-seen and frozenset([x, y]) not in cuts:
                seen.add(y)
                stack.append(y)
    assert seen == vertices
    # Four coincident lists, up to one bad cell per list.
    all_cells = set(product(range(5), repeat=2))
    for removed in combinations(all_cells, 4):
        rows, cols = map(set, zip(*removed))
        kept = {(x, y) for x, y in all_cells if x not in rows or y not in cols}
        assert len(kept) >= 25-4**2 and not kept.intersection(removed)
        intact_rows = {i for i in range(5) if all((i, j) in kept for j in range(5))}
        intact_cols = {j for j in range(5) if all((i, j) in kept for i in range(5))}
        assert intact_rows and intact_cols
        assert all(x in intact_rows or y in intact_cols for x, y in kept)
    # Five bad diagonal cells destroy all intact rows and columns.
    diagonal = {(i, i) for i in range(5)}
    assert not any(all((i, j) not in diagonal for i in range(5)) for j in range(5))
    assert not any(all((i, j) not in diagonal for j in range(5)) for i in range(5))


def gluing():
    # Space circle with three sites and two time layers.
    n = 3
    for bits in product((-1, 1), repeat=2*n+1):
        seam = [bits[0], 1, 1]
        h = [bits[1:4], bits[4:]]
        spatial = [[seam[x] * r[x] * r[(x+1) % n] for x in range(n)] for r in h]
        temporal = [h[0][x]*h[1][x] for x in range(n)]

        def curls():
            return [spatial[0][i]*spatial[1][i]*temporal[i]*temporal[(i+1) % n]
                    for i in range(n)]

        assert curls() == [1]*n
        assert prod(spatial[0]) == prod(spatial[1]) == bits[0]
        spatial[1][1] *= -1
        assert prod(curls()) == -1
        assert prod(spatial[0]) != prod(spatial[1])


def disclosure():
    # Enumerate the interior increments, conditioning on a known end sign.
    for r, n in [(F(4, 5), 5), (F(24, 25), 5)]:
        p = sum(prod((1+r*x)/2 for x in seq)
                for seq in product((-1, 1), repeat=n) if prod(seq) == 1)
        assert p*(1-p) == (1-r**(2*n))/4 > 0
        weights = {1: p, -1: 1-p}
        for k in (2, 4):
            shared = {seq: weights[seq[0]] if len(set(seq)) == 1 else F(0)
                      for seq in product((-1, 1), repeat=k)}
            independent = {seq: prod(weights[x] for x in seq) for seq in shared}
            assert sum(shared.values()) == sum(independent.values()) == 1
            assert sum(w for seq, w in shared.items() if seq[0] != seq[1]) == 0
            assert sum(w for seq, w in independent.items() if seq[0] != seq[1]) == 2*p*(1-p)
            for seq, w in shared.items():
                if w:
                    assert w / independent[seq] == w**(1-k)


if __name__ == "__main__":
    score()
    coverage()
    gluing()
    disclosure()
    print("EW249 exact controls passed")
