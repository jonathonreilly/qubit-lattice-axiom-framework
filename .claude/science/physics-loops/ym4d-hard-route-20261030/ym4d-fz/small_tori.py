"""Exact diagnostics for the bare periodic Wilson integral. Emit aggregates only."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, prod


def coordinate_moment(power):
    if power % 2:
        return Q(0)
    moment = Q(1)
    for k in range(2, power + 1, 2):
        moment *= Q(k - 1, k + 2)
    return moment


def short_cycles(sides):
    sites = list(product(*(range(n) for n in sides)))
    index = {site: n for n, site in enumerate(sites)}

    def shifted(site, axis):
        other = list(site)
        other[axis] = (other[axis] + 1) % sides[axis]
        return tuple(other)

    def link(site, axis):
        return 1 << (4 * index[site] + axis)

    boundaries = []
    plane_faces = defaultdict(set)
    face_index = {}
    for site in sites:
        for a, b in combinations(range(4), 2):
            face_index[site, a, b] = len(boundaries)
            if sides[a] == sides[b] == 2:
                transverse = tuple(site[k] for k in range(4) if k not in (a, b))
                plane_faces[a, b, transverse].add(len(boundaries))
            boundaries.append(link(site, a) ^ link(shifted(site, a), b)
                              ^ link(shifted(site, b), a) ^ link(site, b))
    assert len(set(boundaries)) == len(boundaries)
    assert all(mask.bit_count() == 4 for mask in boundaries)
    previous = defaultdict(list)
    cycles = set()
    for i, j in combinations(range(len(boundaries)), 2):
        key = boundaries[i] ^ boundaries[j]
        for k, m in previous[key]:
            cycle = frozenset((i, j, k, m))
            assert len(cycle) == 4
            cycles.add(cycle)
        previous[key].append((i, j))
    assert cycles == {frozenset(faces) for faces in plane_faces.values()}

    cubes = set()
    for site in sites:
        for axes in combinations(range(4), 3):
            shell = set()
            for i in axes:
                a, b = [j for j in axes if j != i]
                shell.update((face_index[site, a, b], face_index[shifted(site, i), a, b]))
            cubes.add(frozenset(shell))
    incident = defaultdict(list)
    for face, mask in enumerate(boundaries):
        while mask:
            bit = mask & -mask
            incident[bit].append(face)
            mask ^= bit

    def complete(faces, boundary, found):
        if not boundary:
            if len(faces) == 6:
                found.add(frozenset(faces))
            return
        if boundary.bit_count() > 4 * (6 - len(faces)):
            return
        for face in incident[boundary & -boundary]:
            if face not in faces:
                complete(faces | {face}, boundary ^ boundaries[face], found)

    # Translation fixes the first face's base vertex, retaining all six planes.
    for root in range(6):
        found = set()
        complete({root}, boundaries[root], found)
        assert found == {shell for shell in cubes if root in shell}
    return len(cycles), len(cubes)


def test_contours(sides):
    faces = 6 * prod(sides)
    planes, cubes = short_cycles(sides)
    m2 = faces * coordinate_moment(2)
    m4 = (faces * coordinate_moment(4)
          + 6 * comb(faces, 2) * coordinate_moment(2)**2
          + 24 * planes * Q(1, 256))
    print(f"{sides}: P={faces}, four-face planes={planes}, E S^2={m2}, E S^4={m4}")
    print(f"  Re Z(i/5) >= {1 - m2 / 50}")
    for x in (1, 2):
        # At one point of the target contour, the certified Taylor disk
        # already contains 0. Its phase-independent support majorant includes
        # the order-six term priced here. No value of E[S^6] is inferred.
        r2 = x*x + Q(1, 25)
        polynomial_cap = 1 + m2*r2/2 + m4*r2**2/24
        majorant_first_term = m4 * faces**2 * r2**3 / factorial(6)
        assert majorant_first_term > polynomial_cap
        print(f"  D({x},1/5), x+i/5: Taylor enclosure contains 0; "
              f"majorant / |polynomial| >= {majorant_first_term // polynomial_cap}")
    print(f"  exact global strip: |Im b| <= pi/{2*faces}")
    # These are the coefficients of log Z, divided by P. The positivity
    # test is made on the transformed log, never on a truncation of Z.
    c4 = -Q(1, 384) + Q(planes, 256 * faces)
    c6 = Q(1, 9216) - Q(planes, 1536 * faces) + Q(cubes, 1024 * faces)
    scale = Q(24, 5)
    mapped = Q(23, 360)*scale**2 + Q(4, 3)*c4*scale**4 + c6*scale**6
    strip_test = mapped - scale/6
    assert Q(497, 500)*strip_test > Q(7, 5)*scale
    print(f"  six-face cubes={cubes}, [b^6] log Z={faces*c6}, strip test={strip_test}")
    if sides == (2, 2, 2, 2):
        z2 = m2/2
        z6 = faces*c6 + z2*faces*c4 + z2**3/6
        head = 1 + z2/25 + m4 / (24 * 5**4) + z6 / 5**6
        assert z6 == Q(54947, 192) and head < Q(13, 8)
        assert Q(512, 125) < 6 * Q(56, 81)
        print("  |b|=1/5: winding 0 by the independent-plaquette bound")


if __name__ == "__main__":
    assert [coordinate_moment(k) for k in (0, 2, 4, 10)] == [
        Q(1), Q(1, 4), Q(1, 8), Q(21, 512)]
    for torus in ((2, 2, 2, 2), (2, 2, 2, 4), (2, 2, 4, 4)):
        test_contours(torus)
    order = 256
    assert Q(3 * 11, 10 * order) < Q(1, 64)
    assert 4 * 384 * (order + 1) < 2**19
    assert Q(383 * 11, 5) < 843 and 19 + 1265 - 6 * order < -250
    print("Both stadiums: tail after label 255 is below 2^-250; core winding unresolved")
