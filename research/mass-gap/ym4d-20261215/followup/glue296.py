"""Exact finite controls for the three-dimensional gauge proof in section 2."""
from collections import Counter
from itertools import product


def shifted(p, axis, step=1):
    q = list(p)
    q[axis] += step
    return tuple(q)


def path(p, q):
    """Signed oriented link chain from p to q, changing coordinates in order."""
    chain = Counter()
    for axis in range(3):
        step = 1 if q[axis] > p[axis] else -1
        while p[axis] != q[axis]:
            nxt = shifted(p, axis, step)
            chain[(p if step > 0 else nxt, axis)] += step
            p = nxt
    return chain


def boundary(faces):
    chain = Counter()
    for (p, a, b), value in faces.items():
        chain[p, a] += value
        chain[shifted(p, a), b] += value
        chain[shifted(p, b), a] -= value
        chain[p, b] -= value
    return chain


def ribbon(p, a, root):
    """Strip at the original transverse site, then the strip at the root plane."""
    faces = Counter()
    for b in reversed(range(a + 1, 3)):
        sign = 1 if root[b] > p[b] else -1
        while p[b] != root[b]:
            nxt = shifted(p, b, sign)
            faces[p if sign > 0 else nxt, a, b] += sign
            p = nxt
    return faces


def check_ribbons(d):
    nodes = list(product(range(d), repeat=3))
    counts = Counter()
    all_counts = Counter()
    missed = False
    for z0 in range(d):
        root = (d//2, 0, z0)
        single = Counter()
        for p in nodes:
            for a in range(3):
                if p[a] == d - 1:
                    continue
                loop = path(root, p)
                loop[p, a] += 1
                loop.subtract(path(root, shifted(p, a)))
                faces = ribbon(p, a, root)
                assert len(faces) <= 2*(d-1)
                assert boundary(faces) == loop
                if a == 0:
                    # Omitting the xy strip after moving through z breaks closure.
                    partial = {f: v for f, v in faces.items() if f[2] != 1}
                    missed |= boundary(partial) != loop
                single.update(faces.keys())
        assert max(n for (_, _, b), n in single.items() if b == 2) <= d
        counts[z0] = max(single.values())
        all_counts.update(single)
    # A fixed tree has quadratic congestion, but each averaged face costs <= d.
    assert min(counts.values()) >= d*(d-1) > d
    assert max(all_counts.values()) <= d*d
    assert missed
    paths = Counter()
    for p, q in product(nodes, repeat=2):
        paths.update(path(p, q).keys())
    # For any axis, the central cut supplies 2k(d-k) choices of its own
    # two coordinates and d^2 choices of the other two unused coordinates.
    assert max(paths.values()) == 2*(d//2)*(d-d//2)*d*d
    assert max(paths.values()) <= d**4
    assert sum(paths.values()) == sum(sum(abs(u-v) for u, v in zip(p, q))
                                      for p, q in product(nodes, repeat=2))


def check_boxes(d, s):
    # The three-dimensional support geometry is a Cartesian product.
    origins = list(range(0, s-d+1, d))
    D = 1 << (2*d-1).bit_length()
    assert 2*d <= D < 4*d
    for index, start in enumerate(origins):
        end = origins[index+1] if index+1 < len(origins) else s
        assert d <= end-start < 2*d
        core = set(range(start, end))
        padded = {(start+k) % s for k in range(D)}
        assert core | {(p+1) % s for p in core} <= padded
        distance = [min(min((x-y) % s, (y-x) % s) for y in core) for x in range(s)]
        for v in range(s):
            w = (v+1) % s
            assert abs(distance[v]-distance[w]) <= 1
            if min(distance[v], distance[w]) < d:
                assert max(distance[v], distance[w]) <= d


if __name__ == "__main__":
    for side in (3, 4, 5):
        check_ribbons(side)
    for scale in (2, 3, 4, 5, 7, 8, 9):
        for length in (16*scale, 16*scale+1, 17*scale-1):
            check_boxes(scale, length)
    print("Exact ribbon boundaries, averaged congestion, Morrey paths and periodic boxes")
