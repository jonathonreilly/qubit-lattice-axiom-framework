"""Count edge-degree-two sheets on Z^4 through a fixed plaquette, F <= 14.

Enumerate translation classes by slicing their tight bounding box perpendicular
to an axis of maximum width. No open-edge growth or source enumeration is used.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
import resource
import signal
import sys

MAX_AREA = 14


def shift(base, axis):
    return tuple(x + (i == axis) for i, x in enumerate(base))


def boundary(cell):
    base, directions = cell
    for axis in directions:
        side = tuple(i for i in directions if i != axis)
        yield base, side
        yield shift(base, axis), side


def positions(width, dim, directions):
    return product(*(range(width + (i not in directions)) for i in range(dim)))


def cells(width, dim, rank):
    for directions in combinations(range(dim), rank):
        for base in positions(width, dim, directions):
            yield base, directions


def normalized(faces):
    offsets = [min(base[i] for base, _ in faces) for i in range(4)]
    return frozenset((tuple(x - lo for x, lo in zip(base, offsets)), axes)
                     for base, axes in faces)


def regular_connected(faces):
    rims = defaultdict(list)
    for face in faces:
        for edge in boundary(face):
            rims[edge].append(face)
    if any(len(pair) != 2 for pair in rims.values()):
        return False
    seen = set()
    todo = [next(iter(faces))]
    while todo:
        face = todo.pop()
        if face in seen:
            continue
        seen.add(face)
        for edge in boundary(face):
            todo.extend(other for other in rims[edge] if other not in seen)
    return len(seen) == len(faces)


def record(faces, shapes, rotate_slice):
    units = 1 if sys.platform == "darwin" else 1024
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * units > 2 * 1024**3:
        raise MemoryError("sheet recount exceeded the workspace memory budget")
    if not regular_connected(faces):
        return
    for axis in (range(4) if rotate_slice else [3]):
        permutation = [i for i in range(4) if i != axis] + [axis]
        transformed = [(tuple(base[permutation.index(i)] for i in range(4)),
                        tuple(sorted(permutation[i] for i in directions)))
                       for base, directions in faces]
        shapes.add(normalized(transformed))


def unit_box(shapes):
    # The sum of all eight facet boundaries vanishes. Omit the last generator.
    cycles = [frozenset()]
    for facet in list(cells(1, 4, 3))[:-1]:
        shell = frozenset(boundary(facet))
        cycles.extend([cycle ^ shell for cycle in cycles])
    for cycle in cycles:
        if 0 < len(cycle) <= MAX_AREA:
            record(cycle, shapes, False)


def slice_box(width, shapes):
    squares = list(cells(width, 3, 2))
    square_id = {cell: i for i, cell in enumerate(squares)}
    edges = list(cells(width, 3, 1))
    edge_id = {cell: i for i, cell in enumerate(edges)}
    rims = [sum(1 << edge_id[e] for e in boundary(p)) for p in squares]
    layers = range(width + 1)
    pair_levels = list(combinations(layers, 2))
    allowance = MAX_AREA - 4 * width

    def check(horizontal):
        # Vertical section in slab i is the boundary of the cumulative
        # horizontal 2-chain up to level i, taken modulo two.
        sections = [0] * width
        for index, level in horizontal:
            for slab in range(level, width):
                sections[slab] ^= rims[index]
        if any(section == 0 for section in sections):
            return
        if len(horizontal) + sum(section.bit_count() for section in sections) > MAX_AREA:
            return
        faces = [(squares[i][0] + (t,), squares[i][1]) for i, t in horizontal]
        for slab, section in enumerate(sections):
            while section:
                bit = section & -section
                base, direction = edges[bit.bit_length() - 1]
                faces.append((base + (slab,), direction + (3,)))
                section ^= bit
        record(faces, shapes, True)

    # Zero projected cycle. Up to area 14 each projected square occurs twice:
    # three levels at width two, at most two horizontal faces at width three.
    for count in range(1, allowance // 2 + 1):
        for indices in combinations(range(len(squares)), count):
            for pairs in product(pair_levels, repeat=count):
                check([(i, level) for i, pair in zip(indices, pairs) for level in pair])

    # A nonzero projected cycle needs six faces. At equality it is a unit shell.
    if allowance >= 6:
        for cube in cells(width, 3, 3):
            indices = [square_id[face] for face in boundary(cube)]
            for heights in product(layers, repeat=6):
                check(list(zip(indices, heights)))


if __name__ == "__main__":
    signal.alarm(55)
    shapes = set()
    unit_box(shapes)
    slice_box(2, shapes)
    slice_box(3, shapes)
    by_width = defaultdict(Counter)
    for shape in shapes:
        width = max(max(base[i] + (i in axes) for base, axes in shape) for i in range(4))
        by_width[width][len(shape)] += 1
    counts = Counter(len(shape) for shape in shapes)
    areas = range(6, MAX_AREA + 1, 2)
    print("F", *areas)
    for width in sorted(by_width):
        print("translation classes with width", width, *(by_width[width][f] for f in areas))
    assert all(f * n % 6 == 0 for f, n in counts.items())
    print("rooted at a fixed plaquette", *(f * counts[f] // 6 for f in areas))
