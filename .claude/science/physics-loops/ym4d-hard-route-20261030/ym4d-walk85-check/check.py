"""Exact arithmetic for row 2177. No dependence on the row 2176 programs."""

from fractions import Fraction as Q
from resource import RUSAGE_SELF, getrusage
import sys


def lower_ratio(z):
    return 1 / (4 / z + z / 6)


def forced_fugacity(s):
    cube = 48 * s**6
    first = 8 * s**4 + 6 * cube
    last = 4 * s**4
    assert 2 * first < 1
    price = cube + last / (1 / first - 2)
    return s + Q(19, 6) * s * price


def enclosure(value, scale):
    lower = value * scale // 1
    assert lower < value * scale < lower + 1
    return lower, lower + 1, scale


radius_cap = Q(100027, 500000)
bare = lower_ratio(Q(17, 20))
assert 1 < 15600 * radius_cap**6 < 15600 * bare**6
print("F-a: 15600 R^6 =", 15600 * bare**6)
for z, passes in [(Q(329, 400), False), (Q(823, 1000), True)]:
    scaled_power = 15600 * lower_ratio(z)**6
    assert (scaled_power > 1) == passes
    print("pole grid", z, enclosure(scaled_power, 10**6))
z = Q(329, 400)
q3_lower = z / (8 + z**2 / 10)
q2_upper = z / (6 + z * q3_lower)
refined = z / (4 + z * q2_upper)
assert refined > radius_cap
print("refined pole test at 329/400: r >= ", refined, "excess over cap", refined - radius_cap)
assert q3_lower > Q(1, 10)
hand_ratio = z / (4 + z*z / (6 + z/10))
assert refined > hand_ratio == Q(8004241, 40008810) > radius_cap
for z, passes in [(Q(407, 500), False), (Q(1629, 2000), True)]:
    value = forced_fugacity(lower_ratio(z))
    assert (value > radius_cap) == passes
    print("F-b", z, "LHS minus cap =", value - radius_cap)
    print("forced fugacity enclosure", enclosure(value, 10**9))
required = bare * (1 + 152 * bare**6)
assert Q(2087, 10000) < required < Q(6, 25)
print("rateNeeded lower bound =", required)

# Numerators of the *upper estimate*, prescribed by row 2169,
# ym4d-sheet/SheetChecks.lean, 'bounds'. Area indices run from 6 to 32.
short = dict(zip(range(6, 34, 2), (
    4, 0, 60, 256, 4107, 78368, 2766060, 81092480, 2191162615,
    55748854576, 1556595577334, 67644649055070, 5463279212402040,
    548770771551315392,
)))
corner_z = Q(6, 25)
tail_constant = corner_z * Q(43, 50)**2 * Q(12, 19)


def rooted_cut_prices(w):
    # Move the cutoff by two faces: add one short term and remove the
    # part of the old tail lost in the change of split.
    scaled = w / corner_z
    total = 12 * (4 * w**6 + 60 * w**10 + tail_constant * scaled**12)
    for area in range(12, 35, 2):
        yield total, area
        if area < 34:
            total += 12 * (short[area] * w**area
                           - tail_constant * scaled**area * (1 - scaled**2))


base_price, cut = min(rooted_cut_prices(bare))
assert cut == 34
assert enclosure(base_price, 10**9) == (12772130, 12772131, 10**9)
print("M2 minimum at zero charge: cut", cut, "12 G_b =", base_price)
print("M2 outward enclosure", enclosure(base_price, 10**9))
print("12 times tail alone", enclosure(12 * tail_constant * (bare / corner_z)**34, 10**7))

# Check the short directed-arithmetic argument independently of the cut scan.
assert 48 * Q(41, 200)**6 + Q(4, 3) * Q(6, 7)**32 > Q(129, 10**4)
assert 25 * bare**2 > Q(26597, 25000)
scale = 10**9
lower = 12 * scale * tail_constant * Q(25, 36)**17 // 1
for j in range(16, -1, -1):
    coefficient = 12 * scale * short.get(2*j, 0) // 25**j
    lower = coefficient + (26597 * lower) // 25000
assert lower == 12771003
assert Q(4, 3) * Q(291, 1000)**4 * Q(36, 49) > Q(7, 1000)
assert Q(7, 1000) * Q(17, 10) * 34 * (2 + Q(16, 33)) > 1

step = Q(1, 2000)
charge = Q(0)
cells = 0
while True:
    w = bare * (1 + Q(17, 10) * charge)
    if w >= corner_z:
        break
    price, _ = min(rooted_cut_prices(w))
    assert price > charge + step
    charge += step
    cells += 1
    # Darwin reports bytes; Linux reports KiB.
    peak = getrusage(RUSAGE_SELF).ru_maxrss * (1 if sys.platform == "darwin" else 1024)
    if peak > 2_000_000_000:
        raise MemoryError("row 2177 process memory limit")
assert cells == 193
print("M2 cells checked", cells, "first grid point with w >= 6/25", charge)
