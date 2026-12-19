"""Exact diagnostics for a planar component with a hole and for outer walks."""

from itertools import permutations


def check_annulus() -> None:
    """Sew eight faces as a transfer matrix and compare with group convolution."""
    group = list(permutations(range(3)))
    product = [
        [group.index(tuple(left[i] for i in right)) for right in group]
        for left in group
    ]
    identity = group.index((0, 1, 2))
    inverse = [row.index(identity) for row in product]
    states = range(len(group))

    def word(*elements: int) -> int:
        result = identity
        for element in elements:
            result = product[result][element]
        return result

    # A positive central integer weight on the noncommutative group S_3.
    weight = [
        6 if g == identity else 2 if g == inverse[g] else 1 for g in states
    ]
    outer = (1, 2, 4, 0, 3, 1, 5, 2)
    inner = (3, 1, 0, 5, 1, 4, 2, 2)
    transfer = [[int(i == j) for j in states] for i in states]
    convolution = [int(i == identity) for i in states]
    outer_word = inner_word = identity

    for a, b in zip(outer, inner):
        face = [
            [weight[word(a, j, inverse[b], inverse[i])] for j in states]
            for i in states
        ]
        transfer = [
            [sum(transfer[i][k] * face[k][j] for k in states) for j in states]
            for i in states
        ]
        convolution = [
            sum(convolution[k] * weight[product[inverse[k]][g]] for k in states)
            for g in states
        ]
        outer_word = product[outer_word][a]
        inner_word = product[inner_word][b]

    for start in states:
        for end in states:
            boundary_word = word(outer_word, end, inverse[inner_word], inverse[start])
            assert transfer[start][end] == convolution[boundary_word]
    assert outer_word != identity and inner_word != identity
    print("S_3 annulus: all 36 seam pairs agree by transfer and convolution.")


def neighbours(cell: tuple[int, int]) -> tuple[tuple[int, int], ...]:
    x, y = cell
    return ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))


def flood(start: tuple[int, int], permitted: set[tuple[int, int]]) -> set[tuple[int, int]]:
    reached = {start}
    pending = [start]
    while pending:
        for cell in neighbours(pending.pop()):
            if cell in permitted and cell not in reached:
                reached.add(cell)
                pending.append(cell)
    return reached


def check_outer_walks() -> None:
    cells = [(x, y) for x in range(3) for y in range(3)]
    padded = {(x, y) for x in range(-1, 4) for y in range(-1, 4)}
    count = holes = 0
    for mask in range(1, 1 << len(cells)):
        shape = {cell for k, cell in enumerate(cells) if mask & (1 << k)}
        if flood(next(iter(shape)), shape) != shape:
            continue
        exterior = flood((-1, -1), padded - shape)
        holes += bool(padded - exterior - shape)
        endpoints: dict[tuple[int, int], set[tuple[int, int]]] = {}
        for x, y in shape:
            edges = (
                ((x, y), (x, y + 1)),
                ((x + 1, y), (x + 1, y + 1)),
                ((x, y), (x + 1, y)),
                ((x, y + 1), (x + 1, y + 1)),
            )
            for outside, (a, b) in zip(neighbours((x, y)), edges):
                if outside in exterior:
                    endpoints.setdefault(a, set()).add(b)
                    endpoints.setdefault(b, set()).add(a)
        stack = [next(iter(endpoints))]
        reached = set(stack)
        while stack:
            fresh = endpoints[stack.pop()] - reached
            stack.extend(fresh)
            reached.update(fresh)
        assert reached == set(endpoints)
        for axis in (0, 1):
            assert min(p[axis] for p in reached) == min(p[axis] for p in shape)
            assert max(p[axis] for p in reached) == 1 + max(p[axis] for p in shape)
        count += 1
    assert holes > 0
    print(f"Outer boundaries: {count} connected face sets, including {holes} with holes.")


if __name__ == "__main__":
    check_annulus()
    check_outer_walks()
