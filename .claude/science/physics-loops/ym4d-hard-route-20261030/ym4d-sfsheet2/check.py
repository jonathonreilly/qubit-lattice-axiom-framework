"""Exact arithmetic replay of FINISH row 2111. No samples or floating point."""

from fractions import Fraction as Q
from itertools import combinations, product


BETA = Q(11, 20)
X = Q(29, 200)
ETA = Q(1, 2500)


def ratio_lower(j, beta):
    return beta / (2 * j + beta**2 / (2 * j + 2))


def prescribed_families():
    q2_lower = Q(4, 3) * ratio_lower(3, BETA) / (BETA / 4)
    assert q2_lower == 128 / (144 + 3 * BETA**2)
    assert q2_lower > Q(7, 8)
    cube_upper = 4 * 12 * 127 * X**12
    assert 0 < cube_upper * Q(7, 8)**6 < cube_upper < Q(1, 100000)
    n = 6**3
    area = 3 * n
    board_lower = 12 * 2**(n // 2 - 1) * X**area
    board_upper = 12 * (3 * X)**area
    assert 0 < board_lower < board_upper < Q(1, 5000)
    assert cube_upper + board_upper < ETA
    print("Both prescribed families fit (127 per cube, checkerboard area 648).")


def tree_budget():
    a, b = Q(3, 200), Q(1, 1000)
    terms = [12 * count * X**area
             for area, count in ((6, 4), (10, 60), (12, 80), (14, 1092))]
    terms.append(Q(12, 5) * (5 * X)**16)
    units = (45, 1, 1, 1, 1400)
    assert all(term < Q(limit, 100000) for term, limit in zip(terms, units))
    rho = 5 * X * Q(100, 99) * Q(1011, 1000)
    assert rho < Q(3, 4)
    assert Q(3, 4)**10 < Q(3, 50)
    low = 3 * Q(3, 50)**4
    assert low < Q(4, 100000)
    assert sum(terms) + low < Q(1452, 100000)
    assert Q(1452, 100000) + ETA < a
    r3_lower = ratio_lower(3, BETA)
    r2_upper = BETA / (4 + BETA * r3_lower)
    assert r3_lower > Q(9, 100)
    assert r2_upper < Q(1100, 8099) < Q(17, 125) < X * (1 - 4 * a - 2 * b)
    print("Embedded and low-excess budget < 1452/100000. Proposed total < 3/200.")


def matching_counts():
    """Enumerate admissible matchings directly on one doubled six-face star."""
    def match(remaining, edges):
        if not remaining:
            # Project the matching to the six base faces, indexed by slot // 2.
            neighbors = [set() for _ in range(6)]
            for left, right in edges:
                a, b = left // 2, right // 2
                neighbors[a].add(b)
                neighbors[b].add(a)
            seen = {0}
            todo = [0]
            while todo:
                current = todo.pop()
                for other in neighbors[current] - seen:
                    seen.add(other)
                    todo.append(other)
            return 1, int(len(seen) == 6)

        left, *rest = remaining
        total, connected = 0, 0
        for i, right in enumerate(rest):
            if left // 2 == right // 2:
                continue
            n, c = match(rest[:i] + rest[i + 1:], edges + [(left, right)])
            total += n
            connected += c
        return total, connected

    total, cyclic = match(list(range(12)), [])
    assert cyclic == 60 * 2**6
    print(f"Single edge: {cyclic} six-cycle pairings among {total} admissible matchings.")


class Components:
    def __init__(self, size):
        self.parent = list(range(size))

    def root(self, t):
        while self.parent[t] != t:
            self.parent[t] = self.parent[self.parent[t]]
            t = self.parent[t]
        return t

    def join(self, a, b):
        a, b = self.root(a), self.root(b)
        self.parent[a] = b

    def count(self):
        return len({self.root(t) for t in range(len(self.parent))})


def check_connected_completion():
    """Construct and verify one deterministic sheet on the actual 6^4 torus."""
    length = 6
    stars = {}
    planes = []
    distinguished = []
    for site in product(range(length), repeat=4):
        def step(axis):
            moved = list(site)
            moved[axis] = (moved[axis] + 1) % length
            return tuple(moved)

        for a, b in combinations(range(4), 2):
            face = len(distinguished)
            boundary = ((site, a), (step(a), b), (step(b), a), (site, b))
            planes.append((a, b))
            distinguished.append(boundary[0])
            for edge in boundary:
                stars.setdefault(edge, []).append(face)

    pairings = {}
    for edge, faces in stars.items():
        assert len(set(faces)) == len(faces) == 6
        # Pair the two coplanar neighbors in layer zero. It starts with
        # all 216 separate coordinate sheets. Layer one joins other planes.
        faces.sort(key=lambda p: (planes[p], p))
        pairings[edge] = [
            [2 * p + i % 2, 2 * faces[(i + 1) % 6] + i % 2]
            for i, p in enumerate(faces)
        ]
    tiles = 2 * len(distinguished)
    assert tiles == 12 * length**4 and len(stars) == 4 * length**4

    def build_components():
        components = Components(tiles)
        degrees = [0] * tiles
        for edge, pairs in pairings.items():
            expected_slots = {2 * p + k for p in stars[edge] for k in range(2)}
            actual_slots = {slot for pair in pairs for slot in pair}
            assert len(pairs) == 6 and actual_slots == expected_slots
            for a, b in pairs:
                assert a // 2 != b // 2
                degrees[a] += 1
                degrees[b] += 1
                components.join(a, b)
        assert all(d == 4 for d in degrees)
        return components

    components = build_components()
    initial = components.count()
    assert initial >= 6 * length**2 + 1
    switched = 0
    for p, edge in enumerate(distinguished):
        if components.root(2 * p) == components.root(2 * p + 1):
            continue
        for pair in pairings[edge]:
            for side, slot in enumerate(pair):
                if slot // 2 == p:
                    pair[side] = slot ^ 1
        components.join(2 * p, 2 * p + 1)
        switched += 1
    # Rebuild from the actual final pairs. The switch bookkeeping is not
    # used as the verifier of final connectivity.
    assert switched == initial - 1 and build_components().count() == 1
    print(f"6^4 witness: {tiles} tiles, {initial} initial components, "
          f"{switched} switches applied, one connected final sheet.")


def obstruction():
    assert 4 * X**2 * Q(7, 8) == Q(5887, 80000) > Q(1, 14)
    assert 60**2 > 14**3
    assert Q(128, 147) > Q(6, 7)
    assert 4 * X**2 * Q(6, 7) > Q(1, 14)
    assert ratio_lower(2, BETA) == Q(1320, 9721) > Q(19, 140)
    assert ratio_lower(3, BETA) == Q(1760, 19321) > Q(1, 11)
    assert Q(16, 3) * Q(19, 140) / 11 == Q(76, 1155) > Q(4, 61)
    assert 60**2 * Q(4, 61)**3 > 1
    assert 9 * BETA**2 / 24 < Q(1, 8)
    print("Full-support lower bound exceeds 4 at x=29/200 and at x=r1.")


if __name__ == "__main__":
    prescribed_families()
    tree_budget()
    matching_counts()
    check_connected_completion()
    obstruction()
