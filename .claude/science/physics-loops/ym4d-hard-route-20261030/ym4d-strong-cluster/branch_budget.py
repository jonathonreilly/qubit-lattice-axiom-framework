"""Exact secondary checks for FINISH row 1892. The proofs are in the note."""

import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
import os
from pathlib import Path
import resource
import subprocess
import sys


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def memory_guard():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    unit = 1 if sys.platform == "darwin" else 1024
    if peak * unit > 1_500_000_000:
        raise MemoryError("Replay exceeded the resident memory budget")
    return peak * unit


def path_counts(terminals, unavailable=frozenset(), start=0):
    counts = [0] * 8

    def visit(ray, visited, length):
        for other in range(8):
            if other in visited or other == (ray ^ 1):
                continue
            if frozenset((ray, other)) in unavailable:
                continue
            if other in terminals:
                counts[length + 1] += 1
            else:
                visit(other, visited | {other}, length + 1)

    visit(start, {start}, 0)
    return counts


def path_weight(counts, weight=Q(9, 40)):
    return sum(n * weight ** j for j, n in enumerate(counts))


def check_paths():
    bounds = [0, 1, 4, 17, 60, 216, 504, 504]
    require(all(n <= maximum for n, maximum in zip(path_counts({2}), bounds)),
            "two-endpoint simple paths")
    require(path_weight(bounds) < Q(98, 100), "two-endpoint polynomial")
    for a in (2, 3, 4, 5, 6, 7):
        for b in (0, 1, 4, 5, 6, 7):
            unavailable = {frozenset((0, a)), frozenset((2, b))}
            require(path_weight(path_counts({2}, unavailable)) < Q(88, 100),
                    "two endpoints with a known edge at each")
    require(path_counts({2, 4, 6}) == [0, 3, 6, 21, 42, 42, 0, 0],
            "first path among four endpoints")
    for a in (2, 3, 4, 5, 6, 7):
        weight = path_weight(path_counts({2, 4, 6}, {frozenset((0, a))}))
        require(weight < Q(113, 100), "first path with a known start edge")
    memory_guard()


def check_stronger_vertex_counts():
    grid, cylinder, torus = Q(47, 200), Q(23, 100), Q(11, 50)
    rays = set(range(8))
    for target in (1, 2):
        for left in rays - {0, 1}:
            for right in rays - {target, target ^ 1}:
                excluded = {frozenset((0, left)), frozenset((target, right))}
                counts = path_counts({target}, excluded)
                require(path_weight(counts, torus) < Q(67, 100), "torus final path")
                require(path_weight(counts, cylinder) <= Q(78, 100), "one winding axis, final path")
                if target == 2:
                    require(path_weight(counts, grid) < Q(4, 5), "grid final path")
    for size in (4, 6, 8):
        for selection in combinations(rays, size):
            odds = set(selection)
            paired = {i for i in odds if (i ^ 1) in odds}
            start = min(paired or odds)
            for other in rays - {start, start ^ 1}:
                counts = path_counts(odds - {start}, {frozenset((start, other))}, start)
                bound = {4: Q(113, 100), 6: Q(115, 100), 8: 5 * torus}[size]
                require(path_weight(counts, torus) <= bound, f"{size} odd rays")
                if size == 4 and len(paired) <= 2:
                    require(path_weight(counts, cylinder) <= Q(5, 4), "one winding axis, first path")
                if size == 4 and not paired:
                    require(path_weight(counts, grid) < Q(31, 25), "extreme grid vertex")
    require(5 * torus * Q(115, 100) * Q(113, 100) * Q(67, 100) < 1,
            "complete torus vertex")
    memory_guard()


def shift(point, axis, amount):
    return tuple(x + amount if k == axis else x for k, x in enumerate(point))


def boundary(cell):
    axes, base = cell
    result = set()
    for axis in axes:
        others = tuple(k for k in axes if k != axis)
        result.add((others, base))
        result.add((others, shift(base, axis, 1)))
    return result


def cofaces(cell):
    axes, base = cell
    for axis in range(len(base)):
        if axis not in axes:
            larger = tuple(sorted((*axes, axis)))
            yield larger, base
            yield larger, shift(base, axis, -1)


def face_links(faces):
    return set().union(*(boundary(face) for face in faces))


def check_fifteen(dim, expected):
    square = ((0, 1), (0,) * dim)
    rim = boundary(square)
    cubes = list(cofaces(square))
    seen = set()
    for first_cube in cubes:
        first = boundary(first_cube)
        first_links = face_links(first)
        for second_cube in cubes:
            if second_cube == first_cube:
                continue
            second = boundary(second_cube)
            for join in second - {square}:
                for third_cube in cofaces(join):
                    if third_cube == second_cube:
                        continue
                    third = boundary(third_cube)
                    if (face_links(third) & first_links) - rim:
                        continue
                    support = frozenset(first | (second ^ third))
                    require(len(support) == 15 and support not in seen,
                            "distinct fifteen-face three-page supports")
                    seen.add(support)
            memory_guard()
    require(len(seen) == expected, "fifteen-face count at its middle square")


def check_fourteen():
    origin = (0,) * 4
    seen = set()
    for axes in combinations(range(4), 3):
        for sides in product((0, 1), repeat=3):
            facets = [boundary((tuple(i for i in range(4) if i != k),
                                shift(origin, k, side)))
                      for k, side in zip(axes, sides)]
            for retained in range(3):
                other = [face_set for i, face_set in enumerate(facets) if i != retained]
                support = frozenset(facets[retained] | (other[0] ^ other[1]))
                require(len(support) == 14 and support not in seen,
                        "unique fourteen-face triple")
                seen.add(support)
    require(len(seen) == 96, "fourteen-face count per translation")


def check_nineteen():
    square = ((0, 1), (0, 0, 0, 0))
    rim = boundary(square)
    cubes = list(cofaces(square))
    cube_faces = {cube: boundary(cube) for cube in cubes}
    extensions = {}
    for cube, faces in cube_faces.items():
        extensions[cube] = [(join, child, boundary(child)) for join in faces - {square}
                            for child in cofaces(join) if child != cube]

    paired_caps = set()
    for first, second in combinations(cubes, 2):
        for _, _, left_extension in extensions[first]:
            left = (cube_faces[first] ^ left_extension) - {square}
            left_links = face_links(left)
            for _, _, right_extension in extensions[second]:
                right = (cube_faces[second] ^ right_extension) - {square}
                if face_links(right) & left_links == rim:
                    paired_caps.add(frozenset(left | right | {square}))

    forked_caps = set()
    for first in cubes:
        left = cube_faces[first] - {square}
        left_links = face_links(left)
        for second in cubes:
            if second == first:
                continue
            for a, b in combinations(extensions[second], 2):
                shared_links = face_links(a[2]) & face_links(b[2])
                attaching_links = boundary(a[0]) & boundary(b[0])
                if a[0] == b[0] or shared_links != attaching_links:
                    continue
                right = (cube_faces[second] ^ a[2] ^ b[2]) - {square}
                if face_links(right) & left_links == rim:
                    forked_caps.add(frozenset(left | right | {square}))
    require(len(paired_caps) >= 858 and len(forked_caps) >= 616, "nineteen-face counts")
    require(not paired_caps & forked_caps, "distinct nineteen-face classes")
    require(all(len(s) == 19 for s in paired_caps | forked_caps), "nineteen faces per cap pair")
    memory_guard()


def rim_band(rim, edges):
    return {((axis[0], direction[0] + 2), base + position)
            for axis, base in rim for direction, position in edges}


def check_small_slab_examples():
    square = ((0, 1), (0, 0, 0, 0))
    other = (square[0], shift(square[1], 0, 1))
    rim = boundary(square) ^ boundary(other)
    chord, = boundary(square) & boundary(other)

    def level(face, height):
        return face[0], shift(face[1], 2, height)

    def wall(edge, height):
        return tuple(sorted((*edge[0], 2))), shift(edge[1], 2, height)

    outer = {level(face, height) for face in (square, other) for height in (0, 2)}
    outer.update(wall(edge, height) for edge in rim for height in (0, 1))
    for disc in ({wall(chord, 0), wall(chord, 1)}, {wall(chord, 1), level(square, 1)},
                 {level(square, 1), level(other, 1)}):
        support = outer | disc
        degrees = Counter(edge for face in support for edge in boundary(face))
        require(len(support) == 18 and set(degrees.values()) == {2, 3},
                "small slab with two internal squares")
        require({edge for edge, degree in degrees.items() if degree == 3}
                == set.symmetric_difference(*(boundary(face) for face in disc)),
                "single six-link rim of the eighteen-face slab")

    origin = square[1]
    shell = set()
    for missing in (0, 1, 2):
        axes = tuple(axis for axis in range(4) if axis != missing)
        shell ^= boundary((axes, origin))
    require(len(shell) == 12, "twelve-face outer shell")
    shell_links = face_links(shell)
    examples = 0
    for face in shell:
        for cube in cofaces(face):
            cap = boundary(cube)-{face}
            if face_links(cap) & shell_links == boundary(face):
                degrees = Counter(edge for part in shell | cap for edge in boundary(part))
                require(len(shell | cap) == 17 and {edge for edge, d in degrees.items() if d == 3}
                        == boundary(face) and min(degrees.values()) == 2, "seventeen-face common rim")
                examples += 1
    require(examples > 0, "seventeen-face test geometry exists")
    memory_guard()


def check_annular_patches(parts, sizes, branch_degrees):
    support = set().union(*parts)
    incidences = {}
    for face in support:
        for link in boundary(face):
            incidences.setdefault(link, set()).add(face)
    require([len(p) for p in parts] == sizes and len(support) == sum(sizes), "disjoint patch areas")
    degrees = [len(faces) for faces in incidences.values()]
    require(all(size == 2 or size in branch_degrees for size in degrees), "annular link degrees")
    require(all(degrees.count(size) == count for size, count in branch_degrees.items()), "annular branch links")
    for part in parts:
        reached = {next(iter(part))}
        pending = list(reached)
        while pending:
            for link in boundary(pending.pop()):
                incident = incidences[link]
                if len(incident) == 2:
                    new_faces = incident - reached
                    reached.update(new_faces)
                    pending.extend(new_faces)
        require(reached == part, "exact degree-two patch")
    return incidences


def check_bridge_examples():
    square = ((0, 1), (0, 0))
    extra = ((0, 1), (1, 0))
    left_rim = boundary(square)
    right_rim = left_rim ^ boundary(extra)
    left = rim_band(left_rim, boundary(((0, 1), (-1, 0))))
    right = rim_band(right_rim, boundary(((0, 1), (2, 0))))
    bridge = (rim_band(left_rim, [((0,), (0, 0))]) | rim_band(right_rim, [((0,), (1, 0))])
              | {((0, 1), (1, 0, 1, 0))})
    incidences = check_annular_patches([left, bridge, right], [16, 11, 24], {3: 10})
    for include_left, include_right in product((False, True), repeat=2):
        subset = bridge | (left if include_left else set()) | (right if include_right else set())
        require(any(len(incident & subset) % 2 for incident in incidences.values()),
                "no binary cycle uses the joining annulus")

    def detour(level):
        steps = range(min(0, level), max(0, level))
        first = [((1,), (0, y)) for y in steps] + [((0,), (i, level)) for i in (0, 1)]
        second = [((0,), (i, level)) for i in (2, 3)] + [((1,), (4, y)) for y in steps]
        return rim_band(left_rim, first) | rim_band(right_rim, second) | {((0, 1), (1, 0, 2, level))}

    early = rim_band(left_rim, [((0,), (0, 0))])
    late = (rim_band(left_rim, [((0,), (1, 0))]) | rim_band(right_rim, [((0,), (i, 0)) for i in (2, 3)])
            | {((0, 1), (1, 0, 2, 0))})
    cap = {((0, 1), (0, 0, 1, 0))}
    parts = [detour(-1), detour(1), early, late, cap]
    incidences = check_annular_patches(parts, [31, 31, 4, 17, 1], {3: 14})
    masks = [{link for link, faces in incidences.items() if len(faces & part) % 2} for part in parts]
    span = {frozenset()}
    for mask in masks:
        span |= {value ^ mask for value in span}
    require(len(span) == 8 and all(masks), "rank-three boundary in the final residual")
    require(masks[1] ^ masks[2] ^ masks[3] == set(), "the 52 odd faces have empty boundary")
    other_cap = rim_band(left_rim, [((1,), (1, 0))]) | {((0, 1), (0, 0, 1, 1))}
    larger = [detour(-2), detour(2), early, late, cap, other_cap]
    fourth = check_annular_patches(larger, [41, 41, 4, 17, 1, 5], {3: 10, 4: 4})
    require(all(len(incident & (larger[0] | larger[1])) % 2 == 0 for incident in fourth.values()),
            "the 82 odd faces have empty boundary")
    memory_guard()


def projected_count(area, span, excess=0):
    h = area - 4 * span - excess
    positions = 3 * span**2 * (span + 1)
    two_cubes = comb(span**3, 2)
    fillings = {0: 1, 6: span**3, 10: two_cubes, 12: two_cubes, 14: comb(span**3, 3)}
    if span == 2 and h >= 16:
        fillings.update({surface: 256 for surface in range(16, h+1, 2)})
    total = 0
    for surface, choices in fillings.items():
        if surface > h:
            continue
        levels = sum(comb(positions, j) * (2**span - 1) ** j
                     for j in range((h - surface) // 2 + 1))
        total += choices * (span + 1) ** surface * levels
    return total


def square_section_count(area, span):
    allowance = area - 4 * span - 2
    if allowance < 0:
        return 0
    coeffs = [1] + [0] * allowance
    for level in range(span + 1):
        new_coeffs = coeffs.copy()
        for surface, count in ((6, 2), (10, 12), (14, 90), (16, 864)):
            choices = count if level in (0, span) else (surface - 1) * count
            for total in range(surface - 2, allowance + 1):
                new_coeffs[total] += choices * coeffs[total - surface + 2]
        coeffs = new_coeffs
    return 3 * span**2 * (span + 1) * coeffs[allowance]


def check_area_bounds():
    bounds = {6: (4, 98), 10: (60, 2), 12: (50_000, 30),
              14: (2_100_000, 36), 16: (66_000_000, 33),
              18: (2_500_000_000, 36), 20: (230_000_000_000, 95)}
    for area, (count, millionths) in bounds.items():
        if area >= 12:
            positions = sum(projected_count(area, span)
                            for span in range(2, (area - 2) // 4 + 1))
            require(Q(area, 6) * (128 + 4 * positions) <= count,
                    f"area {area} count")
        require(count * Q(17, 100) ** area < Q(millionths, 10**6),
                f"area {area} weighted charge")
    short_limits = {6: 98, 10: 2, 12: 1, 14: 2, 16: 2, 18: 2, 20: 2, 22: 4, 24: 12}
    for area, count in MINIMAL_COUNTS.items():
        require(count * Q(17, 100)**area < Q(short_limits[area], 10**6),
                f"sharper charge at area {area}")
        if area <= 10:
            continue
        per_axis = sum(projected_count(area, span, 2) + square_section_count(area, span)
                       for span in range(2, (area - 2) // 4 + 1))
        require(Q(area, 6) * (128 + 4*per_axis) <= count, f"minimal cycles at area {area}")


MINIMAL_COUNTS = {6: 4, 10: 60, 12: 1200, 14: 65000, 16: 2300000, 18: 75000000,
                  20: 2800000000, 22: 260000000000, 24: 34000000000000}


CUT_COUNTS = {6: 4, 10: 60, 12: 256, 14: 4200, 16: 80000, 18: 2800000, 20: 84000000,
              22: 2300000000, 24: 58000000000, 26: 16*10**11, 28: 85*10**12, 30: 62*10**14}


def check_square_section_recursion():
    for area, limit in CUT_COUNTS.items():
        if area < 12:
            continue
        one_cap = 4*area*CUT_COUNTS.get(area-4, 0)
        two_cycles = 2*area*sum(count*CUT_COUNTS.get(area-2-size, 0) for size, count in CUT_COUNTS.items())
        projections = sum(projected_count(area, span, 2*span) for span in range(2, (area-4)//6+1))
        require(one_cap+two_cycles+Q(area, 6)*(128+4*projections) <= limit, f"cut sections at {area}")
    q = Q(201, 1000)
    finite = sum(count*q**area for area, count in CUT_COUNTS.items())
    tail = sum(r*(q/r)**n for r, n in [(Q(47, 200),32),(Q(23, 100),40),(Q(11, 50),60)])
    require(finite < Q(31, 100000) and finite+tail < Q(9, 2000), "new minimal-cycle radius budget")
    w, v, d = Q(197, 12500), Q(33, 2000), Q(9, 2000)
    u0, u = Q(11, 500), Q(47, 2000)
    require(w*(1+u0)**15 < u0 and v*(1+u)**15 < u, "fifteen-slot component roots")
    saving = 3*w/4 + Q(5, 6)*(18*w**2+423*w**3) + Q(3, 4)*(11346*w**4+329175*w**5)
    require(8*(w*(1+u0)**18-saving) < Q(46, 1000), "leaf charge at seventeen fiftieths")
    require(v*(1+u)**18*(1+4*u)/(1-14*u) < Q(41, 1000), "component derivative with fifteen slots")
    exponent = Q(46, 1000)+4*d+80*d*Q(41, 1000)
    require(Q(1853, 10000)*(1+exponent+exponent**2/(2*(1-exponent/3))) < q, "odd weight at 17/50")
    require(v*(1+u)**20 < Q(27, 1000), "even root at 17/50")
    require(d+Q(5, 2)*d*Q(27, 1000)+Q(1, 5)*Q(4, 25)**6 < Q(1, 202), "full budget at 17/50")


def polynomial_product(left, right, bound):
    result = [0]*(bound+1)
    for i, a in enumerate(left):
        if a:
            for j in range(min(bound-i, len(right)-1)+1):
                result[i+j] += a*right[j]
    return result


def check_hexagon_sections():
    counts = CUT_COUNTS.copy()
    require(all(n == 6 or value*100000 <= 5**n for n, value in counts.items()), "hexagon induction base")
    require(235**324 * 230**234 * 220**67 > 231**625, "uniform random-cut radius")
    for size in (32, 34, 36, 38):
        series = [counts.get(n, 0) for n in range(size+1)]
        one = series.copy()
        one[0] = 1
        square = 4*size*counts.get(size-4, 0) + 2*size*polynomial_product(series, series, size)[size-2]
        total = Q(square)
        for h, rims in ((2, 72), (3, 16)):
            power = [1]
            for _ in range(h-1):
                power = polynomial_product(power, one, size)
            anchored = polynomial_product(series, power, size)
            families = polynomial_product(one, power, size)
            families[0] = 0
            pairs = polynomial_product(families, families, size)
            anchored_pairs = polynomial_product(anchored, anchored, size)
            base = size-6-2*h
            choices = 2*sum(families[base+2*u] for u in range(1, h+1))
            choices += sum(pairs[base+2*u] for u in range(2, 2*h))
            choices += anchored_pairs[base+4*h]
            total += Q(size*rims, 6)*choices
        projection = sum(projected_count(size, span, 4*span) for span in range(2, (size-4)//8+1))
        leftover = Q(size, 6)*(128+4*projection)
        require(leftover*10**7 < 5**size, f"sections with at least eight edges at {size}")
        counts[size] = 5**size // 100000
        require(total+leftover <= counts[size], f"square and hexagon recursion at {size}")
    q, budget = Q(26, 125), Q(21, 5000)
    finite = sum(value*q**n for n, value in CUT_COUNTS.items())
    require(finite < Q(4, 10000) and 4*Q(26, 25)**38 < 18, "finite mass at 26/125")
    radius = Q(231, 1000)
    require(radius*(q/radius)**40 < Q(36, 10000), "all winding and lifted tails")
    w, v, u0, u = Q(167, 10000), Q(349, 20000), Q(3, 125), Q(51, 2000)
    require(w*(1+u0)**15 < u0 and v*(1+u)**15 < u, "component roots at seven twentieths")
    saving = 3*w/4 + Q(5, 6)*(18*w**2+423*w**3) + Q(3, 4)*(11346*w**4+329175*w**5)
    require(8*(w*(1+u0)**18-saving) < Q(51, 1000), "leaf components at seven twentieths")
    require(v*(1+u)**18*(1+4*u)/(1-14*u) < Q(473, 10000), "descendant components at seven twentieths")
    exponent = Q(51, 1000)+4*budget+80*budget*Q(473, 10000)
    exp_bound = 1+exponent+exponent**2/(2*(1-exponent/3))
    require(Q(763, 4000)*exp_bound < q and v*(1+u)**20 < Q(29, 1000), "marks at seven twentieths")
    require(budget+Q(5, 2)*budget*Q(29, 1000)+Q(1, 5)*Q(17, 100)**6 < Q(1, 202),
            "full budget at seven twentieths")


def check_charges():
    x = Q(9, 40)
    require(x * Q(151, 200) ** 22 < Q(48, 100000), "lifted tail")
    require(Q(1, 5) * Q(11, 25) ** 8 < Q(29, 100000), "torus tail")
    rho = Q(401, 100) * Q(7, 40) ** 4 * Q(11, 8) ** 2
    require(rho < Q(1, 140), "band norm")
    require(12 * rho * 380 * (2 * rho) ** 3 / (1 - 26 * rho) < Q(1, 8000),
            "tube tail from four bands")
    extra = 4224 * (Q(401, 100) * Q(7, 40) ** 5 * Q(9, 25) ** 11
                    + 10 * Q(401, 100) ** 2 * Q(7, 40) ** 16)
    require(extra < Q(1, 25000), "size-sixteen cap charge")
    require(360 * Q(9, 25) ** 15 + 1464 * Q(9, 25) ** 16 + extra
            + Q(1, 10**6) + Q(1, 10**7) < Q(1, 4000), "complete short charge")
    d0, d1 = Q(55, 100000), Q(12, 1000)
    two_sheets, three_sheets = d1 * d0, Q(9, 4) * d1 * d0**2
    books = ((Q(7, 2) * Q(12, 5)**2 * Q(7, 10) + 18) * two_sheets
             + (Q(5600, 6) + Q(35000, 15)) * three_sheets)
    require(books < Q(1, 4000), "all common-loop books")
    other = (Q(1, 4000) + Q(38, 100000) + Q(3, 20000) + Q(1, 5000)
             + Q(1, 2**24) + Q(1, 10**8) + Q(1, 20000) + Q(3, 50000) + Q(11, 10**6))
    require(other + Q(32, 100000) + Q(2, 10**6) + Q(13, 2000)
            < Q(1, 125), "remainder sufficient for the numerical test")
    require(other + Q(75, 100000) + Q(1, 100000) + Q(107, 2000)
            < Q(1, 18), "remainder sufficient for KP")
    require(2220 * 12 * Q(1, 10) * Q(23, 10) / 875**2 > Q(1, 125),
            "four-dimensional obstruction")
    require(9810 * Q(23, 10) / 1600**2 > Q(1, 125), "five-dimensional obstruction")
    require(2220 * 2 * Q(1, 10) * Q(23, 10) / 300**2 > Q(1, 125),
            "circle obstruction")
    obstruction = (224 * 12 * Q(49, 500)**2 * Q(21, 10) / 130000
                   + 12 * Q(49, 500) * Q(231, 100) / 960**2
                   * (2220 + Q(18240, 51) * Q(31, 25)))
    require(obstruction > Q(1, 125), "four-dimensional obstruction at five thirds")
    memory_guard()


def check_parity_and_sheet_trees():
    grid, torus = Q(47, 200), Q(11, 50)
    cylinder, q = Q(23, 100), Q(79, 400)
    short = sum(count * q**area for area, count in MINIMAL_COUNTS.items())
    require(short < Q(85, 100000), "short binary cycles")
    d = Q(9, 2000)
    require(short + grid * (q / grid)**26 + cylinder * (q / cylinder)**40 + torus * (q / torus)**60 < d,
            "total minimal-cycle bound at 79/400")
    w, v = Q(303, 20000), Q(159, 10000)
    require(w * Q(5119, 5000)**19 < Q(119, 5000), "unmarked even component")
    savings = (3*w/4 + Q(5, 6)*(18*w**2 + 495*w**3) + Q(3, 4)*(16206*w**4 + 583947*w**5))
    require(8 * (w * Q(5119, 5000)**18 - savings) < Q(6, 125), "leaf component charge")
    require(v * Q(1026, 1000)**19 < Q(26, 1000), "marked even component")
    require(v * Q(1026, 1000)**18 / (1 - 18*Q(26, 1000)) < Q(6, 125),
            "marked component derivative")
    exponent = Q(6, 125) + 4*d + 8*10*d*Q(6, 125)
    exp_upper = 1 + exponent + exponent**2 / (2*(1 - exponent/3))
    require(Q(109, 600) * exp_upper < q, "odd effective weight")
    require(v * Q(1026, 1000)**20 < Q(27, 1000), "root component")
    require(d + Q(5, 2)*d*Q(27, 1000) + Q(3, 10)*Q(27, 100)**6 < Q(1, 202), "full rooted sum")

    tilt = Q(43, 250)
    entries = [Q(330, 10**6) * Q(86, 85)**20,
               grid * (tilt / grid)**22, torus * (tilt / torus)**40]
    for moment, limit in enumerate([Q(7, 10000), Q(15, 1000), Q(8, 25)]):
        require(sum(area**moment * term for area, term in zip((20, 22, 40), entries)) < limit,
                f"marked sheet moment {moment}")
    tree, charge = Q(7, 1000), Q(1, 125)
    require(tree + 10 * tree**2 < charge, "sheet tree charge")
    second = 10 * charge**2 * Q(8, 25) / 2
    second += 10 * Q(12, 1000) * (10 * charge * Q(15, 1000)) * (1 + 20 * tree)
    require(second < Q(27, 100000), "trees with at least two even loops")

    choices = {3: ((1, 1), (3, 1)), 4: ((0, 3), (2, 2), (4, 3)),
               5: ((1, 6), (3, 6), (5, 12)), 6: ((0, 15), (2, 18), (4, 24), (6, 60))}
    for valence, rows in choices.items():
        for even, count in rows:
            odd = valence - even
            base = {3: 1, 4: 1, 5: 6 if even == 1 else 10, 6: 45}[valence]
            local = base if valence == 3 else base * Q(3, 2)**even
            upper = (Q(21, 5)**(valence - 1) * local * Q(63, 20)**(1 - odd // 2)
                     / (2**valence * 3**even * count))
            power = odd // 2 - 1 + max(0, even - 1)
            require(upper <= Q(5, 2)**power, f"valence {valence}, even labels {even}")
    charge = Q(3, 250)
    pair = 17 * Q(12, 1000) * Q(55, 100000)
    larger = 8 * charge**2 * Q(8, 25) / 2 + 16 * Q(12, 1000) * 8 * charge * Q(15, 1000)
    require(pair + larger < Q(3, 5000), "all tree valences")
    charge, tree = Q(9, 1000), Q(77, 10000)
    first = 11 * charge * Q(15, 1000)
    larger = 11 * charge**2 * Q(8, 25) / 2 + 11 * Q(12, 1000) * first * (1 + 12 * tree)
    pair = 10 * Q(4, 3)**6 * Q(12, 1000) * Q(55, 100000)
    require(pair + Q(51, 100) * larger < Q(56, 100000), "cyclic cactus charge")
    k, charge = Q(16, 5), Q(1, 400)
    larger = 2 * (k * charge**2 * Q(8, 25) / 2 + k**2 * Q(12, 1000) * charge * Q(15, 1000))
    require(11 * Q(12, 1000) * Q(55, 100000) + larger < Q(9, 100000), "trivalent cactus charge")

    new_entries = [Q(125, 10**6)*Q(86, 85)**24, grid*(tilt/grid)**26,
                   cylinder*(tilt/cylinder)**40, torus*(tilt/torus)**60]
    for moment, limit in enumerate([Q(1, 4000), Q(62, 10000), Q(16, 100)]):
        require(sum(area**moment * term for area, term in zip((24, 26, 40, 60), new_entries)) < limit,
                f"sharper sheet moment {moment}")
    d0, d1, first_moment, second_moment = Q(184, 10**6), Q(46, 10000), Q(62, 10000), Q(16, 100)
    charge = Q(1, 200)
    require(17*d1*d0 + 4*charge**2*second_moment + 16*d1*8*charge*first_moment < Q(1, 20000),
            "final all-valence tree charge")
    charge, tree = Q(3, 1000), Q(11, 4000)
    larger = 11*charge**2*second_moment/2 + 11*d1*(11*charge*first_moment)*(1+12*tree)
    require(10*Q(4, 3)**6*d1*d0 + Q(51, 100)*larger < Q(3, 50000), "final even cactus charge")
    k, charge = Q(16, 5), Q(1, 1000)
    larger = 2 * (k*charge**2*second_moment/2 + k**2*d1*charge*first_moment)
    require(11*d1*d0 + larger < Q(11, 10**6), "final trivalent cactus charge")
    memory_guard()


def check_sheet_cut_networks():
    q, s = Q(106, 625), Q(13, 120)*Q(106, 625)
    v, u = Q(37, 2000), Q(1, 25)
    sheet, added = Q(17, 100000), Q(4, 125)
    exp_bound = lambda x: 1 + x + x**2 / (2*(1-x/3))
    z = Q(91, 500)
    require(q*exp_bound(2*added) < z and s*exp_bound(3*sheet) < v, "sheet cut area marks")
    require(v*(1+u)**19 < u, "connected added patches")
    first = u*(1+u)*(1+2*u)/(1-18*u)
    require(first < Q(161, 1000) and Q(153, 200)*u*(1+u) < added, "added-patch moments")
    sheet_count = Q(25, 10**6)*Q(91, 85)**24
    for radius, area in [(Q(47, 200), 26), (Q(23, 100), 40), (Q(11, 50), 60)]:
        sheet_count += radius*(z/radius)**area
    require(sheet_count < Q(1, 2000) and Q(101, 300)*sheet_count < sheet, "cut-sheet area sum")
    require(12*sheet + 12*Q(153, 200)*Q(5, 4)*sheet*(first+u*(1+u)) < Q(1, 400),
            "connected sheet-cut networks")
    constant, charge = Q(401, 100), Q(36, 10000)
    require(8*constant*Q(11, 100000) < charge, "closed patch descendants")
    first = constant*charge*Q(29, 10000)
    pairs = 2*constant**2*Q(22, 10000)*Q(84, 10**6)
    larger = constant*charge**2*Q(77, 1000)/2 + 8*constant*Q(22, 10000)*first
    require(pairs+larger < Q(3, 250000), "cumulants with zero patch-boundary rank")
    w0, w1, h = Q(337, 10**6), Q(42, 10**6), Q(9, 1000)
    moment0, moment1, moment2 = Q(26, 625), Q(161, 1000), Q(9, 4)
    tilted = Q(93, 5000)
    require(s*exp_bound(h) < tilted and tilted*(1+u)**19 < u, "one open patch, area mark")
    derivative = (1+6*u+6*u**2)/(1-18*u) + 18*(u+3*u**2+2*u**3)/(1-18*u)**2
    require(u*(1+u)*derivative/(1-18*u) < moment2, "second connected-patch moment")
    patch_root = 5*10*w0*moment1 + 10*h**2*moment2/2 + 20*10*w1*moment1
    require(patch_root < Q(1, 200), "one open patch, rooted there")
    m1, m2 = Q(29, 10000), Q(77, 1000)
    marked_sheet = 16*constant*m1*10*moment0/(1-8*constant*m1)
    sheet_root = (4*constant*Q(22, 10000)*10*moment0 + 16*constant*m1*10*h*moment1
                  + 16*constant*charge*m2*10*moment0 + 8*constant*m1*marked_sheet)
    require(marked_sheet < Q(86, 1000) and sheet_root < Q(33, 1000), "one open patch, rooted on sheet")
    d0, d1 = Q(184, 10**6), Q(46, 10000)
    pair, triple = d1*d0, Q(9, 4)*d1*d0**2
    small = Q(33, 8)
    charges = [Q(25, 6)**2*Q(79, 10**6), 14*Q(25, 6)**2*pair, 5*6*small**3*pair/3,
               11*7*small**3*triple, 56*6*small**5*triple/15]
    limits = [Q(138, 100000), Q(21, 100000), Q(60, 100000), Q(2, 10**6), Q(1, 100000)]
    require(all(value < limit for value, limit in zip(charges, limits)) and sum(limits) < Q(9, 4000),
            "patches with one common nonzero boundary")
    further = Q(1, 400) + Q(3, 100000) + Q(9, 10000) + Q(3, 250000) + Q(9, 4000)
    require(Q(13, 2000)-further == Q(101, 125000), "final literal allowance")
    require(Q(107, 2000)-further-Q(1, 25) == Q(122, 15625), "final physical allowance")


def check_corner_cover():
    a, x = Q(3, 4), Q(3, 20)
    g = 1+x
    upper = {2: Q(47, 40), 3: Q(6, 5), 4: Q(5, 4), 5: Q(4, 3), 6: Q(17, 12)}
    for k, bound in upper.items():
        h = 6-k
        square = (g**k-k*x)**2 + h*x*(g**k-1)**2 + (g**h-1-h*x)*g**(2*k)
        require(square < bound**2, f"corner factor with {k} active neighbours")
    for size in range(3, 9):
        for active in combinations(range(8), size):
            # In a known graph of minimum degree two, three active vertices make a triangle.
            possible = sum((j ^ 1) != k for j, k in combinations(active, 2))
            if possible < size:
                continue
            charge = a**size*g**(possible-size)
            for vertex in set(range(8)) - set(active):
                charge *= upper[size - int((vertex ^ 1) in active)]
            require(charge < 1, "complete corner step")
    require(a**13 > Q(7, 10)**11, "vertex-cover radius on a rectangular torus")

    def short(w):
        return 4*w**6 + 60*w**10 + 66*w**11 + 1800*w**12

    even = Q(57, 1000)
    odd = Q(7, 20)
    require(short(even)+Q(1, 5)*(Q(51, 100)**14+Q(11, 20)**40) < Q(1, 50000),
            "pure-even rooted budget")
    w = Q(26, 25)*Q(33, 25)*(even+odd/80)
    require(Q(33, 25)**16 > 80 and w < Q(3, 4)*Q(9, 80), "small odd-face fraction")
    require(w/Q(21, 200) < Q(81, 100) and Q(26, 25)**96 > 40, "marked mixed-area tail")
    require(short(Q(17, 200))+Q(1, 5)*(Q(3, 4)**14+Q(81, 100)**40) < Q(1, 250),
            "rooted budget with diluted odd weights")
    cycle_budget = Q(9, 5000)
    require(odd/(33*even) < Q(19, 100), "odd-cycle fugacity")
    require(Q(71, 50)**10 > 33 and 1/(1-cycle_budget/6) < Q(1001, 1000), "one-in-ten area marks")
    require(even*Q(26, 25)*Q(71, 50)*Q(1001, 1000) < Q(3, 4)*Q(9, 80),
            "one-in-ten common area weight")
    require(Q(26, 25)**60 > 10 and Q(1, 250)*cycle_budget < Q(1, 125000),
            "nonempty odd-cycle charge")
    memory_guard()


def check_odd_cycle_trees():
    z, marked, budget = Q(93, 500), Q(19, 100), Q(9, 5000)
    coefficient = Q(9, 1000)
    require(4*(1+coefficient)/(1-coefficient)**3 < Q(25, 6), "odd patch coefficient")
    require((z/Q(106, 625))**16 > Q(25, 6), "pure-odd area mark")
    entries = [(10, Q(100, 10**6)*Q(19, 17)**10), (24, Q(25, 10**6)*Q(19, 17)**24)]
    one_cycle = 0
    for radius, size in [(Q(47, 200), 26), (Q(23, 100), 40), (Q(11, 50), 60)]:
        entries.append((size, radius*(marked/radius)**size))
        one_cycle += radius*(z/radius)**max(32, size)
    require(sum(term for _, term in entries) < budget, "pure-odd rooted cycle count")
    require(sum(size*term for size, term in entries) < Q(9, 200), "pure-odd first moment")
    require(z/(1-8*budget) < marked, "pure-odd descendants")
    require(one_cycle < Q(1, 5000) and one_cycle+8*budget*Q(9, 200) < Q(9, 10000),
            "pure-odd supports with at most one patch per sixteen faces")


def check_combined_budget():
    short = sum(count*Q(17, 100)**n for n, count in CUT_COUNTS.items() if n >= 12)
    require(short < Q(1, 10**6), "finite mass from twelve through thirty")
    radii = [(Q(47, 200), 32), (Q(23, 100), 40), (Q(11, 50), 60)]

    def moments(z, include_cubes=False):
        entries = [(30, Q(1, 10**6)*(z/Q(17, 100))**30)]
        if include_cubes:
            entries.extend([(6,4*z**6),(10,60*z**10)])
        entries.extend((n,r*(z/r)**n) for r,n in radii)
        return [sum(n**j*term for n,term in entries) for j in (0, 1, 2)]

    q, tilt = Q(106, 625), Q(43, 250)
    d0, d1 = Q(13, 10**6), Q(46, 100000)
    m0, m1, m2 = Q(18, 10**6), Q(63, 100000), Q(23, 1000)
    require(all(x < cap for x, cap in zip(moments(q), (d0,d1))), "closed patch moments")
    require(all(x < cap for x, cap in zip(moments(tilt), (m0,m1,m2))), "marked closed patch moments")
    v, u = Q(93, 5000), Q(29, 1000)
    animal0, animal1, animal2 = Q(33, 1000), Q(66, 1000), Q(23, 100)
    slope = (1+6*u)/(1-14*u)
    require(v*(1+u)**15 < u and v*(1+u)**20 < animal0, "fifteen-slot connected animal root")
    require(animal0*slope < animal1 and animal0*(slope**2+20*u*(1+u)/(1-14*u)**3) < animal2,
            "fifteen-slot connected animal moments")
    sheet = Q(38, 10**6)
    require(moments(Q(91, 500))[0] < Q(11, 100000) and Q(101, 300)*Q(11, 100000) < sheet,
            "sheet cuts with the new count")
    require(12*sheet+12*Q(153, 200)*Q(5, 4)*sheet*(animal1+animal0) < Q(1, 2000),
            "combined sheet-cut charge")
    odd = moments(Q(19, 100), True)
    require(odd[0] < Q(7, 10000) and odd[1] < Q(18, 1000), "marked pure-odd cycle moments")
    require(Q(1, 5000)+8*Q(7, 10000)*Q(18, 1000) < Q(31, 100000), "combined pure-odd charge")
    c, d, h = Q(401, 100), Q(6, 10000), Q(15, 10000)
    w0, tree, first = Q(53, 10**6), Q(73, 10**6), Q(16, 10**7)
    require(c*d0 < w0 and c*m0 < tree and 8*tree < d and c*d*m1 < first and 20*tree < h,
            "closed patch descendants in the combined estimate")
    require(2*c**2*d1*d0+c*d**2*m2/2+8*c*d1*first < Q(1, 4000000), "combined zero-rank charge")
    pair, three = Q(11, 10000)*Q(113, 10**6), Q(9, 4)*Q(11, 10000)*Q(113, 10**6)**2
    small = Q(33, 8)
    same = (Q(25, 6)**2*d0+14*Q(25, 6)**2*pair+10*small**3*pair
            + 11*7*small**3*three + 56*6*small**5*three/15)
    require(same < Q(7, 20000), "combined common-boundary charge")
    root = 50*w0*animal1+5*h**2*animal2+200*first*animal1
    marked = 16*c*m1*10*animal0/(1-8*c*m1)
    other = 40*c*d1*animal0+160*c*m1*h*animal1+160*c*d*m2*animal0+8*c*m1*marked
    require(root < Q(2, 10000) and marked < Q(14, 1000) and other < Q(31, 10000),
            "combined single nonzero boundary charge")
    require(root+other < Q(13, 4000), "sharper single nonzero boundary charge")
    require(Q(21, 5)*Q(53, 100000)*Q(128, 100000) < Q(3, 10**6), "alternating trivalent sheets")
    av, au = Q(189, 10000), Q(3, 100)
    require(av*(1+au)**15 < au and av*(1+au)**20 < Q(342, 10000), "even annular components")
    require(av*(1+au)**20-av-20*av**2-490*av**3 < Q(11, 2000), "even annuli from four faces")
    require(moments(Q(7, 40))[0] < Q(32, 10**6) and moments(Q(7, 40))[1] < Q(9, 10000),
            "cap-free trivalent odd sheets")
    require(2*Q(11, 2000)*Q(9, 10000)+3*Q(32, 10**6)*Q(7, 100) < Q(17, 10**6),
            "cap-free trivalent graph charge")
    cut_radius = Q(231, 1000)
    entries = [(30, (Q(86, 85)**30)/10**6),
               (38, 4*Q(86, 100)**32/100000),
               (40, cut_radius*(tilt/cut_radius)**40)]
    tight_moments = (Q(4, 10**6), Q(14, 100000), Q(5, 1000))
    for power, cap in enumerate(tight_moments):
        require(sum(n**power*x for n, x in entries) < cap, "closed moments from the uniform torus cuts")
    m0, m1, m2 = tight_moments
    d1 = m1
    w0 = tree = Q(17, 10**6)
    d, first, h = Q(14, 100000), Q(1, 10**7), Q(35, 100000)
    require(c*m0 < tree and 8*tree < d and c*d*m1 < first and 20*tree < h,
            "sharpened single-boundary tree constants")
    root = 50*w0*animal1+5*h**2*animal2+200*first*animal1
    marked = 16*c*m1*10*animal0/(1-8*c*m1)
    other = 40*c*d1*animal0+160*c*m1*h*animal1+160*c*d*m2*animal0+8*c*m1*marked
    require(marked < Q(31, 10000) and root+other < Q(9, 10000),
            "single nonzero boundary after the six-edge section cuts")
    further = (Q(1, 2000)+Q(3, 100000)+Q(31, 100000)+Q(1, 4000000)+Q(7, 20000)
               +Q(9, 10000)+Q(3, 10**6)+Q(17, 10**6)+Q(3, 4000))
    require(Q(3, 2000)+further < Q(11, 2500) and Q(107, 2000)-further > Q(253, 5000)
            and Q(253, 5000)-Q(11, 500) == Q(143, 5000), "combined final residual allowances")
    cap, annulus, child = Q(49, 500), Q(1, 250), Q(21, 200)
    even, u = Q(23, 1250), Q(28, 1000)
    require(even*(1+u)**15 < u and even*(1+u)**20 < Q(32, 1000), "even patch shape sum")
    capped = even*(1+u)**18
    coefficient = Q(51, 50)
    require(coefficient*(Q(32, 1000)-even-20*even**2-490*even**3) < annulus,
            "rooted two-boundary patches")
    require(coefficient*(capped-even-18*even**2-423*even**3) < Q(33, 10000)
            and 3*coefficient*(capped-(18*even**2+423*even**3)/3) < Q(84, 1000),
            "patches at a specified odd sheet")
    odd = Q(17, 1000)
    extension = 1 + Q(5, 2)*odd + 5*child + (5*child)**2/2
    require(extension < Q(171, 100) and cap+annulus*extension < child, "free trivalent seam")
    require(2*(Q(84, 1000)+Q(33, 10000)*extension) < Q(18, 100), "descendants on an odd sheet")
    h = Q(18, 100)
    require(coefficient*q*(1+h+h**2/(2*(1-h/3))) < Q(26, 125), "odd sheets at the torus radius")
    marked = annulus*Q(5, 2)*odd/(1-5*annulus*(1+5*child))
    seam = Q(5, 2)*odd+5*(1+5*child)*marked
    require(marked < Q(18, 100000) and seam < Q(44, 1000) and odd+seam*(cap+2*annulus*extension) < Q(11, 500),
            "all mixed trivalent networks with one or two boundaries")
    memory_guard()


def check_simple_loop_boundaries():
    even = Q(23, 1250)
    shape = (Q(32, 1000)-even-20*even**2-490*even**3
             -(13440-8)*even**4-(395395-2000)*even**5)
    require(shape < Q(71, 50000), "even shapes with at least two boundaries")
    odd_tree, even_tree = Q(7, 10000), Q(1, 250)
    odd_site, even_site = Q(43, 25), Q(62, 25)
    require((Q(389, 2000)/Q(106, 625))**4 > odd_site, "odd cycle area coefficient")
    sheet_mark = 2*odd_tree+4*even_tree
    hole_mark = 5*odd_tree+10*even_tree
    require(Q(389, 2000)/(1-sheet_mark) < Q(99, 500), "simple-loop sheet mark")
    require(even_site*Q(71, 50000)/(1-2*hole_mark) < even_tree, "simple-loop even object mark")
    require(5*Q(3, 5)**3 >= 1 and 15 < (3*Q(3, 5))**6
            and Q(3, 2)*Q(3, 5)/(1-hole_mark) < 1, "extra even boundary and marked child")
    tail = Q(231, 1000)*Q(6, 7)**40
    require(Q(99, 85)**30/10**6+Q(4, 100000)+tail < odd_tree, "simple-loop odd cycle root")
    marked = 10*even_tree*odd_tree/(1-20*even_tree)
    require(odd_tree+marked < Q(3, 4000), "simple-loop patches with at least two boundaries")
    saving = Q(44, 125)
    require(Q(4, 5)*Q(11, 20)+(1-Q(11, 20))*Q(47, 200) < Q(11, 20)
            and Q(4, 5)**2*Q(11, 20) == saving, "right-angle cutoff in the cycle decoder")
    radius = Q(231, 1000)
    v, u = Q(19, 1000), Q(3, 100)
    area = v*(1+u)**20
    removed = [(1,1), (2,20), (3,490), (4,13440-8), (5,395395-2000)]
    shape = area-sum(n*v**f for f,n in removed)
    derivative = area*(1+6*u)/(1-14*u)-sum(f*n*v**f for f,n in removed)
    odd_tree, even_tree = Q(6, 10000), Q(55, 10000)
    require(v*(1+u)**15 < u and even_site*shape < even_tree and even_site*derivative < Q(1, 25),
            "intersecting odd and even boundary walks")
    require(even/(1-Q(5, 2)*odd_tree-5*even_tree) < v
            and Q(389, 2000)/(1-2*odd_tree-4*even_tree) < Q(1, 5), "intersecting boundary marks")
    require(Q(20, 17)**30/10**6+Q(4, 100000)+saving*radius*(Q(1, 5)/radius)**40 < odd_tree
            and odd_tree*(1+Q(1, 8)) < Q(3, 4000), "intersecting boundaries through the fixed face")
    theta, cap_site, k, z = Q(131, 200), Q(89, 50), Q(557, 100), Q(49, 250)
    require(5 < (2*theta)**6 and 4*theta**3 > 1 and
            theta*(Q(262, 100)+Q(51, 5)*Q(9, 1000)/(1-Q(18, 1000))) < cap_site,
            "odd one-boundary coefficient")
    require(k**2*theta**4 > cap_site**3 and z**4 > Q(106, 625)**4*cap_site,
            "minimal odd cycles with cap patches")
    large = Q(139, 5000)
    require(even*(1+large)**15 < large and even*(1+large)**20 < Q(3185, 100000)
            and Q(3185, 100000)-sum(n*even**f for f,n in removed) < Q(127, 100000),
            "sharper even patch shape")
    tenth = Q(20, 9)*comb(154, 8)*even**10
    require(tenth < Q(65, 10**6) and even*Q(31, 2)*Q(15, 14)**14 < Q(19, 25)
            and Q(65, 10**6)/(1-Q(19, 25)) < Q(275, 10**6), "even cap tail from ten")
    odd_tree, even_tree = Q(18, 5000), Q(89, 20000)
    hole = 5*odd_tree+10*even_tree
    require((even_site*Q(127, 100000)+(Q(19, 4)-even_site)*Q(275, 10**6))/(1-2*hole) < even_tree
            and Q(9, 10)/(1-hole) < 1, "long even caps with descendants")
    sheet_mark = 2*odd_tree+4*even_tree
    exp_upper = 1+sheet_mark+sheet_mark**2/(2*(1-sheet_mark/3))
    require(z*exp_upper < Q(201, 1000) and 4*Q(201, 200)**38 < 5
            and Q(176, 625)*radius*Q(201, 231)**40 < Q(27, 100000)
            and k*Q(63, 100000) < odd_tree, "odd caps at arbitrary simple-loop valence")
    cap_charge = odd_tree-Q(1, 800)+10*even_tree*odd_tree/(1-20*even_tree)
    require(4*k*z**6 > Q(1, 800) and cap_charge < Q(13, 5000), "branched cap root")
    require(Q(11, 2500)+Q(13, 5000) == Q(7, 1000) and Q(253, 5000)-Q(13, 5000) == Q(6, 125)
            and Q(6, 125)-Q(11, 500) == Q(13, 500), "second residual allowances")
    memory_guard()


def check_nine_twenty_fifths():
    def exp_upper(x):
        return 1+x+x**2/(2*(1-x/3))

    beta, mark = Q(9, 25), Q(543, 500)
    correction = 1+beta**2/(24+beta**2/2)
    wo, w = Q(389, 2000), Q(7, 400)
    require(Q(217, 200)*Q(10001, 10000)*Q(20001, 20000) < mark and
            mark*beta/(2*correction) < wo and mark*beta**2/(8*correction) < w,
            "Bessel and full-row estimates at nine twenty-fifths")
    q, radius, budget = Q(53, 250), Q(231, 1000), Q(31, 10000)
    require(sum(n*q**f for f,n in CUT_COUNTS.items()) < Q(52, 100000)
            and 4*(5*q)**38 < 37 and Q(176, 625)*radius*(q/radius)**40 < Q(22, 10000),
            "uniform cycle mass at 53/250")
    v, u0, u = Q(181, 10000), Q(13, 500), Q(11, 400)
    require(w*(1+u0)**15 < u0 and w*exp_upper(10*budget) < v and v*(1+u)**15 < u,
            "even shape marks at nine twenty-fifths")
    saving = 3*w/4+Q(5, 6)*(18*w**2+423*w**3)+Q(3, 4)*(11346*w**4+329175*w**5)
    require(8*(w*(1+u0)**18-saving) < Q(57, 1000) and
            v*(1+u)**18*(1+4*u)/(1-14*u) < Q(54, 1000) and v*(1+u)**20 < Q(32, 1000),
            "leaf and marked even components at nine twenty-fifths")
    exponent = Q(57, 1000)+4*budget+80*budget*Q(54, 1000)
    require(wo*exp_upper(exponent) < q and
            budget+Q(5, 2)*budget*Q(32, 1000)+Q(1, 5)*Q(18, 100)**6 < Q(1, 202),
            "complete rooted sum at nine twenty-fifths")
    require(budget+Q(5, 2)*budget*Q(32, 1000)+Q(1, 5)*Q(18, 100)**6 < Q(21, 6250)
            and 5*Q(21, 6250) < Q(17, 1000) and Q(8, 125)+Q(17, 1000) < Q(101, 1800)+Q(1, 40),
            "stronger area mark at nine twenty-fifths")
    beta, kp, weight = Q(4, 11), Q(17, 1000), Q(1077, 1000)
    correction = 1+beta**2/(24+beta**2/2)
    even_correction = 1+beta**2/(48+Q(3, 5)*beta**2)
    wo, w = Q(487, 2500), Q(177, 10000)
    require(exp_upper(Q(101, 1800)+kp)*Q(10001, 10000)*Q(20001, 20000) < weight
            and weight*beta/(2*correction) < wo and weight*beta**2/(8*correction*even_correction) < w,
            "leading Wilson coefficients at four elevenths")
    v, u0, u = Q(183, 10000), Q(263, 10000), Q(281, 10000)
    saving = 3*w/4+Q(5, 6)*(18*w**2+423*w**3)+Q(3, 4)*(11346*w**4+329175*w**5)
    require(w*(1+u0)**15 < u0 and 8*(w*(1+u0)**18-saving) < Q(57, 1000)
            and w*exp_upper(10*budget) < v and v*(1+u)**15 < u,
            "component bounds at four elevenths")
    require(v*(1+u)**18*(1+4*u)/(1-14*u) < Q(56, 1000) and v*(1+u)**20 < Q(33, 1000)
            and wo*exp_upper(Q(57, 1000)+4*budget+80*budget*Q(56, 1000)) < q,
            "odd descendant mark at four elevenths")
    require(5*(budget+Q(5, 2)*budget*Q(33, 1000)+Q(1, 5)*Q(18, 100)**6) < kp,
            "smaller KP charge closes the full sum")
    memory_guard()


def check_arbitrary_patch_contacts():
    def tree_bound(x, stem):
        return stem*(40*x**4+9000*x**5+135000*x**6/(1-15*x))

    def exp_upper(x):
        return 1+x+x**2/(2*(1-x/3))

    radius, even, coefficient = Q(231, 1000), Q(23, 1250), Q(62, 25)
    odd_mark = Q(389, 2000)
    a, e = Q(6, 10000), Q(1, 1000)
    require(odd_mark*exp_upper(8*a+16*e) < Q(1, 5) and even*exp_upper(10*a+20*e) < Q(19, 1000)
            and Q(176, 625)*radius*Q(200, 231)**40 < Q(22, 100000),
            "arbitrary contacts for patches with two Haar words")
    for w,u,x,stem in [(Q(19, 1000), Q(29, 1000), Q(1, 40), 2),
                       (Q(1, 50), Q(31, 1000), Q(27, 1000), Q(21, 10)),
                       (Q(39, 2000), Q(3, 100), Q(26, 1000), 2)]:
        require(w*(1+5*u)**3 < u and w*(1+5*u)**2 < x
                and 1+20*u/(1-15*x) < stem, "marked cyclic patch and its stem")
    second = tree_bound(Q(27, 1000), Q(21, 10))
    require(coefficient*tree_bound(Q(1, 40), 2) < e and coefficient*8*second < Q(11, 1000)
            and a+Q(11, 1000)*10*a/(1-20*Q(11, 1000)) < Q(7, 10000),
            "arbitrary-contact charge")
    w, a, e, v = Q(39, 2000), Q(65, 100000), Q(15, 10000), Q(192, 10000)
    require(odd_mark**12 > Q(106, 625)**12*Q(401, 100)
            and odd_mark*exp_upper(8*a+16*e) < Q(201, 1000) and even*exp_upper(11*a+22*e) < v,
            "marks when all large patches are allowed")
    first = Q(14, 10**6)
    require(Q(4, 11)*5**11*comb(36, 10)*w**12 < first and 5*w*Q(37, 12)*Q(3, 2)**2 < Q(7, 10),
            "large arbitrary patch tail")
    require(coefficient*tree_bound(Q(26, 1000), 2)+10*first/Q(3, 10) < e
            and coefficient*10*second+10*first*(12/Q(3, 10)+Q(7, 10)/Q(3, 10)**2) < Q(2, 100),
            "large arbitrary patch moments")
    require(4*odd_mark**6 > Q(1, 5000) and a-Q(1, 5000)+Q(2, 100)*11*a/(1-22*Q(2, 100)) < Q(3, 4000),
            "all large patches and all contacts")
    z, cycle = Q(39, 200), Q(23, 10000)
    require(z**5 > 2*Q(106, 625)**5 and z*exp_upper(8*cycle) < Q(1, 5) and
            4*Q(57, 100000) < cycle and 16*z**6 > Q(87, 100000) and
            4*Q(57, 100000)-Q(87, 100000) < Q(3, 2000), "moderate-density fundamental pairings")
    eta, a, e = Q(101, 100), Q(1, 1000), Q(18, 10000)
    z = eta*odd_mark
    require(Q(25, 24)*Q(106, 625) < odd_mark and z*exp_upper(8*a+16*e) < Q(204, 1000)
            and 4*Q(102, 100)**38 < 9 and Q(176, 625)*radius*Q(204, 231)**40 < Q(46, 100000),
            "exceptional-patch density and odd charge")
    v, vp = Q(197, 10000), Q(205, 10000)
    u, up, x, stem = Q(31, 1000), Q(33, 1000), Q(264, 10000), Q(203, 100)
    require(eta*even*exp_upper(11*a+22*e) < v and eta*even*exp_upper(20*a+40*e) < vp,
            "density-discounted even marks")
    require(v*(1+5*u)**3 < u and v*(1+5*u)**2 < x and 1+20*u/(1-15*x) < stem
            and vp*(1+5*up)**3 < up and vp*(1+5*up)**4 < Q(38, 1000),
            "exceptional and cyclic even roots")
    cost, tail = Q(107, 100000), Q(16, 10**6)
    require(coefficient*tree_bound(x, stem) < cost and Q(4, 11)*5**11*comb(36, 10)*v**12 < tail
            and cost+10*tail/Q(3, 10)+Q(10, 2500)*Q(38, 1000) < e, "even root under the density condition")
    lu, lx, branch = (1+5*u)/(1-10*u), 1/(1-10*u), 15*x/(1-15*x)
    require(lu+branch*lx+(6+branch)*lx < 13 and 1+20*up/(1-10*up) < 2 and
            13*cost+10*tail*(12/Q(3, 10)+Q(7, 10)/Q(3, 10)**2) < Q(22, 1000),
            "derivatives for the discounted trees")
    base, defect = Q(22, 1000), Q(31, 100000)
    marked = (11*base+20*defect)*a/(1-22*base-40*defect)
    require(marked < Q(5, 10000) and 4*z**6 > Q(1, 5000) and a+marked-Q(1, 5000) < Q(13, 10000)
            and Q(11, 2500)-Q(3, 4000)+Q(13, 10000) == Q(99, 20000),
            "charge at positive density of exceptional short patches")
    memory_guard()


def check_upper_endpoint():
    b, t, r = Q(33, 20), Q(931, 2500), Q(969, 10000)
    require(b/(4+b**2/(6+b**2/(8+b**2/10))) > t and t*b/(6+b**2/8) > r,
            "rational Bessel lower bounds at 33/20")
    l = Q(101, 1800)
    for n, mark in [(14, Q(218, 100)), (15, Q(231, 100)), (19, Q(289, 100))]:
        term = partial = Q(1)
        for order in range(1, 6):
            term *= n*l/order
            partial += term
        require(partial > mark, "lower area mark for the finite obstruction")
    total = (224*12*r**2*t**12*Q(218, 100)+2220*12*r*t**14*Q(231, 100)
             +28006*12*r*t**18*Q(289, 100))
    require(total > Q(1, 125), "finite obstruction at 33/20")
    b0, f0, adjoint0 = Q(13, 20), Q(159, 1000), Q(17, 1000)
    require(b0/(4+b0**2/6) > f0 and f0*b0/(6+b0**2/8) > adjoint0
            and 2220*12*adjoint0*f0**14*Q(231, 100) > Q(1, 150000000),
            "explicit positive charge at the requested coupling")
    b, u, v = Q(41, 25), Q(371, 1000), Q(963, 10000)
    upper_t = b/(4+b**2/(6+b**2/8))
    upper_ratio = b/(6+b**2/(8+b**2/10))

    def side_tail(area):
        relative = Q(13, 50)**area
        return (relative/(1-relative)**2+2*relative/(1-relative))/2

    short = Q(7, 1000)
    long = Q(19, 10000)
    require(upper_t < u and upper_ratio < Q(13, 50) and upper_t*upper_ratio < v and
            (1+side_tail(4))*(1+side_tail(8))-1 < short and (1+side_tail(5))*(1+side_tail(8))-1 < long,
            "full-spin finite family lower bracket")

    def pages(cap, outer, tail):
        return 4*u**outer*(3*v**cap+Q(13, 10)*u**(cap-1)*tail)

    full_spin = (224*Q(220, 100)*pages(2, 12, short)+2220*Q(233, 100)*pages(1, 14, long)
                 +28006*Q(291, 100)*pages(1, 18, long))
    require(full_spin < Q(79, 10000), "full-spin finite family below threshold at 41/25")


def check_comparisons():
    c = 3
    require(Q(217, 200) * c/18 * Q(43, 40) < Q(389, 2000), "K7 odd row")
    require(Q(217, 200) * c/243 * Q(9, 8) < Q(7, 400), "K7 even row")
    b = Q(1, 4)
    require((Q(109, 100) * b/2)**2 * 2 < Q(389, 2000)**2, "circle odd row")
    require((Q(109, 100) * b**2/8)**2 * 2 < Q(7, 400)**2, "circle even row")

    b, mass, single = Q(7, 50), Q(41, 10000), Q(7, 1250)
    require(Q(219, 200) * b/(1-b**2/6) * Q(59, 100) * Q(11, 10) < Q(1, 10),
            "five-dimensional odd row")
    require(Q(219, 200)**5 * Q(10001, 10000)**3 * Q(153, 50)**2 < Q(7, 4)**5,
            "five-dimensional even row")
    require(6 * Q(1, 10)**6 + Q(1, 7)*Q(7, 10)**10 < mass, "five-dimensional cycles")
    require(28*single + 14*mass < Q(1, 4) and 12*single + 6*mass < Q(19, 200),
            "five-dimensional tree charges")
    h = 28*single
    cover = Q(1, 4) + h/3 + h**2/4 + h**3/6
    require(mass + single * (h**4/24 + 14*mass*cover) < Q(1, 230), "five-dimensional root")
    memory_guard()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lab-root", type=Path, default=Path.cwd(),
                        help="checkout root containing scripts/lab_ops.py")
    args = parser.parse_args()
    if os.getpriority(os.PRIO_PROCESS, 0) < 10:
        os.setpriority(os.PRIO_PROCESS, 0, 10)
    holder = f"row1892-strong-branch-{os.getpid()}"
    lock = [sys.executable, "-B", "scripts/lab_ops.py", "numeric-lock"]
    acquire = subprocess.run(lock + ["acquire", "--holder", holder, "--ttl-hours", "0.25",
                                     "--purpose", "exact secondary replay of row 1892"],
                             cwd=args.lab_root)
    if acquire.returncode:
        return acquire.returncode
    try:
        check_paths()
        check_stronger_vertex_counts()
        check_fourteen()
        check_fifteen(4, 148)
        check_fifteen(5, 654)
        check_nineteen()
        check_small_slab_examples()
        check_bridge_examples()
        check_area_bounds()
        check_square_section_recursion()
        check_hexagon_sections()
        check_charges()
        check_parity_and_sheet_trees()
        check_sheet_cut_networks()
        check_corner_cover()
        check_odd_cycle_trees()
        check_combined_budget()
        check_simple_loop_boundaries()
        check_nine_twenty_fifths()
        check_arbitrary_patch_contacts()
        check_upper_endpoint()
        check_comparisons()
        print(f"Exact secondary checks passed. Peak resident bytes {memory_guard()}. "
              f"Nice priority {os.getpriority(os.PRIO_PROCESS, 0)}. No Lean proof was run.")
    finally:
        subprocess.run(lock + ["release", "--holder", holder], cwd=args.lab_root, check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
