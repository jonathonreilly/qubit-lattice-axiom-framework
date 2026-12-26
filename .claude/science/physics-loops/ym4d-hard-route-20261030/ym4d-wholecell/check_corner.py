"""Independent integer word and geometry diagnostic. No samples or external packages."""

from collections import Counter
from itertools import combinations, product
from math import factorial


def moved(site, direction, step=1):
    result = list(site)
    result[direction] += step
    return tuple(result)


def mul_unit(left, right):
    """Multiply signed i^a j^b. Move j past i, then square like units."""
    s, mask = left
    t, other = right
    a, b = mask & 1, mask >> 1
    c, d = other & 1, other >> 1
    phase = -1 if (b * c + a * c + b * d) % 2 else 1
    return s * t * phase, mask ^ other


def scalar_derivative(generators, order):
    # Leibniz for the ordered exponential product, with factorials cleared.
    total = 0
    for degrees in product(range(order + 1), repeat=len(generators)):
        if sum(degrees) != order:
            continue
        value = (1, 0)
        denominator = 1
        for generator, degree in zip(generators, degrees):
            denominator *= factorial(degree)
            for _ in range(degree):
                value = mul_unit(value, generator)
        if value[1] == 0:
            total += value[0] * (factorial(order) // denominator)
    return total


def square_word(base, first, second):
    return (
        (base, first, 1),
        (moved(base, first), second, 1),
        (moved(base, second), first, -1),
        (base, second, -1),
    )


def tree_entries(values):
    # Each entry stores the exponent on one single-colour line.
    # Keys record depth zero for the root and depth R for the first split.
    depth = len(values).bit_length() - 1
    entries = {}
    while len(values) > 1:
        for pair, left in enumerate(values[::2]):
            entries[depth, pair] = left
        values = [a + b for a, b in zip(values[::2], values[1::2])]
        depth -= 1
    entries[0, 0] = values[0]
    return entries


def check(side, sign):
    origin = (side - 2, side - 2, 0, 0)
    east = moved(origin, 0)
    north = moved(origin, 1)
    fields = {
        (origin, 0): (sign, 1),
        (east, 0): (-sign, 1),
        (east, 1): (1, 2),
        (north, 0): (1, 3),
    }
    ownership = Counter()
    cubic = Counter()
    multiplicities = Counter()
    # An incident base equals an active tail or lies one transverse step below it.
    near = range(side - 3, side)
    for base in product(near, near, (-1, 0), (-1, 0)):
        for first, second in combinations(range(4), 2):
            word = square_word(base, first, second)
            letters = []
            for tail, direction, orient in word:
                if (tail, direction) in fields:
                    edge_sign, unit = fields[tail, direction]
                    letters.append((orient * edge_sign, unit))
            if not letters:
                continue
            assert any(all(tail[axis] == 0 and direction != axis
                           for tail, direction, _ in word) for axis in (2, 3))
            quadrant = base[2] < 0, base[3] < 0
            ownership[quadrant] += len(letters)
            multiplicities[len(letters)] += 1
            assert scalar_derivative(letters, 2) == -len(letters)
            third = scalar_derivative(letters, 3)
            cubic[quadrant] += third
            assert third == (6 * sign if (base, first, second) == (origin, 0, 1) else 0)

    quadrants = [(False, False), (True, False), (False, True), (True, True)]
    assert [ownership[q] for q in quadrants] == [16, 4, 4, 0]
    assert [cubic[q] for q in quadrants] == [6 * sign, 0, 0, 0]
    assert multiplicities == {1: 19, 2: 1, 3: 1}
    depth = side.bit_length() - 1
    line_patterns = [(sign, -sign), (1, 0), (1, 0)]
    counts = Counter()
    for pair in line_patterns:
        entries = tree_entries([0] * (side - 2) + list(pair))
        counts.update(level for (level, _), power in entries.items() if power != 0)
    assert counts == {0: 2, depth: 3}


if __name__ == "__main__":
    for side in (8, 16, 32):
        for sign in (-1, 1):
            check(side, sign)
        print(f"N={side}: both signs; incidence 16,4,4,0; cubic +1/-1; 2 roots and 3 finest details")
