"""Enumerate oriented simple chains from a fixed first cube, then unroot.

Sites in this five-cube search use radix 32. All coordinate differences
in any local incidence test have magnitude below 16, so equality is exact.
Only aggregate integer counts are written.
"""

from functools import lru_cache
from itertools import combinations, product


AXES = (1, 32, 32**2, 32**3)
SQUARES_AT_SITE = [
    (a * u, b * v, a * u + b * v)
    for u, v in combinations(AXES, 2)
    for a, b in product((-1, 1), repeat=2)
]


@lru_cache(None)
def offsets(axes):
    return frozenset(sum(terms) for terms in product(*[(0, a) for a in axes]))


def vertices(origin, axes):
    return frozenset(origin + d for d in offsets(axes))


@lru_cache(None)
def attachments(cube):
    origin, axes = cube
    choices = []
    for normal in axes:
        plane = tuple(a for a in axes if a != normal)
        for seam_origin in (origin, origin + normal):
            seam = (seam_origin, plane)
            for transverse in AXES:
                if transverse in plane:
                    continue
                next_axes = tuple(sorted((*plane, transverse)))
                for lo in (seam_origin, seam_origin - transverse):
                    neighbor = (lo, next_axes)
                    if neighbor != cube:
                        choices.append((seam, neighbor))
    return choices


def count_paths():
    limit = 5
    paths = [0] * (limit + 1)

    def extend(depth, last, incoming, sites, weight):
        paths[depth] += weight
        if depth == limit:
            return
        for seam, new_cube in attachments(last):
            if seam == incoming:
                continue
            corners = vertices(*new_cube)
            fresh = corners - sites
            if len(fresh) != 4:
                continue
            union = sites | fresh
            # Each new face contains a fresh corner. Reject exactly when a
            # new induced square is outside the proposed new cube.
            if any(
                v + a in union and v + b in union and v + c in union
                and not (v + a in corners and v + b in corners and v + c in corners)
                for v in fresh for a, b, c in SQUARES_AT_SITE
            ):
                continue
            extend(depth + 1, new_cube, seam, union, weight)

    first = (0, AXES[:3])
    first_sites = vertices(*first)
    paths[1] = 1
    # The stabilizer of this cube acts transitively on its six straight
    # attachments and on its twelve attachments into the fourth axis.
    reps = {}
    for seam, neighbor in attachments(first):
        kind = neighbor[1] == first[1]
        if kind not in reps:
            reps[kind] = [seam, neighbor, 0]
        reps[kind][2] += 1
    for seam, neighbor, multiplicity in reps.values():
        extend(2, neighbor, seam, first_sites | vertices(*neighbor), multiplicity)
    return paths


if __name__ == "__main__":
    paths = count_paths()
    print("oriented paths, first cube fixed:", *paths[1:])
    print("translation classes:", 4, *(4 * n // 2 for n in paths[2:]))
