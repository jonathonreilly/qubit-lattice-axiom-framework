"""Small exact controls for phase.md, independent of the Wilson inputs."""
from fractions import Fraction
from itertools import combinations_with_replacement


def check_orbits():
    for r in range(1, 101):
        cap = (r + 1) // 2
        for k in [(1, 0, 0), (-2, 3, 0), (0, 0, 19)]:
            orbit = {tuple(j * i for i in k) for j in range(-cap, cap + 1)}
            assert len(orbit) >= r + 1
        # Ordered one-dimensional list saturates the count inequality.
        spectrum = sorted(k * k for k in range(-101, 102))
        assert spectrum[r] == cap**2
    assert spectrum[3] == 4 * spectrum[2] and spectrum[2] == 1
    # Integer labels are essential. On Z/6, {0,2,4} is closed under
    # multiplication and admits a strict gap with moving states below it.
    energies = [0, 100, 1, 100, 1, 100]
    for k, value in enumerate(energies):
        for j in range(-12, 13):
            assert energies[(j * k) % 6] <= j * j * value
    levels = sorted(energies)
    assert 4 * levels[2] < levels[3]


def check_moments():
    count = 0
    grid = [Fraction(j, 8) for j in range(9)]
    for tail in combinations_with_replacement(grid, 5):
        x = (Fraction(1), *tail)
        m2, m3, m4 = (sum(z**j for z in x) for j in (2, 3, 4))
        h = m2**2 / m4
        defect = h * (1 - m3**2 / (m2 * m4))
        b = m3 / m4
        loss = sum(z**2 * (1 - b * z)**2 for z in x)
        assert 1 <= m2 <= h and b >= 1
        assert (1 - b)**2 <= loss == m2 - m3**2 / m4 <= defect
        if defect <= Fraction(1, 4):
            assert b <= Fraction(3, 2)
            assert sum(2 * z > 1 for z in x) <= 4 * h
            assert sum(z**2 for z in x if 2 * z <= 1) <= 16 * defect
            count += 1
    return count


if __name__ == "__main__":
    check_orbits()
    print("Passed orbit and aliasing controls and", check_moments(), "small-defect lists.")
