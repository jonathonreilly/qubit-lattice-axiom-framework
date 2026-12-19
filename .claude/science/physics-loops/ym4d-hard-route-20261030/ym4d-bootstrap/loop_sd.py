"""Exact order-four SU(2) loop equations on the 26^4 torus. Python standard library."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations
import resource
import sys
import time


PERIOD = 26
ORIGIN = (0, 0, 0, 0)


def step(position, direction):
    axis = abs(direction) - 1
    sign = 1 if direction > 0 else -1
    end = list(position)
    end[axis] = (end[axis] + sign) % PERIOD
    end = tuple(end)
    tail = position if sign == 1 else end
    site = sum(value * PERIOD**i for i, value in enumerate(tail))
    return sign * (1 + 4 * site + axis), end


def path(position, directions):
    start = position
    edges = []
    for direction in directions:
        edge, position = step(position, direction)
        edges.append(edge)
    assert position == start
    return tuple(edges)


def reverse(word):
    return tuple(-edge for edge in reversed(word))


def rotate(word, index):
    return word[index:] + word[:index]


def reduced_trace(word):
    reduced = []
    for edge in word:
        if reduced and reduced[-1] == -edge:
            reduced.pop()
        else:
            reduced.append(edge)
    while len(reduced) >= 2 and reduced[0] == -reduced[-1]:
        reduced = reduced[1:-1]
    if not reduced:
        return ()
    word = tuple(reduced)
    return min(rotate(w, i) for w in (word, reverse(word)) for i in range(len(w)))


def state(words):
    return tuple(sorted(w for w in map(reduced_trace, words) if w))


@cache
def star(edge):
    site, axis = divmod(edge - 1, 4)
    position = tuple((site // PERIOD**i) % PERIOD for i in range(4))
    forward = axis + 1
    return tuple(
        path(position, (forward, side, -forward, -side))
        for side in (1, -1, 2, -2, 3, -3, 4, -4)
        if abs(side) != forward
    )


def forward_word(word, index):
    if word[index] > 0:
        return rotate(word, index)
    return rotate(reverse(word), len(word) - 1 - index)


def without(words, *indices):
    return [word for i, word in enumerate(words) if i not in indices]


def guard(start):
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak if sys.platform == "darwin" else peak * 1024
    if peak_bytes > 1_500_000_000 or time.monotonic() - start > 50:
        raise RuntimeError("Short-replay resource budget reached")


def check_primal():
    def ward_polynomial(b):
        return 64 * b**4 + 5 * b - 53

    assert ward_polynomial(Fraction(93, 100)) < 0 < ward_polynomial(Fraction(94, 100))
    rows = ((256, 0, 0), (256, 16, 1))
    gram = tuple(
        tuple(sum(row[i] * row[j] for row in rows) for j in range(3))
        for i in range(3)
    )
    assert gram == ((131072, 4096, 256), (4096, 256, 16), (256, 16, 1))
    scale = gram[0][0]
    connected = Fraction(gram[1][1], scale) - Fraction(gram[0][1], scale)**2
    assert connected == Fraction(1, 1024)
    print("Algebraic primal bracket, two-insertion Gram, connected plateau 1/1024 verified.")


def solve():
    start = time.monotonic()

    @cache
    def coefficient(order, words):
        guard(start)
        if not words:
            return Fraction(int(order == 0))
        uses = defaultdict(list)
        for loop, word in enumerate(words):
            for i, edge in enumerate(word):
                uses[abs(edge)].append((loop, i))
        if sum(len(positions) % 2 for positions in uses.values()) > 4 * order:
            return Fraction(0)
        marked = min(uses, key=lambda e: (len(uses[e]), e))
        hits = uses[marked]
        m = len(hits)
        total = Fraction(0)

        # The pair term of the one-link Laplacian. Every surgery removes
        # at least two edge occurrences after cyclic backtrack reduction.
        for (a, i), (b, j) in combinations(hits, 2):
            first = words[a]
            if a != b:
                x = forward_word(first, i)
                y = forward_word(words[b], j)
                new = without(words, a, b) + [x + reverse(y)]
                total += 2 * coefficient(order, state(new))
            elif first[i] == first[j]:
                x, y = first[i:j], first[j:] + first[:i]
                new = without(words, a) + [x + reverse(y)]
                total -= 4 * coefficient(order, state(new))
            else:
                # The middle and the outside are closed at opposite ends
                # of the marked bond; their absolute edge IDs keep this.
                middle, outside = first[i + 1:j], first[j + 1:] + first[:i]
                new = without(words, a) + [middle, outside]
                total += 8 * coefficient(order, state(new))

        # Gradient of the six Wilson action terms. Products of two
        # normalized traces split as half the sum of the two joined words.
        if order:
            for a, i in hits:
                first = forward_word(words[a], i)
                others = without(words, a)
                for face in star(marked):
                    minus = state(others + [first + reverse(face)])
                    plus = state(others + [first + face])
                    total += (coefficient(order - 1, minus)
                              - coefficient(order - 1, plus)) / 2
        return total / (m * (m + 2))

    p = path(ORIGIN, (1, 2, -1, -2))
    r = path(ORIGIN, (1, 1, 2, -1, -1, -2))
    # Haar calibrations exercise same-loop and separate-loop contractions.
    for power, exact in ((2, Fraction(1, 4)), (4, Fraction(1, 8)),
                         (10, Fraction(21, 512))):
        assert coefficient(0, state([p] * power)) == exact
    assert coefficient(0, state([p + p])) == Fraction(-1, 2)
    # Each loop has a private Haar edge. Schur averaging their commutator
    # leaves the square of a Haar trace.
    commutator = p + r + reverse(p) + reverse(r)
    assert coefficient(0, state([commutator])) == Fraction(1, 4)
    for name, word, expected in (
        ("plaquette", p, (0, Fraction(1, 4), 0, Fraction(-1, 96), 0)),
        ("rectangle", r, (0, 0, Fraction(1, 16), 0, Fraction(-1, 192))),
    ):
        values = tuple(coefficient(k, state([word])) for k in range(5))
        if values != expected:
            raise AssertionError((name, values, expected))
        print(name, " ".join(map(str, values)))
    print("Haar second, fourth, tenth, double winding and commutator verified.")
    print("Distinct recursion states:", coefficient.cache_info().currsize)


if __name__ == "__main__":
    solve()
    check_primal()
