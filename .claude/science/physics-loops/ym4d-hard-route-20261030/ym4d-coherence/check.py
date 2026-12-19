"""Exact arithmetic diagnostics for row 2145. The note gives the hand proofs."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial


def colour(site, axis):
    rotation = (0, 2, 3, 1)
    value = axis
    for other, coordinate in enumerate(site):
        if coordinate % 2:
            value ^= rotation[axis ^ other]
    return value


def step(site, axis):
    result = list(site)
    result[axis] += 1
    return tuple(result)


def plaquette(site, first, second):
    return ((site, first), (step(site, first), second),
            (step(site, second), first), (site, second))


def check_flat_corner():
    # The integer amplitude is 24 times the test amplitude in (1).
    amplitudes = {}
    faces = []
    for site in product(range(-2, 3), repeat=4):
        for axis in range(4):
            if site[axis] == 2 or colour(site, axis) >= 2:
                continue
            far = sum(abs(x) == 2 for j, x in enumerate(site) if j != axis)
            numerator = 24 if site[axis] in (-1, 0) else 16
            amplitudes[site, axis] = numerator // 2**far
        for first, second in combinations(range(4), 2):
            if site[first] < 2 and site[second] < 2:
                faces.append(plaquette(site, first, second))

    numerator = 0
    for face in faces:
        a, b = [amplitudes[edge] for edge in face if edge in amplitudes]
        numerator += 2 * a * b
    quotient = F(numerator, sum(value**2 for value in amplitudes.values()))
    assert len(amplitudes) == 1000 and len(faces) == 2400
    assert quotient >= F(68, 13)
    print(f"Flat corner, direct quotient {quotient}, analytic floor 68/13")


def check_forest():
    neighbours = defaultdict(list)
    edges = 0
    for site in product(range(3), repeat=4):
        for axis in range(4):
            if site[axis] < 2 and colour(site, axis) >= 2:
                other = step(site, axis)
                neighbours[site].append(other)
                neighbours[other].append(site)
                edges += 1
    unseen = set(neighbours)
    sizes = []
    while unseen:
        stack = [unseen.pop()]
        size = 0
        while stack:
            site = stack.pop()
            size += 1
            for other in neighbours[site]:
                if other in unseen:
                    unseen.remove(other)
                    stack.append(other)
        sizes.append(size)
    rank = edges - len(neighbours) + len(sizes)
    assert (edges, len(neighbours), len(sizes), rank) == (108, 81, 2, 29)
    print(f"Corner forest, component sizes {sorted(sizes)}, chord count {rank}")


def m_interval(t):
    a = t*t / 4
    partial = sum(a**j / (factorial(j) * factorial(j+1)) for j in range(4))
    assert a <= F(9, 16)
    return partial, partial + F(50, 49) * a**4 / 2880


def exp_interval(y):
    assert 0 <= y <= F(3, 10)
    partial = sum(y**j / factorial(j) for j in range(5))
    return partial, partial + F(20, 19) * y**5 / 120


def check_prices():
    moment = F(1)
    for j in range(1, 6):
        moment *= F(2*j - 1, 2*j + 2)
        if j == 1:
            assert moment == F(1, 4)
    assert moment == F(21, 512)
    assert F(68, 13) * F(47, 49) > 5
    assert 2 * F(7, 22) * F(293, 294)**2 / (3*7**3) > F(1, 1630)
    assert 2 * F(8, 25) / (3*7**3) < F(1, 1600)
    e_lower = sum(F(1, factorial(k)) for k in range(7))
    e_upper = sum(F(1, factorial(k)) for k in range(5)) + F(1, 100)
    assert F(2718, 1000) < e_lower < e_upper < F(2719, 1000)
    assert 1095 < F(2718, 1000)**7 < F(2719, 1000)**7 < 1100
    assert 1100 * F(142, 100) < 1600 and 1095 * F(149, 100) > 1630
    assert 1095 * F(12, 10) > 1296
    assert (29*F(735, 100) - F(72, 10) - 1) / 1296 > F(157, 1000)
    assert (29*F(74, 10) - 7 - 1) / 1296 < F(4, 25)

    assert m_interval(F(147, 100))[1] < exp_interval(F(2591, 10000))[0]
    assert m_interval(F(126, 125))[0] > exp_interval(F(124, 1000))[1]
    assert m_interval(F(3, 2))[0] > exp_interval(F(269, 1000))[1]
    assert m_interval(F(36, 35))[1] < exp_interval(F(1295, 10000))[0]
    assert 2*F(2591, 10000) - F(35, 12)*F(124, 1000) < F(157, 1000)
    assert 2*F(269, 1000) - F(35, 12)*F(1295, 10000) > F(4, 25)

    t = F(21, 10)
    assert 1 + t*t/8 + t**4/192 > F(33, 20) and e_upper < F(33, 20)**2
    floor = 1 - F(35, 12)*F(36, 25)**2 / 8
    assert floor == F(61, 250)
    assert sum(F(7, 10)**j / factorial(j) for j in range(4)) > 2
    assert 1296*floor > 348*F(7, 10)
    double_floor = 1 - F(3, 4)*F(7, 10)**2 / F(11, 24)
    assert double_floor == F(109, 550) and 1296*double_floor > 348*F(7, 10)
    print("Pressure allowance strictly between 157/1000 and 4/25")
    print("Necessary price test has unique cutoff strictly between 49/100 and 1/2")
    print("At both registered couplings the tested upper estimate exceeds one")


if __name__ == "__main__":
    check_flat_corner()
    check_forest()
    check_prices()
