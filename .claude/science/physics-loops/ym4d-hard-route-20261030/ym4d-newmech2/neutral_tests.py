"""Exact finite falsifiers for row 2103, Wilson SU(2) at beta one."""

from fractions import Fraction as Q
from math import comb, factorial


def decimal_bound(x, places, upper=False):
    scale = 10**places
    integer = (x.numerator * scale + (x.denominator - 1 if upper else 0)) // x.denominator
    return f"{integer // scale}.{integer % scale:0{places}d}"


def free_log_majorant():
    # SU(2) in three spatial dimensions. Separate the length-four walks.
    x = Q(1, 64)
    squares = 3 * 6**3
    longer = Q(6**3 * 6, 5) * (5 * x) ** 6 / (1 - (5 * x) ** 2)
    return (squares * x**4 + longer) / (1 - x**4)


def test_circuits():
    threshold = Q(1, 5041)
    r_lo = Q(6, 25)
    # In (V_1 tensor V_1*)^n, subtract the weight-two count from the
    # weight-zero count. Every nontrivial even irrep contains both once.
    def singlets(loops):
        return comb(2 * loops, loops) - comb(2 * loops, loops + 1)

    single, joined = singlets(1), singlets(2)
    extra = (joined - single**2) * r_lo**24
    print("One square, empty magnetic mask: fundamental multiplicity", single)
    print("Two squares, shared vertex: fundamental pair multiplicity", joined)
    print("Separate square product: fundamental pair multiplicity", single**2)
    print("Omitted neutral trace >", decimal_bound(extra, 18))
    for group, spatial_dim, orientations, r in [
        ("SU2", 4, 1, r_lo),
        ("U1", 3, 2, Q(4, 9)),
    ]:
        loops = comb(spatial_dim, 2) * 6**spatial_dim * orientations
        lower = loops * r**12
        print(f"{group}, spatial d={spatial_dim}: {loops} states, S >", decimal_bound(lower, 10))
        assert lower > threshold
    log_majorant = free_log_majorant()
    excess = log_majorant / (1 - log_majorant)
    print("SU2, spatial d=3, free-electric S <", decimal_bound(excess, 10, upper=True))
    assert excess < threshold
    assert extra > Q(1, 10**15)
    x = Q(1, 64)
    magnetic_square = Q(9, 8) / 4**4 + Q(6, 24**4)
    long_circuits = Q(216 * 6, 5) * (5 * x)**6 / ((1 - (5 * x)**2) * (1 - Q(1, 6**18)))
    assert magnetic_square < Q(9, 2000)
    assert 648 * magnetic_square**3 < Q(1, 16000) and long_circuits < Q(1, 16000)
    product_log = 648 * magnetic_square**3 + long_circuits
    product_excess = product_log / (1 - product_log)
    print("Full three-dimensional IC product minus one <", decimal_bound(product_excess, 10, upper=True))
    assert product_excess < threshold

    # The product itself already exceeds the budget in the full magnetic controls.
    lo, hi = Q(0), Q(1)
    for j in (5, 4, 3, 2):
        lo, hi = 1 / (2 * j + hi), 1 / (2 * j + lo)
    r_floor, r_ceiling = Q(24019, 100000), Q(1201, 5000)
    assert r_floor < lo <= hi < r_ceiling
    vacuum_ceiling = Q(1001, 1000)
    coupling_norm2 = 4 * r_ceiling**6 + Q(18, 24**6)
    assert 1 + coupling_norm2 / (1 - Q(3, 256)) < vacuum_ceiling
    rho_su2 = r_floor**4 * (1 + 3 * (1 - 4 * r_ceiling) - 4 * r_ceiling**2) / vacuum_ceiling**2
    rho_u1 = Q(7, 24) * Q(4, 9)**4
    for group, squares, rho in (("5D SU2", 7776, rho_su2), ("4D U1", 648, rho_u1)):
        lower = squares * rho**3
        print(f"{group}, full magnetic IC product minus one >", decimal_bound(lower, 10))
        assert lower > threshold


SCALE = 10**36
LAST = 6


def lower(value):
    return Q(value.numerator * SCALE // value.denominator, SCALE)


def upper(value):
    return -lower(-value)


def bessel_bounds(count):
    # I_{j+1}/I_j = 1/(2(j+1)+I_{j+2}/I_{j+1}).
    lo, hi = Q(0), Q(1)
    ratios = {}
    for j in range(28, 0, -1):
        lo, hi = lower(1 / (2 * (j + 1) + hi)), upper(1 / (2 * (j + 1) + lo))
        ratios[j] = lo, hi
    rlo, rhi = [Q(1)], [Q(1)]
    for j in range(1, count + 1):
        rlo.append(lower(rlo[-1] * ratios[j][0]))
        rhi.append(upper(rhi[-1] * ratios[j][1]))
    return rlo, rhi


def matrix(r, mode, rounded):
    def entry(i, j):
        degrees = range(abs(i - j), i + j + 1, 2)
        coeff = sum((k + 1) * r[k] for k in degrees
                    if mode == "Wilson" or (mode == "even" and k % 2 == 0) or k == 0)
        return rounded(r[i]**2 * coeff * r[j]**2)
    return [[entry(i, j) for j in range(LAST + 1)] for i in range(LAST + 1)]


def moments(mat, rounded, order=10):
    v = [Q(1)] + [Q(0)] * LAST
    out = [v[0]]
    for _ in range(order):
        v = [rounded(sum(a * x for a, x in zip(row, v))) for row in mat]
        out.append(v[0])
    return out


def trace_cube(mat):
    dim = range(len(mat))
    return sum(mat[i][j] * mat[j][k] * mat[k][i] for i in dim for j in dim for k in dim)


def excess(mode):
    rlo, rhi = bessel_bounds(2 * LAST)
    lo, hi = matrix(rlo, mode, lower), matrix(rhi, mode, upper)
    ml, mh = moments(lo, lower), moments(hi, upper)
    ray_lo, ray_hi = ml[9] / mh[8], mh[9] / ml[8]
    variance_hi = mh[10] / ml[8] - ray_lo**2
    second_hi = 3 * Q(1, 4)**4
    assert ray_lo > second_hi and variance_hi >= 0
    # In the magnetic sandwich the removed positive tail has trace <= delta.
    first = Q(1, 2**(LAST + 1) * factorial(LAST + 2))
    delta = 6 * first**4
    top_hi = ray_hi + variance_hi / (ray_lo - second_hi) + delta
    return trace_cube(lo) / top_hi**3 - 1, (trace_cube(hi) + 27 * delta) / ray_lo**3 - 1


def test_square():
    out = {}
    for mode in ("Wilson", "even", "flat"):
        low, high = excess(mode)
        print(mode, decimal_bound(low, 16), decimal_bound(high, 16, upper=True))
        out[mode] = low, high
    assert out["Wilson"][1] < out["even"][0]
    assert out["flat"][1] < out["even"][0]
    assert out["Wilson"][1] < Q(1, 5041)


def test_shared_edge():
    r_low = Q(6, 25)
    cap_error = Q(1, 60)
    even_tail = Q(7, 10000)
    odd_tail = Q(1, 400000)
    assert 4 * Q(1, 4)**4 + 2 * 9 * Q(1, 24)**4 < cap_error
    assert 9 * Q(1, 24)**3 * Q(100, 99) < even_tail
    assert 16 * Q(1, 192)**3 * Q(100, 99) < odd_tail
    first = r_low**3 * (2 * r_low - 2 * cap_error) / (1 + cap_error)
    assert first > Q(6, 1000)
    assert Q(39, 40)**2 < Q(23, 24)
    odd_norm = Q(39, 40) * first - odd_tail
    assert odd_norm > 0
    loss = (odd_norm**2 - even_tail**2) / (1 + even_tail)**2
    assert Q(1, 30000) < loss < 1
    print("Common-edge normalization loss >", decimal_bound(loss, 12))
    for copies in (1, 2, 3):
        lower = 1 / (1 - loss)**(3 * copies) - 1
        print(f"{copies} pair(s), cap trace excess >", decimal_bound(lower, 12))
        if lower >= Q(1, 5041):
            print(f"Rejected at {copies} pair(s)")
            break
    else:
        raise AssertionError("The prespecified tests did not reject PC")

    # Bound the actual trace on the witness by the trivalent electric spectrum.
    electric = Q(2, 4**12 - 1) + Q(1, 4**9 - 1)**2 / (1 - Q(1, 64))
    physical = (1 + 9**3 * electric)**copies - 1
    assert physical < Q(1, 5041)
    print(f"{copies} pair(s), physical trace excess <", decimal_bound(physical, 12, upper=True))


if __name__ == "__main__":
    test_circuits()
    test_square()
    test_shared_edge()
