"""Finite geometry cross-checks for row 2243. The note's proofs are symbolic."""

from collections import Counter, defaultdict
from itertools import combinations, product
import os
import resource
import sys


AXES = range(4)
PLANES = tuple(combinations(AXES, 2))


def step(point, axis, period):
    return tuple((value + (i == axis)) % period for i, value in enumerate(point))


def boundary(face, period):
    point, i, j = face
    return (
        (point, i, 1),
        (step(point, i, period), j, 1),
        (step(point, j, period), i, -1),
        (point, j, -1),
    )


def lift(point, sheet, period):
    return tuple(value + period * ((sheet >> i) & 1) for i, value in enumerate(point))


def check_wiring(period):
    words = intersections = 0
    for point in product(range(period), repeat=4):
        for i, j in PLANES:
            for sheet in range(16):
                sheet_i = sheet ^ ((point[i] == period - 1) << i)
                sheet_j = sheet ^ ((point[j] == period - 1) << j)
                lifted = (
                    (lift(point, sheet, period), i, 1),
                    (lift(step(point, i, period), sheet_i, period), j, 1),
                    (lift(step(point, j, period), sheet_j, period), i, -1),
                    (lift(point, sheet, period), j, -1),
                )
                assert lifted == boundary((lift(point, sheet, period), i, j), 2 * period)
                words += 1
                intersections += point[i] == point[j] == period - 1
    return words, intersections


def side_faces(face, direction, period):
    return {
        (start, min(axis, direction), max(axis, direction))
        for start, axis, _ in boundary(face, period)
    }


def canonical_mask(period):
    core = {
        (point, i, j)
        for point in product(range(1, period), repeat=4)
        for i, j in PLANES
        if max(point[i], point[j]) < period - 1
    }
    plane = {((x, y, 0, 0), 0, 1) for x, y in product(range(period), repeat=2)}
    ports = {f for f in plane if f[0][0] % 2 == f[0][1] % 2 == 0}
    attached = set(core) | ports
    for f in ports:
        x, y, _, _ = f[0]
        roof = ((x, y, 1, 0), 0, 1)
        attached.update(side_faces(f, 2, period), {roof})
        if min(x, y) >= 2:
            attached.update(side_faces(roof, 3, period))
    def edges(faces):
        return {(v, i) for f in faces for v, i, _ in boundary(f, period)}

    assert edges(attached) & edges(plane) == edges(ports)
    assert len(edges(ports)) == 4 * len(ports)
    return attached | plane


def chart_face(face, chart, period):
    point, i, j = face
    axes, levels = chart
    origin = (0, 0, *levels)
    local = tuple((point[a] - o) % period for a, o in zip(axes, origin))
    i, j = sorted((axes.index(i), axes.index(j)))
    return local, i, j


def ordinary_faces(chart, period):
    axes, levels = chart
    for x, y in product(range(period), repeat=2):
        if x % 2 or y % 2:
            point = [0] * 4
            for axis, value in zip(axes, (x, y, *levels)):
                point[axis] = value
            yield tuple(point), axes[0], axes[1]


def check_masks(period, mask):
    charts = [
        (tangent + tuple(i for i in AXES if i not in tangent), levels)
        for tangent in PLANES for levels in product(range(period), repeat=2)
    ]
    for chart in charts:
        ordinary = list(ordinary_faces(chart, period))
        assert all(chart_face(f, chart, period) in mask for f in ordinary)
        for other in charts:
            if chart != other:
                assert any(chart_face(f, other, period) not in mask for f in ordinary)
    return len(charts)


def component_sizes(faces, period):
    incidences = defaultdict(list)
    for f in faces:
        for v, i, _ in boundary(f, period):
            incidences[v, i].append(f)
    assert all(len(pair) == 2 for pair in incidences.values())
    neighbors = defaultdict(list)
    for f, g in incidences.values():
        neighbors[f].append(g)
        neighbors[g].append(f)
    remaining = set(faces)
    sizes = []
    while remaining:
        component = [remaining.pop()]
        for f in component:
            for g in neighbors[f]:
                if g in remaining:
                    remaining.remove(g)
                    component.append(g)
        sizes.append(len(component))
    return sorted(sizes)


def check_surface_lifts(period, flat, ports, normal, plane_bound):
    if period == 4:
        choices = range(1 << len(ports))
    else:
        choices = (0, 1, (1 << len(ports)) - 1)
    for bits in choices:
        faces = set(flat)
        for index, f in enumerate(ports):
            if (bits >> index) & 1:
                faces.remove(f)
                faces.update(side_faces(f, normal, period))
                faces.add((step(f[0], normal, period), f[1], f[2]))
        counts = Counter((i, j, tuple(p[k] for k in AXES if k not in (i, j))) for p, i, j in faces)
        assert max(counts.values()) <= plane_bound
        assert len(faces) == len(flat) + 4 * bits.bit_count()
        assert component_sizes(faces, period) == [len(faces)]
        upstairs = {(lift(p, s, period), i, j) for p, i, j in faces for s in range(16)}
        assert component_sizes(upstairs, 2 * period) == [4 * len(faces)] * 4
    return len(choices)


def check_tilted(period):
    flat = set()
    ports = []
    for i, y in product(range(period), repeat=2):
        xy = ((i, y, i, 0), 0, 1)
        yz = (((i + 1) % period, y, i, 0), 1, 2)
        flat.update((xy, yz))
        if i % 2 == y % 2 == 0:
            ports.append(xy)
    return check_surface_lifts(period, flat, ports, 3, period)


def check_double_staircase(period):
    flat = set()
    ports = []
    for i in range(0, period, 2):
        next_x = (i + 2) % period
        first_curve = ((i, i, 0), (i + 1, i, 0), (next_x, i, 2), (next_x, i + 1, 2))
        for k in range(period):
            second_curve = ((k, k, 1), ((k + 1) % period, k, 3))
            for x, z, a in first_curve:
                for y, t, b in second_curve:
                    flat.add(((x, y, z, t), min(a, b), max(a, b)))
            if k % 2 == 0:
                ports.append(((i, k, i, k), 0, 1))
    assert len(flat) == 4 * period**2
    return check_surface_lifts(period, flat, ports, 2, max(3, period // 2))


def main():
    priority = os.getpriority(os.PRIO_PROCESS, 0)
    if priority <= 0:
        raise RuntimeError("Run the geometry guide with positive niceness")
    print(f"nice={priority} OPENBLAS_NUM_THREADS={os.environ.get('OPENBLAS_NUM_THREADS')} "
          f"OMP_NUM_THREADS={os.environ.get('OMP_NUM_THREADS')}")
    for period in (4, 6):
        words, corners = check_wiring(period)
        mask = canonical_mask(period)
        charts = check_masks(period, mask)
        surfaces = check_tilted(period)
        double_stairs = check_double_staircase(period)
        print(f"D={period} words={words} double_seams={corners} mask_faces={len(mask)} "
              f"coordinate_masks={charts} tilted_lift_tests={surfaces} "
              f"double_stair_lift_tests={double_stairs} PASS")
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak if sys.platform == "darwin" else peak * 1024
    print(f"peak_RSS_bytes={peak_bytes}")


if __name__ == "__main__":
    main()
