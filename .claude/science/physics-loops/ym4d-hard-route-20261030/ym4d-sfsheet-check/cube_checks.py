"""Exact fixed-colour comparisons of both sides of (3.4), without Bessel factors."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def doubled_cube():
    # Vertices of the dual octahedron are the six faces, in opposite pairs.
    dual_edges = [(u, v) for u, v in combinations(range(6), 2) if u // 2 != v // 2]
    relabels = {
        sum((bits[u] ^ bits[v]) << i for i, (u, v) in enumerate(dual_edges))
        for bits in product(range(2), repeat=6)
    }
    remaining = set(range(1 << len(dual_edges)))
    weights = Counter()
    while remaining:
        orbit = {min(remaining) ^ g for g in relabels}
        weights[8 if 0 in orbit else 4] += 1
        remaining.difference_update(orbit)
    bound = sum(w * n for w, n in weights.items()) * Fraction(2, 3) ** 12
    return Fraction(1, 3**4), bound, weights


def shared_face():
    # Swapping the two middle tiles complements all four rim assignments.
    classes = {min(bits, bits ^ 15) for bits in range(16)}
    weights = Counter(16 if bits == 0 else 4 for bits in classes)
    bound = sum(w * n for w, n in weights.items()) * Fraction(2, 3) ** 4 / 2**10
    return Fraction(1, 2**8), bound, weights


if __name__ == "__main__":
    for geometry in (doubled_cube, shared_face):
        integral, majorant, multiplicities = geometry()
        print(geometry.__name__, "I =", integral, "bound =", majorant,
              "class counts by Euler majorant =", dict(sorted(multiplicities.items())))
        assert integral <= majorant
