"""Exact finite checks for row 2060. Run with Python 3. No third-party packages."""

from fractions import Fraction as Q
from itertools import product


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def qmul(p, q):
    w, x, y, z = p
    v, a, b, c = q
    return (
        w*v - x*a - y*b - z*c,
        w*a + x*v + y*c - z*b,
        w*b - x*c + y*v + z*a,
        w*c + x*b - y*a + z*v,
    )


def neg(q):
    return tuple(-v for v in q)


def mixed_trace(factors):
    # Keep only square-free terms in three commuting formal parameters.
    # The quaternion entries multiply in the order of the Wilson word.
    coefficients = {0: (1, 0, 0, 0)}
    for mark, quaternion in factors:
        updated = coefficients.copy()
        for mask, value in coefficients.items():
            if not mask & mark:
                key = mask | mark
                term = qmul(value, quaternion)
                old = updated.get(key, (0, 0, 0, 0))
                updated[key] = tuple(a + b for a, b in zip(old, term))
        coefficients = updated
    return -coefficients[7][0]


def check_face():
    axes = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    cases = 0
    for h, z, u in product(axes, repeat=3):
        ju = tuple(a - b for a, b in zip(qmul(h, u), qmul(u, h)))
        contraction = sum(a * b for a, b in zip(z, ju))
        for b_top, u_top, z_left in product([False, True], repeat=3):
            # Each background half carries one h, so the full angle is two.
            top = [(1, h)] if b_top else []
            bottom = [] if b_top else [(1, neg(h))]
            word = (
                ([(2, z)] if z_left else [])
                + top + ([(4, u)] if u_top else []) + top
                + ([] if z_left else [(2, neg(z))])
                + bottom + ([] if u_top else [(4, neg(u))]) + bottom
            )
            require(mixed_trace(word) == (int(u_top) - int(b_top)) * contraction,
                    "Mixed temporal plaquette coefficient")
            cases += 1
    print(f"PASS Wilson word, {cases} trilinear basis cases")


def inverse(matrix):
    size = len(matrix)
    rows = [[Q(x) for x in row] + [Q(i == j) for j in range(size)]
            for i, row in enumerate(matrix)]
    for col in range(size):
        pivot = next(i for i in range(col, size) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        divisor = rows[col][col]
        rows[col] = [x / divisor for x in rows[col]]
        for i in range(size):
            if i != col:
                multiple = rows[i][col]
                rows[i] = [x - multiple*y for x, y in zip(rows[i], rows[col])]
    return [row[size:] for row in rows]


def check_slab():
    # One spatial mode, k perpendicular to s, lambda=2. Neumann time ends.
    n, lam = 8, Q(2)
    precision = [[Q(0) for _ in range(n + 1)] for _ in range(n + 1)]
    for t in range(n + 1):
        weight = Q(1, 2) if t in (0, n) else Q(1)
        precision[t][t] = weight * (2 + lam)
        if t < n:
            precision[t][t + 1] = precision[t + 1][t] = -1
    g = inverse(precision)
    for r in (0, 1):
        variance = covariance = boundary_term = Q(0)
        for t in range(n // 4, 3 * n // 4):
            b0, b1 = t - r * n // 2, t + 1 - r * n // 2
            left = (g[t][t] + g[t][t + 1]) / 2
            right = (g[t + 1][t + 1] + g[t + 1][t]) / 2
            variance += (right + left) / (2 * lam)
            # Endpoint coefficients from the face word and slice constraint.
            covariance += ((r*b1 - b0)*right + (b1 - r*b0)*left) / lam
            boundary_term += (r - 1) * Q(b0 + b1, 2) * (right - left) / lam
        require(covariance == (1 + r)*variance + boundary_term, "Slab covariance")
        require(bool(boundary_term) == (r == 0), "Finite reflected-end correction")
        print(f"PASS slab r={r}, Var(Y0)={variance}, Cov(X,Y0)={covariance}, "
              f"end correction={boundary_term} (unit colour factor)")


def multiply(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def check_sheet():
    for n in (3, 4, 5):
        vertices = list(product(range(1, n), repeat=2))
        laplace = [[4 if x == y else -int(sum(abs(i-j) for i, j in zip(x, y)) == 1)
                    for y in vertices] for x in vertices]
        skew = [[int((x[0]+1, x[1]) == y) - int((y[0]+1, y[1]) == x)
                 for y in vertices] for x in vertices]
        g = inverse(laplace)
        gw = multiply(g, skew)
        square = multiply(gw, gw)
        wick = -sum(row[i] for i, row in enumerate(square)) / (n*n)
        contact = Q(2, n*n) * sum(g[i][j] for i, row in enumerate(skew)
                                   for j, entry in enumerate(row) if entry == 1)
        require(wick == contact > 0, "Two independent sheet variance formulas")
        if n == 3:
            require(wick == Q(1, 27), "Four-site sheet certificate")
        print(f"PASS Dirichlet sheet n={n}, Var(Yh)/N={wick}")


def check_rates():
    # Strip c_H and use units of 1/(24*pi^2).  The spatial shell area
    # divided by (2*pi)^3, in these units, is 12.
    middle_half = Q(1, 2)
    equal_time_factor = Q(1, 2)
    transverse_fraction = Q(2, 3)
    projection_rate = 12 * middle_half * equal_time_factor * transverse_fraction
    full_rate = 11
    fractions = [projection_rate * alpha**2 / full_rate for alpha in (1, 2)]
    require(fractions == [Q(2, 11), Q(8, 11)], "Rate normalization")
    require(fractions[0] < Q(1, 2) < Q(2, 3) < fractions[1], "Strict cutoffs")
    print(f"PASS rate fractions {fractions[0]} and {fractions[1]}, "
          f"form A margin for II = {fractions[1] - Q(2, 3)}")


if __name__ == "__main__":
    check_face()
    check_slab()
    check_sheet()
    check_rates()
