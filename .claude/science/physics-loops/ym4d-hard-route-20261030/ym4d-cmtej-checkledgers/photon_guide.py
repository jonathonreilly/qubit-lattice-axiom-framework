"""Row 2284. Floating-point guides for two transverse lattice polarizations."""

from functools import lru_cache
from math import asinh, exp, expm1, fsum, log1p, pi, sin, sqrt


def multiplicity(i, j, k, signs):
    if i == k:
        permutations = 1
    elif i == j or j == k:
        permutations = 3
    else:
        permutations = 6
    return permutations * signs[i] * signs[j] * signs[k]


@lru_cache(maxsize=None)
def lattice_sums(side):
    """Fold sign changes and axis permutations before summing the spectrum."""
    edge = side // 2
    sine2 = [sin(pi * i / side) ** 2 for i in range(edge + 1)]
    signs = [1 if i == 0 or 2 * i == side else 2 for i in range(edge + 1)]
    energies, logs = [], []
    for i in range(edge + 1):
        for j in range(i, edge + 1):
            partial_energy, partial_log = [], []
            for k in range(max(1, j), edge + 1):
                energy = 2 * asinh(sqrt(sine2[i] + sine2[j] + sine2[k]))
                copies = multiplicity(i, j, k, signs)
                partial_energy.append(copies * energy)
                partial_log.append(-2 * copies * log1p(-exp(-side * energy)))
            energies.append(fsum(partial_energy))
            logs.append(fsum(partial_log))
    return fsum(energies), expm1(fsum(logs))


def continuum_thermal(edge):
    """Independent check of the thermal limit, truncated to a momentum cube."""
    terms = []
    for i in range(-edge, edge + 1):
        for j in range(-edge, edge + 1):
            for k in range(-edge, edge + 1):
                radius = sqrt(i * i + j * j + k * k)
                if radius:
                    terms.append(-2 * log1p(-exp(-2 * pi * radius)))
    return expm1(fsum(terms))


if __name__ == "__main__":
    print("D       vacuum defect       thermal excess")
    for side in (4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128):
        energy, theta = lattice_sums(side)
        large_energy, _ = lattice_sums(2 * side)
        defect = 2 * side * (large_energy - 8 * energy)
        print(f"{side:3d}     {defect:13.7f}       {theta:.9f}")
    print(f"Continuum thermal guide, momentum radius 12 in max norm: {continuum_thermal(12):.9f}")
