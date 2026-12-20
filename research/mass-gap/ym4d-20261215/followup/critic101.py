"""CR101. Exact small Ising checks. Only the Python standard library."""
from fractions import Fraction as Q
from itertools import product


def trace_sector(n, b, wrap, sx, st, order):
    """Spin transfer polynomials, twist sx in space and st in time.

    Divide out exp(beta * number of edges). Put an entire spatial
    disagreement cost on the incoming row by diagonal similarity.
    """
    rows = tuple(range(1 << n))
    mask = (1 << n) - 1
    def spatial(y):
        count = ((y ^ (y >> 1)) & (mask >> 1)).bit_count()
        if wrap:
            count += ((y >> (n - 1)) ^ y ^ sx) & 1
        return count

    powers = {(x, x, 0): 1 for x in rows}
    for _ in range(b):
        nxt = {}
        for (root, x, k), a in powers.items():
            for y in rows:
                deg = k + (x ^ y).bit_count() + spatial(y)
                if deg <= order:
                    key = root, y, deg
                    nxt[key] = nxt.get(key, 0) + a
        powers = nxt
    return [sum(powers.get((x, x ^ (mask * st), k), 0) for x in rows)
            for k in range(order + 1)]


def flat_sectors(n, b, wrap):
    """Directly solve the square parity equations, including all twists."""
    width = n if wrap else n - 1
    order = (width + n) * b
    counts = {(x, t): [0] * (order + 1)
              for x in range(1 + wrap) for t in range(2)}
    for packed in range(1 << (n * b)):
        vertical = [(packed >> (n * t)) & ((1 << n) - 1) for t in range(b)]
        st = sum(row & 1 for row in vertical) % 2
        for initial in range(1 << width):
            horizontal = initial
            degree = packed.bit_count()
            for row in vertical:
                degree += horizontal.bit_count()
                shifted = (row >> 1) | ((row & 1) << (n - 1))
                horizontal ^= (row ^ shifted) & ((1 << width) - 1)
            if horizontal == initial:
                sx = initial.bit_count() % 2 if wrap else 0
                counts[sx, st][degree] += 1
    return counts


def log_per_time(n, b, wrap, order):
    coefficients = [0] * (order + 1)
    for sx, st in product(range(1 + wrap), range(2)):
        tr = trace_sector(n, b, wrap, sx, st, order)
        assert all(a % 2 == 0 for a in tr)
        coefficients = [a + t // 2 for a, t in zip(coefficients, tr)]
    assert coefficients[0] == 1
    # Differentiate exp(log Xi) = Xi.
    result = [Q(0)]
    for k in range(1, order + 1):
        result.append(coefficients[k] - sum(Q(j, k) * result[j]
                                           * coefficients[k-j]
                                           for j in range(1, k)))
    return tuple(Q(a) / b for a in result[1:])


def finite_redraw():
    # Width two, z=10^-8, hence beta=4 log 10 > 8.
    z = Q(1, 10**8)
    rows = range(4)
    t = [[z**((x ^ y).bit_count() + (y in (1, 2))) for y in rows] for x in rows]
    def act(v):
        return [sum(a*b for a, b in zip(row, v)) for row in t]
    v = [1] * 4
    for _ in range(5):
        v = act(v)
    ratios = [a / b for a, b in zip(act(v), v)]
    # Perron bounds by testing the componentwise inequalities on a positive left vector.
    def heat_bounds(b):
        poly = trace_sector(2, b, False, 0, 0, 3*b)
        tr = sum(c * z**k for k, c in enumerate(poly))
        return tr / max(ratios)**b, tr / min(ratios)**b
    lo, hi = heat_bounds(48)
    _, hi12 = heat_bounds(12)
    assert Q(19, 10) < lo <= hi < Q(21, 10)
    assert 1 <= hi12/lo < 1 + Q(1, 10**10)
    # log(x) <= x - 1, log(x) >= 1 - 1/x, exp(-1/2) > 1/2.
    assert 8 * (hi12/lo - 1) / (24 - 12) < Q(1, 10**10)
    assert 4 * Q(127, 128) * Q(1, 2) * (1 - 1/lo) > Q(9, 10)
    print('path width 2, B=48, u=1/16, z=10^-8: J>9/10 and K<10^-10 via (1)')


if __name__ == '__main__':
    a = Q(1, 10**4) * Q(20, 19)**19
    assert 324*a < 1 and a/(1-324*a) < Q(1, 20)
    assert Q(27, 10)**6 > 324 and Q(27, 10)**10 > 10**4
    print('deletion and exponential constants verified')
    for n, b, wrap in [(2, 6, False), (3, 4, True)]:
        counts = flat_sectors(n, b, wrap)
        for (sx, st), poly in counts.items():
            assert sum(poly) == 2**(n*b - 1)
            assert [2*c for c in poly] == trace_sector(n, b, wrap, sx, st, len(poly)-1)
            assert next(k for k, c in enumerate(poly) if c) == sx*b + st*n
        print('flat versus transfer polynomials:', n, b, 'spatial wrap', wrap,
              'sectors', len(counts))
    for wrap in [False, True]:
        values = [log_per_time(3, b, wrap, 5) for b in [16, 17, 21]]
        assert values[0] == values[1] == values[2] and any(values[0])
        print('log gas per time through degree 5, width 3, spatial wrap', wrap,
              tuple(map(str, values[0])))
    finite_redraw()
