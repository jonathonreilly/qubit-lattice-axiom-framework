"""Shared geometry and arbitrary parity labels for the finite quotients.

The geometry comes from row 2173. Geometry.lean checks the resulting board.
Each complementary link gets one label consistently at every incidence.
"""
import os
from pathlib import Path
import sys

for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS"):
    os.environ[var] = "1"

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ym4d-walk45-check"))
import geometry as g

WEIGHTS = (1, 7, 19, 43)


def offset(point):
    return sum(c * (v // 4) for c, v in zip(WEIGHTS, point))


def graph():
    bases = [tuple(2 * (m >> j & 1) for j in range(4)) for m in range(16)]
    links = [g.move(base, i, 1) for base in bases for i in range(4)]
    selected = [p for p in links if g.colour(p) < 2]
    holes = [p for p in links if g.colour(p) >= 2]
    hole_ids = {p: i for i, p in enumerate(holes)}
    arcs = [(v, f) for v in selected for f in g.faces(v)]
    arc_ids = {(g.residue(v), g.residue(f)): i for i, (v, f) in enumerate(arcs)}
    rules = []
    for v, f in arcs:
        u = g.other(v, f)
        a, b = g.sides(f)[2:]
        rules.append((arc_ids[g.residue(u), g.residue(f)], offset(u),
                      hole_ids[g.residue(a)], offset(a),
                      hole_ids[g.residue(b)], offset(b)))
    return links, holes, arcs, rules


def key(i, bits):
    limit = (1 << 64) - 1
    x = (i + 23) * 0x94d049bb133111eb & limit
    x = (x ^ (x >> 27)) * 0xbf58476d1ce4e5b9 & limit
    return (x ^ (x >> 31)) % (1 << bits)


def planes(q, bits):
    return [[sum(((key(32*j+l, bits) >> k) & 1) << j for j in range(q))
             for k in range(bits)] for l in range(32)]


def arr(values):
    return "#[" + ",".join(str(v) for v in values) + "]"


def fixed_data(q, bits, rootdir, rules):
    rs = arr("⟨"+",".join(map(str,rule))+"⟩" for rule in rules)
    ks = arr(arr(row) for row in planes(q, bits))
    (rootdir/"Board.lean").write_text(
        "import Packed\nnamespace Walk45\n"
        f"def board : Array Rule := {rs}\n"
        f"def linkPlanes : Array (Array Nat) := {ks}\nend Walk45\n")
