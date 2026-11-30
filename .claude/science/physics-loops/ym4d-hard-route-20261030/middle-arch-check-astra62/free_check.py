"""Independent fresh-list check for row 1925. Run under the lab numeric lock."""
import itertools
import os
import random
import resource
import sys

AXES = range(4)
PAIRS = tuple(itertools.combinations(AXES, 2))


def memory_check():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak if sys.platform == "darwin" else peak * 1024
    if peak_bytes >= 1_500_000_000:
        raise MemoryError(f"peak RSS {peak_bytes} bytes")
    return peak_bytes


def shifted(point, axis):
    return tuple(x + int(j == axis) for j, x in enumerate(point))


def indices(bits):
    while bits:
        smallest = bits & -bits
        yield smallest.bit_length() - 1
        bits ^= smallest


def forest(local):
    """Breadth-first discovery in each component of the four-vertex graph."""
    seen = set()
    for root in AXES:
        if root in seen:
            continue
        queue = [root]
        seen.add(root)
        for node in queue:
            for slot in indices(local):
                a, b = PAIRS[slot]
                if node not in (a, b):
                    continue
                child = b if node == a else a
                if child not in seen:
                    yield slot, child
                    seen.add(child)
                    queue.append(child)


FORESTS = tuple(tuple(forest(graph)) for graph in range(64))


class Box:
    def __init__(self, sides):
        # Vertex IDs increase along each positive coordinate step.
        vertices = list(itertools.product(*(range(length + 1) for length in sides)))
        vertex_id = {x: k for k, x in enumerate(vertices)}
        groups = [dict(), dict()]
        self.masks = []
        for base in vertices:
            for slot, (i, j) in enumerate(PAIRS):
                if base[i] == sides[i] or base[j] == sides[j]:
                    continue
                xi, xj = shifted(base, i), shifted(base, j)
                corners = (base, shifted(xi, j))
                low = {i: 4 * vertex_id[base] + i, j: 4 * vertex_id[base] + j}
                high = {i: 4 * vertex_id[xj] + i, j: 4 * vertex_id[xi] + j}
                edges = list(low.values()) + list(high.values())
                assert len(set(edges)) == 4
                fid = len(self.masks)
                self.masks.append(sum(1 << e for e in edges))
                for hand, (corner, marks) in enumerate(zip(corners, (low, high))):
                    table = groups[hand].setdefault(vertex_id[corner], {})
                    table[slot] = (fid, marks)
        self.tables = []
        for hand, group in enumerate(groups):
            tables = []
            for vertex in sorted(group, reverse=(hand == 0)):
                faces = group[vertex]
                slots = sorted(faces)
                ids = [faces[s][0] for s in slots]
                lookup = []
                for local in range(1 << len(slots)):
                    graph = sum(1 << slots[k] for k in indices(local))
                    entries = []
                    for s, child in FORESTS[graph]:
                        fid, marks = faces[s]
                        entries.append((fid, 1 << marks[child]))
                    lookup.append(entries)
                tables.append((ids, lookup))
            self.tables.append(tables)
        self.size = len(self.masks)

    def check(self, subset):
        total = subset.bit_count()
        assert total > 0
        counts = []
        for tables in self.tables:
            used_links = 0
            selected = 0
            for ids, lookup in tables:
                local = 0
                for k, fid in enumerate(ids):
                    local |= ((subset >> fid) & 1) << k
                for fid, mark in lookup[local]:
                    face = self.masks[fid]
                    assert subset & (1 << fid) and not selected & (1 << fid)
                    assert face & mark and not used_links & mark
                    selected |= 1 << fid
                    used_links |= face
            count = selected.bit_count()
            assert 2 * count >= total
            counts.append(count)
        gap = 2 * max(counts) - total
        assert gap >= 1
        return counts, gap


def main():
    if not __debug__:
        raise RuntimeError("verification requires enabled assertions")
    priority = os.getpriority(os.PRIO_PROCESS, 0)
    if priority <= 0:
        raise RuntimeError("run at lowered scheduling priority")
    print("Python", sys.version.split()[0], "nice", priority, flush=True)
    for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS"):
        if os.environ.get(key) != "1":
            raise RuntimeError(f"set {key}=1")
    memory_check()
    unit, larger = Box((1, 1, 1, 1)), Box((2, 2, 2, 2))
    for box, expected in [(unit, (24, 17)), (larger, (216, 136)),
                          (Box((3, 2, 2, 1)), (179, 115)),
                          (Box((3, 3, 2, 2)), (433, 265))]:
        counts, _ = box.check((1 << box.size) - 1)
        assert (box.size, *counts) == (expected[0], expected[1], expected[1])
        print("full box", box.size, "bottom/top", *counts, flush=True)
    count = 0
    by_size = {}
    smallest = unit.size
    for size in (*range(1, 7), *range(20, 25)):
        by_size[size] = 0
        for ids in itertools.combinations(range(unit.size), size):
            _, gap = unit.check(sum(1 << i for i in ids))
            smallest = min(smallest, gap)
            by_size[size] += 1
            count += 1
            if count % 1024 == 0:
                memory_check()
    print("exhaustive", by_size, "count", count, "min surplus", smallest, flush=True)
    assert (count, smallest) == (203001, 1)
    rng = random.Random(1924)
    smallest = larger.size
    for k in range(20000):
        size = rng.randint(1, larger.size)
        ids = rng.sample(range(larger.size), size)
        _, gap = larger.check(sum(1 << i for i in ids))
        smallest = min(smallest, gap)
        if k % 128 == 0:
            memory_check()
    assert smallest == 1
    print("sampled 20000 min surplus", smallest)
    print("PASS", 4 + count + 20000, "cases; peak RSS bytes", memory_check())


if __name__ == "__main__":
    main()
