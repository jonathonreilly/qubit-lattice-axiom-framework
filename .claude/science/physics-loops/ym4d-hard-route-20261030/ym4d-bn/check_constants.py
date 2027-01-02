"""Replay the arithmetic in row 1994 using only exact fractions.

The two finite patches are consistency checks. The note proves the result for
all allowed periods by hand. BNConstants.lean contains the kernel replay.
"""

from fractions import Fraction as Q
from itertools import product


def check_patch(period):
    square = set(product(range(4), repeat=2))
    internal = set()
    boundary = []
    for x, y in square:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            neighbour = ((x + dx) % period, (y + dy) % period)
            if neighbour in square:
                internal.add(frozenset(((x, y), neighbour)))
            else:
                boundary.append(((x, y), neighbour))
    if (len(square), len(internal), len(boundary)) != (16, 24, 16):
        raise ValueError(f"Unexpected patch counts at period {period}")
    return Q(2 * len(internal), len(square))


def main():
    beta = Q(51, 50)
    ceiling = Q(21, 20)
    endpoint_cost = Q(10 * 3, 36 * 4)
    rotation_cost = Q(2 * 7 * 3, 36 * 4)
    base = Q(1, 12) + Q(4, 9) * endpoint_cost
    slope = Q(1, 81) * rotation_cost * 12
    forest_factor = Q(500, 499) * (Q(17, 36) + Q(1, 96))
    degree = check_patch(6)
    bond_floor = 1 / (4 + Q(1, 6))
    patch_variance_factor = 1 + degree * bond_floor
    sheet_floor = (1 + 4 * bond_floor) ** 2 / 12

    checks = {
        "second patch size": check_patch(8) == degree,
        "coupling": Q(1011, 1000) < beta <= ceiling,
        "rotation costs": (endpoint_cost, rotation_cost) == (Q(5, 24), Q(7, 24)),
        "zero-field coefficients": (base, slope) == (Q(19, 108), Q(7, 162)),
        "chosen coupling": base + slope * beta == Q(11, 50) < 1 / (4 * beta**2),
        "zero-field maximum": base + slope * ceiling == Q(239, 1080) < Q(2, 9),
        "zero-field margin": 4 * ceiling**2 * Q(2, 9) == Q(49, 50) < 1,
        "patch threshold": (Q(101, 100) * patch_variance_factor) ** 2 > 3,
        "patch response factor": patch_variance_factor**2 / 12 == Q(1849, 7500),
        "full sheet": sheet_floor == Q(2401, 7500) > Q(1, 4),
        "forest errors": Q(2, 9) < Q(17, 36) ** 2 and Q(2500, 499**2) < Q(1, 96),
        "forest budget": 4 * beta**2 * forest_factor**2 < 1,
    }
    for label, passed in checks.items():
        if not passed:
            raise ValueError(label)
    print(f"Zero-field bound at 51/50 = {base + slope * beta}")
    print(f"Patch variance factor from the bond bound = {patch_variance_factor}")
    print(f"Whole-sheet response floor from the bond bound = {sheet_floor}")
    print(f"Forest response upper bound = ({forest_factor})^2")


if __name__ == "__main__":
    main()
