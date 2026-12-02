"""Exact finite diagnostics for the tilted sign test and the frame change."""

from fractions import Fraction
from itertools import product


# Indices 1 through 4 stand for 1, i, j, k. A negative index negates it.
PRODUCT = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))


def mul(a, b):
    entry = PRODUCT[abs(a) - 1][abs(b) - 1]
    return -entry if (a < 0) != (b < 0) else entry


def inv(a):
    return a if abs(a) == 1 else -a


def step(vertex, axis, amount=1):
    result = list(vertex)
    result[axis] += amount
    return tuple(result)


def coarse_vertex(vertex):
    return tuple(value // 2 for value in vertex)


def physical_edges(side):
    # Four complete closed cubes meeting on the ridge in the note.
    visits = {}
    for second, third in product((-side, 0), repeat=2):
        corner = (0, second, third, 0)
        for offset in product(range(side + 1), repeat=4):
            vertex = tuple(x + y for x, y in zip(corner, offset))
            for axis in range(4):
                on_face = any(offset[j] in (0, side) for j in range(4) if j != axis)
                if on_face and offset[axis] < side:
                    visits.setdefault((vertex, axis), set()).add(corner)
    return visits


def field_value(vertex, axis):
    # A deterministic noncommuting configuration, including negative coordinates.
    value = 3 * axis + sum((j + 1) * x * (x + 2 * axis + 1) for j, x in enumerate(vertex))
    value += vertex[0] * vertex[1] + vertex[2] * vertex[3]
    return (1, 2, -3, 4, -1, 3, -4, -2)[value % 8]


def check_tilt(roots, powers):
    # The probabilities are normalized sixteenth powers. Then the common
    # constant in the density change cancels, leaving rational amplitudes.
    q = 16
    rho = [tuple(Fraction(a**q, sum(b**q for b in pair)) for a in pair) for pair in roots]
    rows = {}
    for signs in product(range(2), repeat=3):
        prob = Fraction(1)
        amplitude = Fraction(int(signs[0] == signs[1]))
        if signs[0] == signs[2]:
            amplitude *= 3
        for pair, law, power, sign in zip(roots, rho, powers, signs):
            prob *= law[sign]
            amplitude /= pair[sign] ** power
        rows[signs] = prob, amplitude

    mean = sum(prob * amplitude for prob, amplitude in rows.values())
    error = sum(prob * (amplitude - mean) ** q for prob, amplitude in rows.values())
    norm = sum(prob * amplitude**q for prob, amplitude in rows.values())
    assert 16**q * error >= mean**q
    assert 17**q * error >= norm
    for signs, (prob, amplitude) in rows.items():
        other_prob, other_amplitude = rows[tuple(1 - bit for bit in signs)]
        likelihood = Fraction(1)
        for law, power, bit in zip(rho, powers, signs):
            likelihood *= (law[bit] / law[1 - bit]) ** (power - 1)
        assert other_prob * other_amplitude**q == prob * amplitude**q * likelihood


def encode(edges):
    vertices = {v for v, _ in edges} | {step(v, axis) for v, axis in edges}
    frames, tree = {}, set()
    for v in sorted(vertices, key=lambda w: sum(x % 2 for x in w)):
        odd = [j for j, x in enumerate(v) if x % 2]
        if not odd:
            frames[v] = 1
            continue
        axis = odd[0]
        parent = step(v, axis, -1)
        tree.add((parent, axis))
        frames[v] = mul(frames[parent], edges[parent, axis])

    off_tree, reserved, coarse = {}, set(), {}
    for (v, axis), u in edges.items():
        if (v, axis) in tree:
            continue
        w = step(v, axis)
        y = mul(mul(frames[v], u), inv(frames[w]))
        off_tree[v, axis] = y
        if v[axis] % 2 and all(v[j] % 2 == 0 for j in range(4) if j != axis):
            reserved.add((v, axis))
            coarse[coarse_vertex(v), axis] = y

    loops = {}
    for (v, axis), y in off_tree.items():
        if (v, axis) not in reserved:
            crosses = v[axis] % 2
            transport = coarse[coarse_vertex(v), axis] if crosses else 1
            loops[v, axis] = mul(y, inv(transport))
    return frames, loops, coarse


def run_case(side, pure):
    visits = physical_edges(side)
    root = (2, 0, 0, 2)
    assert len(visits[root, 0]) == 4
    for edge in ((root, 1), (step(root, 0), 1), (step(root, 1), 0)):
        assert len(visits[edge]) == 2

    def vertex_gauge(v):
        return field_value(v, 4)

    if pure:
        edges = {(v, i): mul(inv(vertex_gauge(v)), vertex_gauge(step(v, i))) for v, i in visits}
    else:
        edges = {edge: field_value(*edge) for edge in visits}

    stages = []
    size = side
    while size > 1:
        frames, loops, coarse = encode(edges)
        if pure:
            assert all(value == 1 for value in loops.values())
        if size == side:
            corner = (2, 2, 0, 2)
            right = (step(corner, 0), 1)
            path = mul(edges[corner, 0], edges[right])
            back = mul(inv(edges[step(corner, 1), 0]), inv(edges[corner, 1]))
            assert loops[right] == mul(path, back)
            if not pure:
                assert any(abs(value) > 1 for value in loops.values())
        stages.append((edges, frames, loops))
        size //= 2
        edges = coarse

    # A cell with no access to the other three must encode identical shared records.
    for second, third in product((-side, 0), repeat=2):
        cell = (0, second, third, 0)
        local = {edge: value for edge, value in stages[0][0].items() if cell in visits[edge]}
        for _, all_frames, all_loops in stages:
            cell_frames, cell_loops, next_local = encode(local)
            assert cell_loops.keys() == all_loops.keys() & local.keys()
            assert all(all_loops[edge] == value for edge, value in cell_loops.items())
            assert all(all_frames[v] == value for v, value in cell_frames.items())
            local = next_local
        assert all(edges[edge] == value for edge, value in local.items())

    vertices = {v for v, _ in edges} | {step(v, i) for v, i in edges}
    gauges = {v: vertex_gauge(tuple(side * x for x in v)) for v in vertices}
    dressed = {(v, i): mul(mul(gauges[v], u), inv(gauges[step(v, i)])) for (v, i), u in edges.items()}
    if pure:
        assert all(value == 1 for value in dressed.values())

    for finer, frames, loops in reversed(stages):
        old_gauges, old_edges = gauges, dressed
        gauges = {v: mul(old_gauges[coarse_vertex(v)], value) for v, value in frames.items()}
        dressed = {}
        for (v, axis), physical in finer.items():
            anchor = coarse_vertex(v)
            frame = old_gauges[anchor]
            loop = mul(mul(frame, loops.get((v, axis), 1)), inv(frame))
            parent_edge = old_edges[anchor, axis] if v[axis] % 2 else 1
            dressed[v, axis] = mul(loop, parent_edge)
            recovered = mul(mul(inv(gauges[v]), dressed[v, axis]), gauges[step(v, axis)])
            assert recovered == physical
    print(f"side={side}, pure_gauge={pure}, levels={len(stages)}, boundary_edges={len(visits)}: OK")


if __name__ == "__main__":
    for roots in (((1, 1), (1, 1), (1, 1)), ((1, 3), (1, 4), (7, 1)), ((5, 1), (1, 3), (1, 9))):
        for powers in ((1, 1, 1), (4, 8, 2), (16, 1, 15)):
            check_tilt(roots, powers)
    print("tilted sign identities and norm bounds: 9 exact rational cases OK")
    for side in (4, 8):
        for pure in (False, True):
            run_case(side, pure)
