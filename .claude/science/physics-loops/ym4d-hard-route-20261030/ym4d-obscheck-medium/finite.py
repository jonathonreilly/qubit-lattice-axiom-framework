"""Row 2026. Independent exact finite parts for G2, W1, W7, W10, K6, K8 and L2."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial


def check_peel():
    vertices = range(4)
    pairs = list(combinations(vertices, 2))
    for mask in range(64):
        edges = {e for j, e in enumerate(pairs) if mask & (1 << j)}
        score = 0
        for order in permutations(vertices):
            chosen = set()
            for i in vertices:
                adjacent = [j for j in order if tuple(sorted((i, j))) in edges]
                if adjacent:
                    chosen.add(tuple(sorted((i, adjacent[-1]))))
            score += len(chosen)
        if 0 < len(edges) < 6:
            assert 2 * score >= 24 * (len(edges) + 1)
        else:
            assert 2 * score == 24 * len(edges)
    print("G2: graph average bounds pass for all 64 graphs and 24 orders")


def check_floor():
    log_lo = F(69314718055, 10**11)
    series = sum(F(2, (2*j+1)*3**(2*j+1)) for j in range(12))
    assert series > log_lo
    assert F(2**36, 119) * log_lo > 400274886
    assert (64 * 400274886 + 1)**100 > 2**3457
    assert F(256 * 61, 3) * log_lo > 3608
    assert (2**17 * 3608)**100 > 2**2881
    for scale, log_k, steps in [(70, 164, (0, 7524, 8079, 8089)),
                                (25, 64, (0, 2888, 3441, 3466, 3467))]:
        for start, stop in zip(steps, steps[1:]):
            lower = (2**scale * (log_k + start) * log_lo) // 3 - 1
            assert lower**100 > 2**stop
    assert 2**31 < 3**20 < 2**32
    print("W1: release-form powers 3457, 2881, 8089 and comparison 3467 pass")


def check_small_cap():
    cap = F(49, 512)
    scaled = sum((-60 * cap)**k / factorial(k) *
                 (F(2, 2*k+3) - cap / (2*k+5)) for k in range(24))
    assert scaled > 0
    upper = F(2, 3) / (7**3 * scaled)
    assert upper < F(31, 1000)
    assert F(31, 1000)**14 < F(1, 10**21)
    print("W7: beta <= 10, s = 1/16: cap < 31/1000, all 14 < 10^-21")


def check_winding():
    # BUMP at L = 3 and k = 1. Two transverse periods enter the face sum.
    dx = [1]*12 + [0]*12 + [-1]*12 + [0]*12
    original = [1]*12 + [0]*12
    repaired = [1]*12 + [-1]*12
    y, r, t = 576 * 3**2, 12, 72
    flux = F(sum(dx[:r]) * sum(original[i % 24] for i in range(t)), 48*3**2)
    assert flux == 1 and F(y, r*t) * F(11, 24) == F(11, 4) > 2
    for profile in (dx, repaired):
        period = len(profile)
        assert sum(profile) == 0
        for start in range(period):
            total = 0
            for n in range(period):
                total += profile[(start+n) % period]
                assert abs(total) <= 12
    print("W10: winding flux 1 violates the area budget; repaired interval sums <= 12")


def check_spectator():
    full_purity = (1 + 7 * F(1, 4)) / (1 + 7 * F(1, 2))**2
    assert full_purity == F(11, 81) < F(25, 29)
    print("K6: full inverse ratio 11/81 lies below 25/29")


def check_ranks():
    # Integral of y on [0, 1/4] for the normalized triangular split law.
    tail = F(1, 4)**2 / 2
    middle = 1 - 2 * tail
    assert tail == F(1, 32) and middle == F(15, 16)
    assert middle * F(4, 5) == F(3, 4)
    # Extra transfer example in check 1735: eigenvalues 3/4 and 1/4 at time 2.
    a, b = F(3, 4)**2, F(1, 4)**2
    assert (a*a + b*b) / (a + b)**2 == F(41, 50) > F(4, 5)
    print("K8: central split mass 15/16, seed 3/4, spin purity 41/50")


def check_seam():
    # Four-cycle with antiperiodic holonomy. Reflection reverses a bond.
    edge = (1, 1, 1, -1)
    flip = (1, -1, -1, -1)
    for x in range(4):
        y = (x + 1) % 4
        assert edge[x] * flip[x] * flip[y] == edge[(-y) % 4]
    assert flip[0] == 1 and flip[2] == -1
    # Values of 4 sin^2(pi*k/3), from the sixth roots of unity.
    symbol = (0, 3, 3, 0, 3, 3)
    assert max(sum(symbol[i] for i in ks) for ks in product(range(6), repeat=3)) == 9
    sites = list(product(range(4), repeat=3))

    def bond(x, axis):
        return (-1)**(sum(x[:axis]) + (x[axis] == 3))

    def move(x, axis, step):
        return tuple((u + step) % 4 if i == axis else u for i, u in enumerate(x))

    # Square the actual signed adjacency on every site basis vector.
    for x in sites:
        def hops(y):
            for i in range(3):
                yield move(y, i, 1), bond(y, i)
                back = move(y, i, -1)
                yield back, bond(back, i)
        column = {y: 0 for y in sites}
        for y, a in hops(x):
            for z, b in hops(y):
                column[z] += a*b
        assert all(v == (6 if z == x else 0) for z, v in column.items())
    print("L2: cycle reflection, side-six edge 3, and all 64 columns of A^2 = 6 I pass")


if __name__ == "__main__":
    check_peel()
    check_floor()
    check_small_cap()
    check_winding()
    check_spectator()
    check_ranks()
    check_seam()
