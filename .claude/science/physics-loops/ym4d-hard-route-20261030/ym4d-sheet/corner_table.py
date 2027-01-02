"""Exact corner table, one row per orbit of the signed axis permutations.

The low bit is the first edge in EDGES. For a prescribed subgraph, its
four-colour circuit sum is the square, under disjoint-union convolution,
of its two-colour circuit sum. No sample is generated.
"""

import argparse
import csv
from itertools import combinations, permutations, product
from pathlib import Path
from sys import stdout


EDGES = tuple((i, j) for i, j in combinations(range(8), 2) if i // 2 != j // 2)
EDGE_INDEX = {edge: i for i, edge in enumerate(EDGES)}
RAY_MASKS = tuple(sum(1 << i for i, edge in enumerate(EDGES) if ray in edge) for ray in range(8))
FULL = (1 << len(EDGES)) - 1


def even_subgraphs(mask):
    """A spanning forest gives one binary coordinate per nontree edge."""
    paths = {}
    tree = 0
    for root in range(8):
        if root in paths:
            continue
        paths[root] = 0
        pending = [root]
        while pending:
            ray = pending.pop()
            for i, (u, v) in enumerate(EDGES):
                bit = 1 << i
                if mask & bit and ray in (u, v):
                    neighbour = u ^ v ^ ray
                    if neighbour not in paths:
                        tree |= bit
                        paths[neighbour] = paths[ray] ^ bit
                        pending.append(neighbour)
    subsets = [0]
    for i, (u, v) in enumerate(EDGES):
        bit = 1 << i
        if mask & bit and not tree & bit:
            cycle = paths[u] ^ bit ^ paths[v]
            subsets.extend([part ^ cycle for part in subsets])
    return subsets


def symmetries():
    for axes in permutations(range(4)):
        for flips in product(range(2), repeat=4):
            rays = [2 * axes[i // 2] + ((i % 2) ^ flips[i // 2]) for i in range(8)]
            yield [1 << EDGE_INDEX[tuple(sorted((rays[i], rays[j])))] for i, j in EDGES]


def table():
    actions = list(symmetries())
    orbits = {}
    owner = {}
    for mask in sorted(even_subgraphs(FULL)):
        if mask in owner:
            continue
        indices = [i for i in range(24) if mask & (1 << i)]
        orbit = {sum(action[i] for i in indices) for action in actions}
        orbits[mask] = len(orbit)
        owner.update(dict.fromkeys(orbit, mask))
    assert len(owner) == 2**17
    one_colour = {}
    degree_counts = {}
    for mask in orbits:
        degrees = [(mask & incident).bit_count() for incident in RAY_MASKS]
        assert all(d % 2 == 0 for d in degrees)
        degree_counts[mask] = tuple(degrees.count(d) for d in (2, 4, 6))
        one_colour[mask] = 3**degrees.count(4) * 15**degrees.count(6)

    def double(previous):
        lookup = {mask: previous[rep] for mask, rep in owner.items()}
        return {mask: sum(lookup[sub] * lookup[mask ^ sub] for sub in even_subgraphs(mask))
                for mask in orbits}

    four_colour = double(double(one_colour))
    for mask, size in orbits.items():
        yield (f"{mask:06x}", size, mask.bit_count(), *degree_counts[mask], four_colour[mask])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, help="write the orbit table as TSV")
    args = parser.parse_args()
    rows = list(table())
    assert sum(row[1] for row in rows) == 131072
    assert rows[0][-1] == 1
    assert all(row[-1] == 4 for row in rows if row[2] == 3)
    if args.write:
        with args.write.open("w", newline="") as out:
            writer = csv.writer(out, delimiter="\t", lineterminator="\n")
            writer.writerow(("edge_mask_hex", "orbit", "edges", "degree2", "degree4", "degree6", "sum_4_to_circuits"))
            writer.writerows(rows)
    print("orbits", len(rows), "graphs", sum(row[1] for row in rows), "full graph", rows[-1][-1], file=stdout)


if __name__ == "__main__":
    main()
