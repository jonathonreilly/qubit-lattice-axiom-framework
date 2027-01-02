"""Count induced spheres through rank 20, modulo translations only.

The slab lemma in the note supplies the two finite boxes. For width two
its equality case also fixes the three layer sizes at (7, 6, 7).
"""

from collections import Counter, defaultdict
from itertools import combinations, product


def connected(vertices, edges):
    if not vertices:
        return False
    neighbors = defaultdict(set)
    for x, y in edges:
        neighbors[x].add(y)
        neighbors[y].add(x)
    visited = set()
    todo = [min(vertices)]
    while todo:
        x = todo.pop()
        if x not in visited:
            visited.add(x)
            todo.extend(neighbors[x] - visited)
    return visited == vertices


def square_table(shape):
    table = []
    strides = [1]
    for extent in shape[:-1]:
        strides.append(strides[-1] * extent)
    for base in product(*(range(n) for n in shape)):
        a = sum(u * v for u, v in zip(base, strides))
        for i, j in combinations(range(4), 2):
            if base[i] + 1 == shape[i] or base[j] + 1 == shape[j]:
                continue
            corners = (a, a + strides[i], a + strides[i] + strides[j], a + strides[j])
            table.append((sum(1 << v for v in corners), corners))
    return table


def is_sphere(mask, squares):
    vertices = {v for v in range(mask.bit_length()) if mask >> v & 1}
    faces = [corners for bits, corners in squares if mask & bits == bits]
    if len(vertices) != len(faces) + 2:
        return False
    edge_counts = Counter()
    links = defaultdict(list)
    for face in faces:
        for i, v in enumerate(face):
            before = face[i - 1]
            after = face[(i + 1) % 4]
            edge_counts[tuple(sorted((v, after)))] += 1
            links[v].append((before, after))
    if any(n != 2 for n in edge_counts.values()) or not connected(vertices, edge_counts):
        return False
    for v in vertices:
        rays = {w for pair in links[v] for w in pair}
        if not connected(rays, links[v]):
            return False
    return True


def main():
    squares = square_table((2, 2, 2, 2))
    assert len(squares) == 24
    # Calibrate on the eight corners of one specified facet and its puncture.
    assert is_sphere(255, squares) and not is_sphere(127, squares)
    upper_facets = [sum(1 << v for v in range(16) if v & axis) for axis in (1, 2, 4, 8)]
    counts = Counter()
    for mask in range(1, 1 << 16):
        # Coordinate minima must all be zero. This retains each translate once.
        if any(mask & upper == mask for upper in upper_facets):
            continue
        if is_sphere(mask, squares):
            counts[mask.bit_count()] += 1
    squares = square_table((2, 2, 2, 3))
    middle = [sum(1 << v for v in choice) for choice in combinations(range(8), 6)]
    ends = [255 ^ (1 << v) for v in range(8)]
    for bottom, center, top in product(ends, middle, ends):
        if is_sphere(bottom | center << 8 | top << 16, squares):
            counts[20] += 4  # unique axis of span two
    print("rank 1..20:", *(counts[k] for k in range(1, 21)))


if __name__ == "__main__":
    main()
