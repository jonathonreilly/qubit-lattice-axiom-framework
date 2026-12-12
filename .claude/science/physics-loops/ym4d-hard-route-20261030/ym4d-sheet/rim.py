"""Construct the one-sided square on a transverse torus and contract its Haar tensors.

Face vertices, not a preassigned monodromy, determine both calculations.
Only summaries are printed. All contractions use integers or fractions.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import factorial


class Parities:
    def __init__(self, size):
        self.parent = list(range(size))
        self.offset = [0] * size

    def find(self, i):
        if self.parent[i] != i:
            root, bit = self.find(self.parent[i])
            self.offset[i] ^= bit
            self.parent[i] = root
        return self.parent[i], self.offset[i]

    def join(self, i, j, bit=0):
        u, first = self.find(i)
        v, second = self.find(j)
        if u == v:
            if first ^ second != bit:
                raise ValueError("inconsistent index contraction")
        else:
            self.parent[u] = v
            self.offset[u] = first ^ second ^ bit


def square(z, w, periods):
    m, n = periods
    return tuple(((z + dz) % m, (w + dw) % n) for dz, dw in ((0, 0), (1, 0), (1, 1), (0, 1)))


def sides(face):
    return list(zip(face, face[1:] + face[:1]))


def boundary(cells, periods):
    edges = Counter(tuple(sorted(edge)) for z, w in cells for edge in sides(square(z, w, periods)))
    return [edge for edge, count in edges.items() if count == 1]


def witness(periods, compact=False):
    m, n = periods
    a, b, c, d = (0, 0), (1, 0), (1, 1), (0, 1)
    z_cells = {(z % m, w % n) for z in (-1, 0) for w in (0, 1)}
    w_cells = {(z % m, w % n) for z in (0, 1) for w in (-1, 0)}
    region = z_cells ^ w_cells
    faces = []
    for path, cells in (((a, b, c), z_cells), ((a, d, c), w_cells)):
        for u, v in zip(path, path[1:]):
            for i, j in boundary(cells, periods):
                faces.append((u + i, v + i, v + j, u + j))
    cells = ({(z % m, w % n) for z, w in product(range(-2, 3), repeat=2)}
             if compact else set(product(range(m), range(n))))
    for z, w in sorted(cells):
        base = a if (z, w) in region else c
        faces.append(tuple(base + vertex for vertex in square(z, w, periods)))
    if compact:
        tip = (2, 1)
        for i,j in boundary(cells, periods):
            faces.append((c+i, tip+i, tip+j, c+j))
        for z,w in sorted(cells):
            faces.append(tuple(tip+vertex for vertex in square(z,w,periods)))
    middle = tuple(base + (0, 0) for base in (a, b, c, d))
    assert len({frozenset(f) for f in faces + [middle]}) == len(faces) + 1
    return faces, middle


def occurrences(faces):
    at = defaultdict(list)
    for f, face in enumerate(faces):
        for j, (u, v) in enumerate(sides(face)):
            i, k = 4*f + j, 4*f + (j+1) % 4
            if u < v:
                at[u, v].append((i, k, 1))
            else:
                at[v, u].append((k, i, -1))
    return at


def exact_haar(faces, middle):
    at = occurrences(faces)
    rim = [tuple(sorted(e)) for e in sides(middle)]
    assert all(len(slots) == 2 for slots in at.values())
    sets = Parities(4 * len(faces))
    signs = []
    marked = []
    for e, slots in at.items():
        if e in rim:
            for i, j, direction in slots:
                sets.join(i, j)
                if e == rim[0]:
                    marked.append((i, direction))
            continue
        (a, b, s), (c, d, t) = slots
        flip = int(s == t)
        sets.join(a, c, flip)
        sets.join(b, d, flip)
        if flip:
            signs.extend((a, b))

    # After fixing a spanning tree on the rim, the remaining link is diagonal
    # with entries z and z^-1. Sum each free binary index on its circuit.
    signs_at = Counter()
    exponents = Counter()
    coefficient = 1
    for i in signs:
        root, parity = sets.find(i)
        coefficient *= (-1)**parity
        signs_at[root] += 1
    for i, direction in marked:
        root, parity = sets.find(i)
        exponents[root] += direction * (-1)**parity
    poly = {0: coefficient}
    for root in {sets.find(i)[0] for i in range(len(sets.parent))}:
        exp = exponents[root]
        next_poly = Counter()
        for k, value in poly.items():
            next_poly[k + exp] += value
            next_poly[k - exp] += value * (-1)**signs_at[root]
        poly = {k: v for k, v in next_poly.items() if v}
    assert set(poly) == {-2, 2} and poly[-2] == poly[2]
    mult = Counter()
    for k, coefficient in poly.items():
        for j in (-2, 0, 2):
            mult[k+j] += coefficient
    weyl_integral = mult[0] - Fraction(mult[-2] + mult[2], 2)
    regular_edges = len(at) - 4
    return abs(weyl_integral) / 2**regular_edges


def sheet_rhs(faces, middle):
    tiles = faces + [middle, middle]
    at = occurrences(tiles)
    rim = [tuple(sorted(e)) for e in sides(middle)]
    hist = Counter()
    for bits in product((0, 1), repeat=4):
        sets = Parities(4*len(tiles))
        for edge, slots in at.items():
            if edge in rim:
                bit = bits[rim.index(edge)]
                pairs = ((slots[0], slots[2+bit]), (slots[1], slots[3-bit]))
            else:
                assert len(slots) == 2
                pairs = [(slots[0], slots[1])]
            for (a, b, _), (c, d, _) in pairs:
                sets.join(a, c)
                sets.join(b, d)
        vertices = len({sets.find(i)[0] for i in range(len(sets.parent))})
        hist[vertices] += 1
    normalization = 2**(len(at)-4) * factorial(3)**4
    return Fraction(sum(n * 2**v for v, n in hist.items()), normalization), sorted(hist.items())


def main():
    for periods, compact in (((26, 26), False), ((26, 28), False), ((26, 26), True)):
        faces, middle = witness(periods, compact)
        haar = exact_haar(faces, middle)
        bound, hist = sheet_rhs(faces, middle)
        assert bound / haar == Fraction(80, 81)
        print("transverse periods", periods, "compact" if compact else "torus cap",
              "fundamental faces", len(faces), "vertex histogram", hist, "sheet/Haar", bound / haar)
        if compact:
            print("compact Haar integral and proposed bound", haar, bound)


if __name__ == "__main__":
    main()
