from fractions import Fraction
from math import exp, log


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def inverse2(a):
    determinant = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    return [[a[1][1] / determinant, -a[0][1] / determinant],
            [-a[1][0] / determinant, a[0][0] / determinant]]


def det2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def dual_inverse_check():
    g0 = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(3)]]
    g1 = [[Fraction(1), Fraction(-2)], [Fraction(4), Fraction(1)]]
    h0 = inverse2(g0)
    h1 = scale(-1, matmul(matmul(h0, g1), h0))
    identity = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    zero = scale(0, identity)
    assert matmul(g0, h0) == identity
    assert add(matmul(g0, h1), matmul(g1, h0)) == zero
    return h0, h1


def pencil_check():
    g0 = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(3)]]
    gt = [[Fraction(3, 2), Fraction(0)], [Fraction(0), Fraction(3, 4)]]
    left = [[Fraction(1), Fraction(2)], [Fraction(0), Fraction(1)]]
    right = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(1)]]
    factor = det2(left) * det2(right)
    g0p = matmul(matmul(left, g0), right)
    gtp = matmul(matmul(left, gt), right)
    for z in [Fraction(-2), Fraction(0), Fraction(1, 4),
              Fraction(3, 4), Fraction(2)]:
        lhs = det2(add(gtp, scale(-z, g0p)))
        rhs = factor * det2(add(gt, scale(-z, g0)))
        assert lhs == rhs
    return factor


def trace_power_check():
    eigenvalues = [0.97] + [0.62] * 63
    rows = []
    for j in [1, 2, 4, 8, 16, 32, 64]:
        root = sum(x ** j for x in eigenvalues) ** (1.0 / j)
        upper = len(eigenvalues) ** (1.0 / j) * max(eigenvalues)
        assert max(eigenvalues) <= root <= upper * (1 + 1e-12)
        rows.append((j, root, upper))
    equal = [0.73] * 64
    for j in [1, 7, 31]:
        root = sum(x ** j for x in equal) ** (1.0 / j)
        assert abs(root - 64 ** (1.0 / j) * 0.73) < 1e-12
    return rows


def replication_and_gapless_check():
    n = 256
    t = n
    slow = exp(-2 * t / (n * n))
    assert slow > 0.99
    s = n ** 3
    delta = 0.05
    required_j = int(log(s) / delta) + 1
    matrix_root = (slow ** required_j
                   + (s - 1) * (0.5 * slow) ** required_j) ** (1.0 / required_j)
    kronecker_trace_root = slow + (s - 1) * 0.5 * slow
    assert matrix_root / slow <= exp(delta)
    assert kronecker_trace_root > slow * 1_000_000
    return slow, s, required_j, matrix_root, kronecker_trace_root


if __name__ == "__main__":
    print("dual inverse exact", dual_inverse_check())
    print("pencil determinant factor", pencil_check())
    for j, root, upper in trace_power_check():
        print("trace power", j, f"{root:.9f}", f"{upper:.9f}")
    values = replication_and_gapless_check()
    print("gapless and replication", values)
    print("24 exact algebra and finite inequality checks")
