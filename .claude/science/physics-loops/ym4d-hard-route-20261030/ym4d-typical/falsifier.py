"""Row 2095. Exact one-face screen on the periodic four-cube of side 4."""

from fractions import Fraction
from itertools import combinations, product
from math import factorial


def move(site, direction):
    shifted = list(site)
    shifted[direction] = (shifted[direction] + 1) % 4
    return tuple(shifted)


def boundary(site, first, second):
    # Link keys use positive orientations, including the two reverse traversals.
    return ((site, first), (move(site, first), second),
            (move(site, second), first), (site, second))


def continuation_counts():
    origin = (0, 0, 0, 0)
    face = (origin, 0, 1)
    neighbours = {link: set() for link in boundary(*face)}
    for site in product(range(4), repeat=4):
        for first, second in combinations(range(4), 2):
            other = (site, first, second)
            if other == face:
                continue
            for link in boundary(*other):
                if link in neighbours:
                    neighbours[link].add(other)
    return [len(set().union(*(faces for link, faces in neighbours.items()
                              if link != entry))) for entry in neighbours]


def orbit_counts():
    # The mixed trace sums may have any signs, including zero.
    counts = []
    for signs in product((-1, 0, 1), repeat=4):
        favourable = 0
        for vertices in product((-1, 1), repeat=4):
            if any(sign * vertices[i] * vertices[(i + 1) % 4] <= 0
                   for i, sign in enumerate(signs)):
                favourable += 1
        counts.append(favourable)
    return len(counts), min(counts), max(counts)


def main():
    counts = continuation_counts()
    assert counts == [15] * 4
    patterns, least, most = orbit_counts()
    assert (patterns, least, most) == (81, 14, 16)

    # For exp(8/5), the term ratio after the fourth term is at most (8/5)/5.
    t = Fraction(8, 5)
    lower = sum(t**k / factorial(k) for k in range(4))
    upper = lower + t**4 / factorial(4) / (1 - t / 5)
    assert 4 < lower < upper < 5

    # ORD-S gives (3 + 5 exp(-8/5))/32 > 1/8 on the actual Wilson torus.
    mean_floor = (3 + 5 * Fraction(1, 5)) / 32
    probability_floor = Fraction(least, 16) * (1 - Fraction(1, 4)) * mean_floor
    coefficient_floor = counts[0] * probability_floor
    assert probability_floor == Fraction(21, 256) and coefficient_floor > 1
    print(f"geometry 4^4, continuations per entering link {counts[0]}")
    print(f"{patterns} mixed-sign patterns, favourable gauges {least}..{most} of 16")
    print(f"4 < {lower} < exp(8/5) < {upper} < 5")
    print(f"Wilson bad-face probability > {probability_floor}")
    print(f"singleton coefficient > {coefficient_floor}, required < 1")


if __name__ == "__main__":
    main()
