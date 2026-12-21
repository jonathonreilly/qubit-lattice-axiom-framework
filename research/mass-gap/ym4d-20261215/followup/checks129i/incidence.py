"""UC129i and SC129i geometry on small ordinary four-tori and Q8 gauge checks."""
from collections import Counter
from itertools import combinations, product
import sys

from corner import budget


def step(x, axis, dims, split=False):
    y = list(x)
    d = dims[axis]//2 if split and axis == 1 else dims[axis]
    y[axis] += 1 if (y[axis]+1) % d else 1-d
    return tuple(y)


def face(x, a, b, dims, split=False):
    return ((x, a), (step(x, a, dims, split), b),
            (step(x, b, dims, split), a), (x, b))


def inspect(dims):
    n, width, ny, nz = dims
    length = width//2
    sites = list(product(*map(range, dims)))
    planes = (length-1, width-1)
    marks = [x for x in sites if x[1] == length-1
             and x[0] % 2 == x[2] % 2 == x[3] % 2 == 0]
    marked = [face(x, 1, 2, dims) for x in marks]
    picked = {p[1] for p in marked}
    endpoints = {y for x, i in picked for y in (x, step(x, i, dims))}
    assert len(picked) == n*ny*nz//8 and len(endpoints) == 2*len(picked)
    affected = Counter()
    for p in marked:
        assert all(x[1] < length for x, _ in (p[0], p[2], p[3]))
        assert p[1][0][1] == length
    for a, b in combinations(range(4), 2):
        copies = Counter()
        for x in sites:
            f, g = (face(x, a, b, dims, cut) for cut in (False, True))
            assert len(picked.intersection(f)) <= 1
            assert len(set(f)) == len(set(g)) == 4
            if f != g:
                delta = [i for i in range(4) if f[i] != g[i]]
                assert len(delta) == 1 and 1 in (a, b) and x[1] in planes
                i = delta[0]
                (y, c), (z, d) = f[i], g[i]
                assert c == d != 1 and {y[1], z[1]} == {0, length}
                assert y[0] == z[0] and y[2:] == z[2:]
                affected[c] += 1
            # Unit cubes containing this plaquette, calculated by reflection.
            origin = x
            for axis in range(4):
                if axis not in (a, b) and x[axis] % 2:
                    origin = step(origin, axis, dims)
            copies[origin] += 1
        assert set(copies.values()) == {4}
    assert affected == {i: 2*n*ny*nz for i in (0, 2, 3)}
    return len(marked)


def mul(a, b):
    # Signed indices 1,i,j,k of the quaternion subgroup.
    table = ((1, 2, 3, 4), (2, -1, 4, -3),
             (3, -4, -1, 2), (4, 3, -2, -1))
    return (1 if a*b > 0 else -1)*table[abs(a)-1][abs(b)-1]


def gauge():
    group = (-4, -3, -2, -1, 1, 2, 3, 4)

    def inv(a):
        return a if abs(a) == 1 else -a

    def loop(v):
        a, b, c, d = v
        return mul(mul(a, b), inv(mul(d, c)))

    for n, slots in enumerate(product(group, repeat=4)):
        a, b, c, d = slots
        # Original target vertex acts both on the crossing and outgoing slot.
        # Under the changed incidence only the second slot uses that vertex.
        actual = {loop((mul(a, inv(g)), mul(g, b), c, d)) for g in group}
        split = {loop((a, mul(g, b), c, d)) for g in group}
        assert actual == {loop(slots)} and split == set(group)
    return n+1


if __name__ == "__main__":
    budget()
    for box in ((4, 8, 4, 4), (6, 12, 4, 8), (8, 8, 10, 6)):
        print(box, "marked", inspect(box), "incidences and reflection counts passed")
        budget()
    print(gauge(), "quaternion words distinguished the two gauge actions")
    print("nice, peak RSS bytes", budget(), file=sys.stderr)
