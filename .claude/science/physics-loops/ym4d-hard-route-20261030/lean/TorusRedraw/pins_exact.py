"""Independent finite check for Pins.lean by grouping strings by Hamming weight."""

from fractions import Fraction
from math import comb


SIZE = 10
COUNTS = range(SIZE + 1)
PLUS = [Fraction(9**i, 10**SIZE) for i in COUNTS]
MINUS = PLUS[::-1]
MASS = [(x + y) / 2 for x, y in zip(PLUS, MINUS)]
SCORE = [(x - y) / (x + y) for x, y in zip(PLUS, MINUS)]


def transition(i, j):
    """Probability of one particular next string, given the two weights."""
    return MASS[j] * (1 + SCORE[i] * SCORE[j])


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert sum(comb(SIZE, i) * MASS[i] for i in COUNTS) == 1
    assert sum(comb(SIZE, i) * MASS[i] * SCORE[i] for i in COUNTS) == 0
    rate = sum(comb(SIZE, i) * MASS[i] * SCORE[i] ** 2 for i in COUNTS)
    for i in COUNTS:
        assert sum(comb(SIZE, j) * transition(i, j) for j in COUNTS) == 1
        assert sum(
            comb(SIZE, j) * transition(i, j) * SCORE[j] for j in COUNTS
        ) == rate * SCORE[i]
    largest = max(
        transition(i, j) * transition(j, k)
        / (transition(i, h) * transition(h, k))
        for i in COUNTS for k in COUNTS for j in COUNTS for h in COUNTS if abs(j - h) == 1
    )
    assert largest <= 9**3
    assert 1 - Fraction(3, 5) ** SIZE <= rate <= 1
    assert (1 - rate**2)**2 <= 4 * Fraction(3, 5) ** (2 * SIZE) < Fraction(1, 9**3)
    print("Signs", SIZE)
    print("Eigenvalue", rate)
    print("Largest conditional ratio", largest)
    print("Squared difference fraction below 1/729")


if __name__ == "__main__":
    main()
