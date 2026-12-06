"""Independent finite integer checks for the walk bound, colouring and Haar projector."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import factorial

STEPS = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
ORIGIN = (0, 0, 0)


def check_walks():
    # Retain the last direction. No adjacency polynomials or binomial moments.
    frontier = {(step, direction): 1 for direction, step in enumerate(STEPS)}
    returns = []
    for length in range(2, 11):
        following = defaultdict(int)
        for (site, previous), count in frontier.items():
            for direction, step in enumerate(STEPS):
                if direction == (previous ^ 1):
                    continue
                end = tuple(a + b for a, b in zip(site, step))
                following[end, direction] += count
        frontier = following
        site_counts = defaultdict(int)
        for (site, _), count in frontier.items():
            site_counts[site] += count
        if length == 5:
            five_squared = sum(c*c for c in site_counts.values())
        if length % 2 == 0:
            returns.append(site_counts[ORIGIN])
    assert returns == [0, 24, 360, 6120, 114576]
    assert five_squared == 152406
    print("even rooted returns through ten:", *returns, "five-step squared sum:", five_squared)


def check_colours():
    offsets = (0, 1, 2)
    shifts = ((0, 2, 3), (2, 0, 1), (3, 1, 0))

    def colour(site, axis):
        value = offsets[axis]
        for bit, shift in zip(site, shifts[axis]):
            if bit % 2:
                value ^= shift
        return value

    for corner in product(range(2), repeat=3):
        for i, j in ((0, 1), (0, 2), (1, 2)):
            along_i, along_j = list(corner), list(corner)
            along_i[i] += 1
            along_j[j] += 1
            assert {colour(corner, i), colour(corner, j),
                    colour(along_i, j), colour(along_j, i)} == {0, 1, 2, 3}
    print("four distinct edge colours on each of 24 parity faces")


@cache
def pairings(indices):
    if not indices:
        return ((),)
    a = indices[0]
    return tuple(((a, b),) + rest for i, b in enumerate(indices[1:], 1)
                 for rest in pairings(indices[1:i] + indices[i+1:]))


def check_projectors():
    # For 2, 4 and 6 strands, form the unnormalized sum of singlet outer products.
    for pairs, dimension in ((1, 1), (2, 2), (3, 5)):
        size = 2**(2*pairs)
        matrix = [[0]*size for _ in range(size)]
        for matching in pairings(tuple(range(2*pairs))):
            entries = []
            for bits in range(size):
                value = 1
                for i, j in matching:
                    value *= ((bits >> j) & 1) - ((bits >> i) & 1)
                if value:
                    entries.append((bits, value))
            for i, vi in entries:
                for j, vj in entries:
                    matrix[i][j] += vi*vj
        denominator = factorial(pairs+1)
        assert sum(matrix[i][i] for i in range(size)) == denominator*dimension
        for i, row in enumerate(matrix):
            for j, column in enumerate(matrix):
                assert sum(a*b for a, b in zip(row, column)) == denominator*matrix[i][j]
    print("two-, four- and six-strand pairing sums: scaled projectors of ranks 1, 2, 5")


def check_margins():
    z, u, x = Q(101, 100), Q(4, 25), Q(9, 50)
    assert (z*Q(38, 195))**2 * Q(33, 50) < u*u
    assert z*Q(3, 5)/25 < u*u
    prefix = 2*sum(n*x**m for m, n in ((4, 24), (6, 360), (8, 6120), (10, 114576)))
    tail = Q(12, 5)*152406*x**10*(5*x)**2/(1-(5*x)**2)
    assert prefix + tail < Q(31, 200) < Q(1, 6) < Q(239, 1000)
    ladder = Q(9, 40)
    assert 3*(2*ladder)**4/(1-(2*ladder)**2) < Q(1, 6)
    prism = Q(11, 50)
    assert 20*prism**4 + Q(8, 3)*22*prism**4*(3*prism)**2/(1-(3*prism)**2) < Q(1, 6)
    assert Q(6, 5)*u*Q(9, 8) < prism
    print("rational strand, connected-walk, ladder and prism margins: pass")


if __name__ == "__main__":
    check_walks()
    check_colours()
    check_projectors()
    check_margins()
