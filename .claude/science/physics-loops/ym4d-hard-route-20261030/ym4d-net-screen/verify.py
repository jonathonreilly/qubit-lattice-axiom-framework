"""Finite illustration of the signed interface calculation. Uses exact fractions."""

from fractions import Fraction as Q


def solve(matrix, rhs):
    """Solve for all columns of rhs by rational row reduction."""
    size = len(matrix)
    rows = [[Q(x) for x in left + right] for left, right in zip(matrix, rhs)]
    for i in range(size):
        pivot = next(j for j in range(i, size) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        divisor = rows[i][i]
        rows[i] = [x / divisor for x in rows[i]]
        for j in range(size):
            if j != i:
                factor = rows[j][i]
                rows[j] = [x - factor * y for x, y in zip(rows[j], rows[i])]
    return [row[size:] for row in rows]


def gaussian_hessian(matrix, derivative, second_derivative):
    """Hessian of half log det, using two linear solves."""
    first = solve(matrix, derivative)
    second = solve(matrix, second_derivative)
    size = len(matrix)
    direct = sum(second[i][i] for i in range(size))
    variance = sum(first[i][j] * first[j][i] for i in range(size) for j in range(size))
    return (direct - variance) / 2


def interface_step():
    half = Q(1, 2)
    fixed = gaussian_hessian([[2, 0], [0, 2]], [[-1, 0], [0, 1]], [[half, 0], [0, half]])
    joined = [[3, -1, 0], [-1, 3, 0], [0, 0, 4]]
    second = [[half, 0, 0], [0, half, 0], [0, 0, 0]]
    orbital = gaussian_hessian(joined, [[-1, 0, 0], [0, 1, 0], [0, 0, 0]], second)
    full = gaussian_hessian(joined, [[-1, 0, 1], [0, 1, 1], [1, 1, 0]], second)
    return fixed - orbital, orbital - full, fixed - full


def main():
    actual = interface_step()
    expected = (Q(-1, 16), Q(1, 4), Q(3, 16))
    if actual != expected:
        raise ArithmeticError(f"unexpected interface gains {actual}")
    print("Finite interface, orbital, spin and net:", *(str(value) for value in actual))
    print("Exact rational trace check passed.")


if __name__ == "__main__":
    main()
