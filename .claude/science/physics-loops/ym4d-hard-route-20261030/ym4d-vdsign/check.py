"""Exact diagnostics for the signed seam tests in FINISH row 2151."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb, factorial, floor


def shifted(vertex, axis, step=1):
    point = list(vertex)
    point[axis] += step
    return tuple(point)


def face_count(sites):
    dimensions = len(next(iter(sites)))
    count = 0
    for vertex in sites:
        for a, b in combinations(range(dimensions), 2):
            va = shifted(vertex, a)
            vb = shifted(vertex, b)
            if va in sites and vb in sites and shifted(va, b) in sites:
                count += 1
    return count


def check_geometry():
    for height in (1, 2):
        cap = {
            (i, j, t) for i, j, t in product(range(3), range(3), range(height + 1))
            if (i, j) != (1, 1) or t == height
        }
        assert face_count(cap) == 8 * height + 4
    for size in (2, 3):
        side = range(2 * size + 1)
        seam = {(i, j) for i, j in product(side, repeat=2) if i % 2 == 0 or j % 2 == 0}
        screen = {(i, j, t) for i, j, t in product(side, side, (-1, 0, 1)) if t or (i, j) in seam}
        assert face_count(seam) == 0
        assert face_count(screen) == 8 * size**2 + 8 * size * (size + 1)
    for size in (2, 4):
        box = set(product(range(size), repeat=4))
        boundary = {
            shifted(v, axis, step) for v in box for axis in range(4) for step in (-1, 1)
        } - box
        assert len(boundary) == 8 * size**3


def cycle_rank(length, rank):
    """Coefficient at the named occupation rank with formal run and cycle logs."""
    coefficient = Counter()
    for occupied in product((0, 1), repeat=length):
        size = sum(occupied)
        if size > rank:
            continue
        weight = (-1)**(rank - size) * comb(length - size, rank - size)
        if size == length:
            coefficient["cycle", length] += weight
            continue
        start = occupied.index(0)
        run = 0
        for step in range(1, length + 1):
            if occupied[(start + step) % length]:
                run += 1
            elif run:
                coefficient["run", run] += weight
                run = 0
    return coefficient


def check_cover_difference():
    # Enumerate column-site masks independently of the face-difference proof.
    for n in (4, 6, 8):
        base = cycle_rank(n, n)
        cover = cycle_rank(2 * n, n)
        difference = {key: 2 * base[key] - cover[key] for key in base.keys() | cover.keys()}
        nonzero = {key: value for key, value in difference.items() if value}
        expected = {("cycle", n): 2, ("run", n): -2 * n, ("run", n - 1): 2 * n}
        assert nonzero == expected


def bessel_bounds(order):
    """Positive I_order(1) series, remainder at most twice the next term."""
    term = F(1, 2**order * factorial(order))
    total = F(0)
    for k in range(25):
        total += term
        term /= 4 * (k + 1) * (order + k + 1)
    return total, total + 2 * term


GRID = 10**90


def floor_grid(value):
    return F(floor(value * GRID), GRID)


def ceil_grid(value):
    return -floor_grid(-value)


def character_ratios():
    h_lo, h_hi = bessel_bounds(1)
    ratios = {}
    for label in range(1, 7):
        lo, hi = bessel_bounds(label + 1)
        ratios[label] = floor_grid(lo / h_hi), ceil_grid(hi / h_lo)
    return ratios


def log_gram(exponent, ratios):
    # Labels 1 through 5 are explicit. After label 6 each summand has
    # ratio at most (8/7)^2 / 16^exponent by GL4.
    lo = sum((n + 1)**2 * ratios[n][0]**exponent for n in range(1, 6))
    hi = sum((n + 1)**2 * ratios[n][1]**exponent for n in range(1, 6))
    hi += 2 * 7**2 * ratios[6][1]**exponent
    lo, hi = floor_grid(lo), ceil_grid(hi)
    return floor_grid(lo - lo**2 / 2), ceil_grid(hi - hi**2 / 2 + hi**3 / 3)


def check_contrast():
    ratios = character_ratios()
    r_lo, r_hi = ratios[1]
    assert F(6, 25) <= r_lo <= r_hi <= F(1, 4)
    t_lo, t_hi = r_lo**8, r_hi**8
    l11, l12, l22 = (log_gram(exponent, ratios) for exponent in (24, 32, 40))
    assert min(l11[0], l12[0], l22[0]) > 0
    lo = t_lo**2 * l11[0] - 2 * t_hi * l12[1] + l22[0]
    hi = t_hi**2 * l11[1] - 2 * t_lo * l12[0] + l22[1]
    assert lo <= hi < 0
    # The direction of division here uses the negative sign of both endpoints.
    lo /= t_lo**2 * r_lo**48
    hi /= t_hi**2 * r_hi**48
    assert lo <= hi < F(-3, 2)
    scale = 10_000
    return floor(lo * scale), ceil(hi * scale), scale


def main():
    moment = F(1)
    for j in range(1, 6):
        moment *= F(2 * j - 1, 2 * j + 2)
        if j == 1:
            assert moment == F(1, 4)
    assert moment == F(21, 512)
    check_geometry()
    check_cover_difference()
    lo, hi, scale = check_contrast()
    trace_cap = F(201, 200)
    variance_floor = 1 + 3 * F(6, 25) * F(8, 49) - 4 * F(49, 204)**2
    assert 1 + F(1, 4)**4 * (1 + F(3, 24)) + 10 * F(1, 24)**4 < trace_cap
    assert F(29, 125)**4 * trace_cap**2 < F(6, 25)**4 * variance_floor
    assert 4 * (5**12)**2 * F(6, 25)**24 > 4
    print("Haar moments, induced caps, connected grids and box boundaries verified.")
    print("Column-mask inversion reproduces the symbolic cycle difference for N = 4, 6, 8.")
    print("The rational lower bound on the annulus eigenvalue ratio exceeds (29/125)^4.")
    print(f"Signed log contrast divided by tau^2 x^4 lies in [{lo}/{scale}, {hi}/{scale}].")
    print("The connected-grid lower bound exceeds 4 at L = 5^12.")


if __name__ == "__main__":
    main()
