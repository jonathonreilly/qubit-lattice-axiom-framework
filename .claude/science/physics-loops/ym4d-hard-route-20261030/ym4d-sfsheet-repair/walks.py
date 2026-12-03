"""Projected two-colour walk counts. Only aggregate counts are printed."""

from collections import Counter
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product


def colour(site, axis):
    shift = (0, 2, 3, 1)
    value = axis
    for other, coordinate in enumerate(site):
        if coordinate % 2:
            value ^= shift[axis ^ other]
    return value


def step(site, axis, sign, periods):
    point = list(site)
    point[axis] += sign
    if periods:
        point[axis] %= periods[axis]
    return tuple(point)


@lru_cache(maxsize=None)
def neighbours(node, periods):
    site, axis = node
    pair = colour(site, axis) // 2
    ends = []
    for other in range(4):
        if other == axis:
            continue
        for sign in (-1, 1):
            base = site if sign == 1 else step(site, other, -1, periods)
            boundary = ((base, axis), (step(base, other, 1, periods), axis),
                        (base, other), (step(base, axis, 1, periods), other))
            (opposite_colour,) = (edge for edge in boundary
                                  if edge != node and colour(*edge) // 2 == pair)
            ends.append(opposite_colour)
    assert len(set(ends)) == 6
    return tuple(ends)


def advance(arcs, periods):
    following = Counter()
    for (previous, node), value in arcs.items():
        for neighbour in neighbours(node, periods):
            if neighbour != previous:
                following[node, neighbour] += value
    return following


def check_polynomials_on_cover():
    # Each listed v, w or t exponent stands for both signs if it is nonzero.
    # Axis two follows from axis one by u -> 1/u and interchange of v and w.
    two = (
        [((-2, 0, 0, 0), 2), ((2, 0, 0, 0), 2), ((0, 0, 0, 4), 1)],
        [((-1, 1, 2, 0), 1), ((1, 1, 0, 2), 1)],
        [((-1, 2, 0, 1), 1), ((1, 0, 2, 1), 1)],
    )
    three = (
        [((-2, 0, 0, 2), 4), ((2, 0, 0, 2), 4), ((0, 0, 0, 6), 1),
         ((-2, 2, 2, 0), 1), ((0, 2, 2, 0), 2), ((2, 2, 2, 0), 1)],
        [((-1, 1, 0, 0), 1), ((-1, 1, 0, 4), 1), ((-1, 1, 4, 0), 1),
         ((-1, 3, 0, 0), 2), ((1, 1, 2, 2), 2), ((3, 1, 0, 0), 2)],
        [((-3, 2, 0, 1), 1), ((3, 0, 2, 1), 1), ((-1, 0, 2, 1), 4),
         ((1, 2, 0, 1), 4), ((-1, 0, 2, 3), 1), ((1, 2, 0, 3), 1)],
    )
    origin = ((0, 0, 0, 0), 0)
    paths = Counter({(origin, node): 1 for node in neighbours(origin, None)})
    for axis_zero, axis_one, axis_three in (two, three):
        paths = advance(paths, None)
        actual = Counter()
        for (_, (site, axis)), count in paths.items():
            midpoint = tuple(2 * value + (axis == i) - (i == 0)
                             for i, value in enumerate(site))
            actual[axis, midpoint] += count
        axis_two = [((-u, w, v, t), n) for (u, v, w, t), n in axis_one]
        expected = Counter()
        for axis, terms in enumerate((axis_zero, axis_one, axis_two, axis_three)):
            for (u, v, w, t), count in terms:
                for j, k, h in product({v, -v}, {w, -w}, {t, -t}):
                    expected[axis, (u, j, k, h)] += count
        assert actual == expected
    print('all two-step and three-step Laurent coefficients match the plaquette construction')


def check_short_paths():
    periods = (6, 6, 6, 6)
    origin = ((0, 0, 0, 0), 0)
    first = Counter({(origin, node): 1 for node in neighbours(origin, periods)})
    paths = advance(advance(first, periods), periods)
    endpoints = Counter()
    for (_, node), value in paths.items():
        endpoints[node] += value
    squares = [sum(n*n for (_, axis), n in endpoints.items() if axis == i)
               for i in range(4)]
    assert sum(endpoints.values()) == 150 and squares == [92, 58, 58, 144]

    cyclic = Counter()
    fourth_norm = 0
    for arc in first:
        forward = Counter({arc: 1})
        reverse = Counter({(arc[1], arc[0]): 1})
        for half_length in range(1, 5):
            forward = advance(forward, periods)
            reverse = advance(reverse, periods)
            cyclic[2 * half_length] += sum(
                count * reverse[b, a] for (a, b), count in forward.items())
        fourth_norm += sum(count**2 for count in forward.values())
    assert (cyclic[2], cyclic[4], cyclic[6], fourth_norm) == (0, 4, 170, 7110)
    print(f'three-step squared endpoint counts by axis: {squares}')
    print(f'cyclic words of lengths four and six: {cyclic[4]}, {cyclic[6]}')
    print(f'sum of squared four-transition row norms: {fourth_norm}')

    x = Q(3, 20)
    loop_sum = 2 * (cyclic[4] * x**4 + cyclic[6] * x**6
                    + fourth_norm * x**8 / (1 - 25*x*x))
    assert loop_sum == Q(4550823, 280000000) < Q(1, 60)
    assert x * (1 - Q(4, 125) - Q(3, 60)) == Q(1377, 10000) > Q(11, 80)
    root_bound = Q(1, 60) - 8 * x**4 * (1 - Q(20, 60))
    assert root_bound == Q(419, 30000) < Q(3, 200)
    print(f'selected-link loop bound: {loop_sum}')
    print(f'physical KP bound: {root_bound}')


if __name__ == '__main__':
    check_polynomials_on_cover()
    check_short_paths()
