"""Exact cross-check of the Gaussian covariance in the one-site counterexample."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import prod


def expectation(terms):
    """Each monomial is a tuple of indices of independent N(0, 1/2) variables."""
    total = Fraction(0)
    for coefficient, indices in terms:
        powers = Counter(indices).values()
        if any(k % 2 for k in powers):
            continue
        moment = prod(Fraction(prod(range(1, k, 2)), 2 ** (k // 2)) for k in powers)
        total += coefficient * moment
    return total


def cross_squared(a, b):
    """Expand the three squared components of X_a cross X_b."""
    for i, j in combinations(range(3), 2):
        forward = ((a, i), (b, j))
        reverse = ((a, j), (b, i))
        yield 1, forward + forward
        yield -2, forward + reverse
        yield 1, reverse + reverse


def main():
    radius = [(1, ((0, i), (0, i))) for i in range(3)]
    commutators = [term for a, b in combinations(range(3), 2)
                   for term in cross_squared(a, b)]
    mixed = [(c * d, x + y) for c, x in radius for d, y in commutators]
    covariance = expectation(mixed) - expectation(radius) * expectation(commutators)
    step = expectation(radius) / 2 - 2 * Fraction(2, 3) * covariance
    if (covariance, step) != (3, Fraction(-13, 4)):
        raise ValueError(f"Unexpected covariance {covariance} or step {step}")
    print(f"Covariance = {covariance}, limiting Wilson step = {step}")


if __name__ == "__main__":
    main()
