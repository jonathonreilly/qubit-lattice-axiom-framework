"""Independent, exact inventory of intersecting six-edge lattice polygons."""

from collections import Counter

STEPS = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))


def subtract(p, q):
    return tuple(a - b for a, b in zip(p, q))


def translation_type(walk):
    first = min(walk)
    index = walk.index(first)
    rooted = walk[index:] + walk[:index]
    rooted = tuple(subtract(p, first) for p in rooted)
    return min(rooted, rooted[:1] + rooted[:0:-1])


def six_edge_shapes():
    shapes = set()

    def visit(walk):
        last = walk[-1]
        distance = sum(abs(a) for a in last)
        if len(walk) == 6:
            if distance == 1:
                shapes.add(translation_type(walk))
            return
        if distance > 7 - len(walk):
            return
        for step in STEPS:
            point = tuple(a + b for a, b in zip(last, step))
            if point not in walk:
                visit(walk + (point,))

    visit(((0, 0, 0),))
    return shapes


def main():
    shapes = six_edge_shapes()
    # A translate of Q meets P exactly when its translation vector is p - q.
    degrees = Counter(
        sum(len({subtract(p, q) for p in root for q in shape}) for shape in shapes)
        for root in shapes
    )
    print(f"{len(shapes)} translation types")
    for degree, multiplicity in sorted(degrees.items()):
        print(f"{multiplicity} types meet {degree} polygons each")
    if not degrees or min(degrees) < 459:
        raise SystemExit("the lower bound in the note failed")


if __name__ == "__main__":
    main()
