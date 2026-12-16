"""Finite geometry and exact local-event checks for LF29."""
from collections import Counter
from fractions import Fraction
from itertools import product


def shift(vertex, axis, step):
    out = list(vertex)
    out[axis] += step
    return tuple(out)


def line(u, v):
    return tuple(sorted((u, v)))


def square(base, i, j):
    return (base, *sorted((i, j)))


def edge_boundary(face):
    base, i, j = face
    a, b = shift(base, i, 1), shift(base, j, 1)
    d = shift(a, j, 1)
    return {line(base, a), line(a, d), line(d, b), line(b, base)}


def mod2(family):
    chain = set()
    for member in family:
        chain ^= member
    return chain


def boundary(faces):
    return mod2(edge_boundary(f) for f in faces)


def project_and_fill(chain, root):
    """Contract axis 0 (time) first, then contract each spatial axis."""
    fill = set()
    for axis in range(4):
        projected = set()
        for u, v in chain:
            if u[axis] != v[axis]:
                continue
            direction, = [i for i in range(4) if u[i] != v[i]]
            delta = root[axis] - u[axis]
            projected ^= {line(shift(u, axis, delta), shift(v, axis, delta))}
            for a in range(min(delta, 0), max(delta, 0)):
                fill ^= {square(shift(u, axis, a), direction, axis)}
        chain = projected
    assert not chain
    return fill


def mask(objects, index):
    return sum(1 << index[item] for item in objects)


def cube_cycles():
    # A spanning tree points from each nonzero vertex toward the origin.
    vertices = list(product((0, 1), repeat=4))
    edges = [line(v, shift(v, i, 1)) for v in vertices for i in range(4)
             if not v[i]]
    eindex = {e: i for i, e in enumerate(edges)}
    paths = {vertices[0]: set()}
    tree = set()
    for v in vertices[1:]:
        parent = shift(v, v.index(1), -1)
        e = line(parent, v)
        tree.add(e)
        paths[v] = paths[parent] ^ {e}
    fundamental = [paths[u] ^ paths[v] ^ {(u, v)}
                   for u, v in edges if (u, v) not in tree]
    assert len(fundamental) == len(edges) - len(vertices) + 1 == 17
    fills = [project_and_fill(c, vertices[0]) for c in fundamental]
    squares = sorted(set.union(*fills))
    sindex = {f: i for i, f in enumerate(squares)}
    # Encode actual square boundaries independently from the chain generator.
    atoms = [(mask(c, eindex), mask(f, sindex), mask(boundary(f), eindex))
             for c, f in zip(fundamental, fills)]
    times = mask([f for f in squares if f[1] == 0], sindex)
    space = mask([e for e in edges if e[0][0] == e[1][0]], eindex)
    chain = fill = bdry = 0
    equalities = 0
    for k in range(1, 1 << len(atoms)):  # binary-reflected Gray walk
        i = (k & -k).bit_length()-1
        c, f, b = atoms[i]
        chain ^= c
        fill ^= f
        bdry ^= b
        assert chain and bdry == chain
        left, right = (fill & times).bit_count(), (chain & space).bit_count()
        assert left <= right
        equalities += left == right
    assert equalities
    print("nonempty unit 4-cube cycles, section equalities:", k, equalities)


def translated_rectangles():
    # Sections through a time seam. Choose origin so the interval crosses 0.
    count = 0
    for height, width, i in product(range(1, 9), range(1, 10), range(1, 4)):
        root = (-1, 0, 0, 0)
        faces = {square(shift(shift(root, 0, a), i, b), 0, i)
                 for a in range(height) for b in range(width)}
        chain = boundary(faces)
        p = len(chain)+1
        assert len(chain) == 2*(height+width)
        fill = project_and_fill(chain, root)
        assert boundary(fill) == chain
        sections = Counter(u[0] % p for u, a, b in fill if a == 0)
        assert len(sections) == height and max(sections.values()) == width
        count += 1
    # Adding a closed 3-cube shell preserves the boundary and breaks the
    # footprint estimate for an unrestricted choice of filling.
    base = (0, 0, 0, 0)
    shell = {square(shift(base, i, side), *(j for j in range(3) if i != j))
             for i in range(3) for side in (0, 1)}
    small = {square((0, 2, 0, 0), 0, 1)}
    altered = small ^ shell
    assert boundary(altered) == boundary(small)
    assert sum(i == 0 for u, i, j in altered) > len(boundary(small))
    print("translated seam rectangles, shell negative control:", count, "passed")


def corner_model():
    # Column bits a,b, row bits d,e and four independent corner bits
    # c_{00},c_{10},c_{01},c_{11}. Reflection exchanges columns or rows.
    # Along x, yz depends only on rows and the other fluxes XOR columns.
    # Along y, xz depends only on columns and the other fluxes XOR rows.
    cases = 0
    for den in (2, 3, 5, 11, 31):
        means = Counter()
        for bits in product((0, 1), repeat=8):
            a, b, d, e, s, t, u, v = bits
            weight = Fraction((den-1)**bits.count(0), den**8)
            z = (a == b and d == e and not (s ^ t ^ u ^ v))
            means["mass"] += weight
            means["zero"] += weight*z
            means["half"] += weight*a
            means["half2zero"] += weight*a*b*z
            values = [Fraction(1+i+2*j+3*k, 7) for i, j, k in
                      [(a, d, s), (b, d, t), (a, e, u), (b, e, v)]]
            x, y, w, r = values
            means["quarter"] += weight*x
            means["fourzero"] += weight*x*y*w*r*z
            means["onezero"] += weight*x*z
        assert means["mass"] == 1
        assert means["zero"] >= Fraction(1, 8)
        assert means["half2zero"] >= means["half"]**2/8
        assert means["onezero"] >= means["fourzero"] >= means["quarter"]**4/16
        cases += 1
    # A rare column event with xz=0 forces another rare column. It cannot
    # be treated as a common-cut event by these identities alone.
    assert means["half2zero"] < means["half"]/8
    # A deterministic XOR offset is reflection symmetric but fails the
    # triangle for every choice of three halves.
    for i, j, k in product((0, 1), repeat=3):
        assert (i ^ j ^ 1) ^ (i ^ k ^ 1) ^ (j ^ k ^ 1)
    print("exact corner laws, linear and offset controls:", cases, "passed")


if __name__ == "__main__":
    cube_cycles()
    translated_rectangles()
    corner_model()
