"""PA273. Exact checks of the coefficient symmetries and incidence counts."""
from fractions import Fraction
from itertools import combinations, permutations, product

axes = tuple(range(4))
pairs = [frozenset(p) for p in combinations(axes, 2)]


def active_maps(active):
    i, j = sorted(active)
    for vi, vj in permutations((i, j)):
        for si, sj in product((-1, 1), repeat=2):
            img = [k + 1 for k in axes]
            img[i], img[j] = si * (vi + 1), sj * (vj + 1)
            yield img


def restores(coefficients, active):
    return all(
        coefficients[face] ==
        coefficients[frozenset(abs(img[k]) - 1 for k in face)]
        for img in active_maps(active)
        for face in pairs
    )


def check():
    broken = 0
    for first in pairs:
        second = frozenset(axes) - first
        labels = {p: 2 if p == first else 3 if p == second else 5 for p in pairs}
        for active in (first, second):
            assert len(list(active_maps(active))) == 8
            assert restores(labels, active)
            assert restores({p: 2 if p == first else 3 for p in pairs}, active)
            for mixed in (p for p in pairs if len(p & active) == 1):
                altered = labels | {mixed: 7}
                assert not restores(altered, active)
                broken += 1
        # Characterize both invariances from scratch on a binary alphabet.
        for bits in product((0, 1), repeat=6):
            colors = dict(zip(pairs, bits))
            both = restores(colors, first) and restores(colors, second)
            same = len({colors[p] for p in pairs if len(p & first) == 1}) == 1
            assert both == same

    # Separate area count. Each face is covered by four adjacent tiles at
    # a spectator corner, by two on a containing side, by one otherwise.
    length = (8, 10)
    for face in pairs:
        for x in product(*(range(n) for n in length)):
            weights = []
            for i in range(2):
                seam = x[i] % (length[i] // 2) == 0 and i not in face
                weights.append([Fraction(1, 2)] * 2 if seam else [Fraction(1)])
            assert sum(a*b for a, b in product(*weights)) == 1
    assert broken == 48
    print("6 choices of oriented pair, 64 binary patterns each, "
          "48 single-mixed perturbations detected. Corner fractions sum to 1.")


if __name__ == "__main__":
    check()
