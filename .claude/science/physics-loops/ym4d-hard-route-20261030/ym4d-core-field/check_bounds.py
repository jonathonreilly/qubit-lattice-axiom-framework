"""Exact replay for FINISH row 1957. Run from any directory with python3 -I."""

import argparse
import json
from fractions import Fraction as F
from itertools import product
from math import factorial, lcm, prod
from pathlib import Path


def carbon_margin():
    """Read the integer profiles, using their symmetry instead of packed digits."""
    tables = Path(__file__).resolve().parents[1] / "carbon5/strong_edge_certificates.json"
    entry = json.loads(tables.read_text(), parse_float=str)["Bulk_2L_5041"]
    profiles = entry["profiles"]
    size = entry["P_full"]
    scale = entry["S_scale"]

    def mass(name):
        far, near = profiles[name]
        far_count = size - (2 * len(near) - 1)
        assert far_count >= 0
        return F(near[0] + 2 * sum(near[1:]) + far_count * far, scale)

    def root(direction, slot):
        return F(profiles[f"z{direction}"][1][slot], scale)

    cs, cc = F(entry["cs"]), F(entry["cc"])
    x = F(entry["beta"]) / 4
    normal = sum(mass(f"h{i}") for i in range(4))
    axial = mass("rung")
    normal_kick = x * root(1, 0) + cs * root(3, 0) + cc * root(2, 0)
    planar_kick = 4 * (cs * root(0, 1) + cc * root(1, 1))
    assert 0 <= normal < 1
    bulk = (normal_kick * (1 + normal) + 2 * planar_kick * axial) / (1 - normal)
    boundary = F(80, 2**34) + F(11520 * (size + 2), 2**40)
    q = bulk + boundary
    assert q == F(entry["q_upper"])
    assert F(1, 4096) < 1 - q < 1
    return 1 - q


def check_routing(periods, steps):
    """A finite geometry cross-check, independent of the lcm proof in the note."""
    assert sorted(axis for axis, _ in steps) == list(range(4))
    assert all(sign in (-1, 1) for _, sign in steps)
    unused = set(product(product(*(range(n) for n in periods)), range(4)))
    length = 4 * lcm(*periods)
    total = 0
    while unused:
        start = next(iter(unused))
        edge = start
        displacement = [0] * 4
        count = 0
        while edge in unused:
            unused.remove(edge)
            site, phase = edge
            axis, sign = steps[phase]
            displacement[axis] += sign
            endpoint = list(site)
            endpoint[axis] = (endpoint[axis] + sign) % periods[axis]
            edge = tuple(endpoint), (phase + 1) % 4
            count += 1
        assert edge == start and count == length
        assert all(abs(x) == length // 4 for x in displacement)
        total += 1
    assert total * length == 4 * prod(periods)


def face_relative_error(degree):
    """One-face relative Taylor remainder, uniform up through y = 3/5."""
    cap = F(3, 5)
    next_term = cap ** (degree + 1) / factorial(degree + 1)
    return F(5, 2) * next_term / (1 - cap / (degree + 2))


def plaquette_head_interval(y, degree=8):
    """Positive Taylor sums for both Haar integrals, rounded outward at 10^-12."""
    y = F(y)
    assert 0 <= y < degree + 2
    moments = [F(1), F(0)]
    for k in range(degree):
        moments.append(moments[k] * F(k + 1, k + 4))
    terms = [y**k / factorial(k) for k in range(degree + 1)]
    denominator = sum(term * moments[k] for k, term in enumerate(terms))
    numerator = sum(term * moments[k + 1] for k, term in enumerate(terms))
    tail = y**(degree + 1) / factorial(degree + 1) / (1 - y / (degree + 2))
    lower = 10**12 * numerator / (248832 * (denominator + tail))
    upper = 10**12 * (numerator + tail) / (248832 * denominator)
    return lower.numerator // lower.denominator, -(-upper.numerator // upper.denominator)


def fine_order(faces, bits):
    assert faces > 0 and bits >= 0
    degree = 0
    while faces * face_relative_error(degree) > F(1, 2 ** (bits + 3)):
        degree += 1
    return degree, faces * face_relative_error(degree)


def detour_norm_errors(edges, first_omitted, fine_error):
    """Finite-torus (D) bounds for the log series and the fine Taylor weights."""
    assert edges >= 1 and first_omitted >= 1 and 0 <= fine_error <= F(1, 8)
    ratio = F(65, 63) ** edges
    tau = 1 - 1 / ratio
    log_error = 2**edges * ratio * (
        tau**first_omitted / first_omitted + F(edges, 65) * tau ** (first_omitted - 1)
    )
    measure_error = 3 * fine_error * 2**edges * (ratio + F(edges, 65) * (ratio + ratio**2))
    return log_error, measure_error


def check_bounds():
    root = F(7, 15) ** 4 / (49 * (1 - F(7, 15)))
    assert root == F(49, 27000) and 4 * root < F(1, 128)
    assert F(128, 16 * 127) < F(1, 15)
    orbit = F(17, 16) * root
    head = root / 32
    assert orbit == F(833, 432000) < F(1, 512)
    assert head == F(49, 864000) < F(1, 16384)
    assert head + F(1, 2048) < F(1, 1024)
    assert F(36, 1024) + F(1, 64) < F(1, 16) and F(64, 15) < 5
    q = F(1, 2**47)
    assert q / (1 - q) < F(1, 2**46)
    plaquette_head = F(1, 3 * 64 * 6**4)
    assert plaquette_head == F(1, 248832)
    assert F(11, 25) * F(2, 5) * plaquette_head / 4 == F(11, 62208000)
    assert F(21, 64) < F(1, 2) and 16 * 128 * plaquette_head == F(2, 243)
    assert F(3, 32) * 17 * F(2, 243)**2 == F(17, 157464) < F(1, 8192)
    assert F(3, 32) * 5 * F(2, 243) == F(5, 1296) < F(1, 256)
    assert F(9, 32) * 5 * F(2, 243) == F(5, 432) and 8 * F(2, 243) < 1
    assert plaquette_head_interval(F(11, 25)) == (438541, 438542)
    assert plaquette_head_interval(F(13201, 30000)) == (438574, 438575)
    assert F(2048 * 438575, 10**12) < F(9, 10000)
    assert F(3, 32) * 17 * F(9, 10000)**2 < F(1, 750000)
    assert F(1, 6) + F(20, 4) == F(31, 6)
    fitted_tail = F(3 * 65, 32**2) * F(9, 10000)**4
    assert F(31, 6) * F(1, 10**6)**3 + fitted_tail < F(1, 10**12)
    assert F(1, 750000) + F(480, 10**12) + F(1, 2**27) < F(1, 64)

    s = F(20001, 20000)
    tau = s * F(441, 440)
    denominator = 1 - F(31, 5) * (tau - 1)
    assert denominator > 0 and F(83, 85) * tau / denominator < F(199, 200)
    assert F(11, 25) + F(1, 30720) < F(13201, 30000) < F(441, 1000)
    assert 8 * 2400 * 3 * 200 * 20001 < 2**38
    assert 2**25 >= 8 * 209 * 20000 and 4 + 4 * 25 + 38 - 209 == -67
    for y, n, contraction_cost, c_bits, side_bits, powers, scalar_bits in (
        (F(13201, 30000), 350, 400, 33, 16, 23, 27),
        (F(441, 1000), 1000, 40000, 42, 18, 32, 64),
    ):
        t = (1 + F(1, n)) * y / F(11, 25)
        den = 1 - F(31, 5) * (t - 1)
        assert den > 0 and F(83, 85) * t / den < 1 - F(1, contraction_cost)
        assert 8 * 2400 * 3 * contraction_cost * (n + 1) < 2**c_bits
        assert 2**side_bits >= 8 * n * powers
        assert 2 + 4 * side_bits + c_bits + 6 * (2 - powers) == -scalar_bits

    margin = carbon_margin()
    square = 2**40
    block_links = 6 * square**2 + 2 * square
    endpoint = F(5041, 10000) + margin / (30720 * block_links)
    assert 480 * (endpoint - F(5041, 10000)) == margin / (64 * block_links)
    assert F(5041, 10000) < endpoint < F(3, 5)
    assert 10**47 * 2**74 < 2**234 and 6 * block_links < 2**86
    for delta_bits, side_bits, pressure_bits, scalar_bits in (
        (234, 292, 606, 270), (12, 68, 162, 74)
    ):
        distance_bits = delta_bits + 44
        assert F(1, 2**distance_bits) <= F(1, 2**delta_bits * 8 * (square + 3))
        cap = 16 + 8 * 2**86 * 4 * 2 ** (delta_bits + 1) * 2 ** (distance_bits + 1)
        assert cap < 2**pressure_bits
        bernoulli_powers = 2 ** (side_bits - 3 - distance_bits)
        assert 4 + 4 * side_bits + pressure_bits - bernoulli_powers == -scalar_bits
    assert F(1, 2**46) + F(1, 2**67) < F(1, 64)
    assert F(9, 5) * F(11, 25) ** 2 + F(1, 16) < F(1, 2)
    assert sum(F(5**k, factorial(k)) for k in range(8)) > 120
    assert 8 * 20001 == 160008 and 45 * 160008 == 7200360
    assert 45 * 32 == 1440 and 45 + 180 * 10 * 2**2 == 7245
    assert detour_norm_errors(1, 1, F(0)) == (F(2, 21), F(0))
    assert F(2, 1) / (1 - F(1, 8)) ** 2 < 3
    print(f"Orbit norm <= {orbit}. Projected head magnitude <= {head}.")
    print(f"Local plaquette head <= {plaquette_head}. Field residual <= {F(17, 157464)}.")
    for y in (F(11, 25), F(13201, 30000)):
        low, high = plaquette_head_interval(y)
        print(f"At y = {y}, {low}/10^12 <= plaquette head <= {high}/10^12.")
    print(f"Carbon margin = {margin}. Certified Wilson endpoint Y = {endpoint}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fine-faces", type=int, default=96 * 10**3 * 6)
    parser.add_argument("--bits", type=int, default=16)
    parser.add_argument("--detour-edges", type=int, help="also evaluate the finite-torus (D) bound")
    parser.add_argument("--first-omitted", type=int, default=1, help="first omitted log power in (D)")
    args = parser.parse_args()
    if args.fine_faces < 1 or args.bits < 0:
        parser.error("specify a positive number of faces and a nonnegative bit count")
    if (args.detour_edges is not None and args.detour_edges < 1) or args.first_omitted < 1:
        parser.error("specify positive edge and log-power counts")
    check_bounds()
    check_routing((10, 10, 6, 6), [(2, -1), (0, 1), (3, 1), (1, -1)])
    degree, error = fine_order(args.fine_faces, args.bits)
    print(f"{args.fine_faces} fine faces, degree {degree}, F*d = {error}.")
    if args.detour_edges is not None:
        tails = detour_norm_errors(args.detour_edges, args.first_omitted, error)
        for label, value in zip(("Log tail", "Fine measure error"), tails):
            print(f"{label} numerator = {value.numerator:#x}, denominator = {value.denominator:#x}.")
