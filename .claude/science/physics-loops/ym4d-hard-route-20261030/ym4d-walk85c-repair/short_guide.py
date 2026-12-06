"""Small physical-mark falsifier. All printed counts are guides."""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ym4d-walk45-check"))
from geometry import colour, faces, other, sides


@lru_cache(None)
def through(root):
    seeds = [(root, f) for f in faces(root)] if colour(root) < 2 else [
        (v, f) for f in faces(root) for v in sides(f)[:2]]
    words = {}

    def search(v, walk, nodes):
        f = walk[-1]
        u = other(v, f)
        if len(walk) in (4, 6) and u == nodes[0] and f != walk[0]:
            # These lengths are primitive and simple by girth four.
            key = tuple(sorted(walk))
            assert len(set(nodes)) == len(walk)
            mark = set()
            for face in walk:
                mark.symmetric_difference_update(sides(face)[2:])
            words[key] = (frozenset(mark), frozenset(nodes))
        if len(walk) < 6:
            for g in faces(u):
                if g != f:
                    search(u, walk + [g], nodes + [u])
    for v, f in seeds:
        search(v, [f], [v])
    return words


def pairs(root):
    records = defaultdict(Counter)
    seen = set()
    for first, (mark, nodes) in through(root).items():
        if not mark:
            continue
        for last, (target, ends) in through(min(mark)).items():
            if target != mark:
                continue
            pair = tuple(sorted((first, last)))
            if pair in seen:
                continue
            seen.add(pair)
            records[tuple(map(len, sorted(pair, key=len)))][first == last, len(nodes & ends)] += 1
    return dict(records)


for root in ((1, 0, 0, 0), (0, 0, 1, 0)):
    data = pairs(root)
    print("selected" if colour(root) < 2 else "complementary", data)
    expected_flats = 2 if colour(root) < 2 else 4
    assert data[(4, 4)] == {(True, 4): expected_flats}
    assert (4, 6) not in data
