"""Check the axial coefficients using periodic time-domain linear systems.

This is a diagnostic for (3) and (4). The proof uses the written algebra.
"""

from fractions import Fraction as F


def periodic_operator(size, diagonal, neighbour):
    matrix = [[F(0) for _ in range(size)] for _ in range(size)]
    for i, row in enumerate(matrix):
        row[i] = diagonal
        row[(i - 1) % size] += neighbour
        row[(i + 1) % size] += neighbour
    return matrix


def solve(matrix, source):
    """Gaussian elimination on a positive definite rational matrix."""
    size = len(source)
    rows = [row[:] + [value] for row, value in zip(matrix, source, strict=True)]
    for column in range(size):
        pivot = rows[column][column]
        assert pivot > 0
        for i in range(column + 1, size):
            factor = rows[i][column] / pivot
            if factor:
                for j in range(column, size + 1):
                    rows[i][j] -= factor * rows[column][j]

    result = [F(0)] * size
    for i in reversed(range(size)):
        rhs = rows[i][-1] - sum(rows[i][j] * result[j] for j in range(i + 1, size))
        result[i] = rhs / rows[i][i]
    return result


def direct_covariance(size):
    """Fine time differences, the seven-path row, and the independent pin."""
    fine_size = 3 * size
    coarse_column = [F(1)] + [F(0)] * (size - 1)
    for cos_first in (F(1, 2), F(-1), F(1, 2)):
        for cos_third in (F(1), F(-1, 2), F(-1, 2)):
            diagonal = 2 * (3 - cos_first - cos_third)
            precision = periodic_operator(fine_size, diagonal, F(-1))
            # Three straight longitudinal bonds. A time detour changes their slice.
            middle = 3 * (F(3, 4) + (cos_first + cos_third) / 12)
            next_slice = F(3, 24)
            source = [F(0)] * fine_size
            source[0], source[1], source[-1] = middle, next_slice, next_slice
            fine_column = solve(precision, source)
            for t in range(size):
                j = 3 * t
                adjacent = fine_column[j - 1] + fine_column[(j + 1) % fine_size]
                coarse_column[t] += (middle * fine_column[j] + next_slice * adjacent) / 27
    return coarse_column


def partial_fraction_covariance(size):
    """Evaluate (3) with the coarse nearest-neighbour shift in place of u."""
    unit = [F(1)] + [F(0)] * (size - 1)
    column = [F(25, 32) * value for value in unit]
    for pole, residue in ((9, F(8, 3)), (99, F(175, 6)), (351, F(80, 3))):
        resolvent = solve(periodic_operator(size, F(pole), F(-1, 2)), unit)
        column = [x + residue * g for x, g in zip(column, resolvent, strict=True)]
    return column


def check(size):
    column = direct_covariance(size)
    assert column == partial_fraction_covariance(size)
    covariance = [[column[(i - j) % size] for j in range(size)] for i in range(size)]
    precision = solve(covariance, [F(1)] + [F(0)] * (size - 1))
    for t in range(1, size // 2 + 1):
        assert -precision[t] > F(1, 60 * 30**t)
    print(f"n={size}: covariance columns agree, layer bounds hold through t={size // 2}")


if __name__ == "__main__":
    for period in (4, 6, 8):
        check(period)
