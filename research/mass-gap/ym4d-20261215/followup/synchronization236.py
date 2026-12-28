"""Finite falsification controls for LS236. Run with Python 3."""
from collections import Counter
from itertools import combinations, permutations, product


def cuts():
    # Exhaust the binary cuts of [2]^4 modulo complementation.
    edges = [(x, x ^ d) for x in range(16) for d in (1, 2, 4, 8) if not x & d]
    faces = []
    adj = [0] * len(edges)
    for x in range(16):
        for a, b in combinations((1, 2, 4, 8), 2):
            if x & (a | b):
                continue
            vs = {x, x ^ a, x ^ b, x ^ a ^ b}
            face = sum(1 << i for i, (u, v) in enumerate(edges) if {u, v} <= vs)
            assert face.bit_count() == 4
            faces.append(face)
            for i in range(len(edges)):
                if face >> i & 1:
                    adj[i] |= face
    end = sum(1 << i for i, (u, v) in enumerate(edges) if (u ^ v) != 8)
    assert len(faces) == 24
    # A single cut edge cannot be used as a separate parity cut.
    assert any((1 & f).bit_count() % 2 for f in faces)
    for colors in range(1 << 15):
        rem = sum(((colors >> u ^ colors >> v) & 1) << i
                  for i, (u, v) in enumerate(edges))
        while rem:
            pending = rem & -rem
            part = 0
            while pending:
                a = pending & -pending
                part |= a
                pending = (pending | (adj[a.bit_length()-1] & rem)) & ~part
            assert all((part & f).bit_count() % 2 == 0 for f in faces)
            assert part & end or part.bit_count() >= 8
            rem ^= part


def congestion(w, h):
    load = Counter()
    for x, y, layer in product(product(range(w), repeat=3),
                               product(range(w), repeat=3), range(h)):
        v = [*x, 0]
        for axis, target in [(3, layer), *enumerate(y), (3, h-1)]:
            while v[axis] != target:
                u = tuple(v)
                v[axis] += 1 if v[axis] < target else -1
                load[tuple(sorted((u, tuple(v))))] += 1
    return max(load.values()) <= h * w**3


def slots():
    # A mixed word has a frame variable of multiplicity one.
    for word in product(range(3), repeat=4):
        frames = Counter((j, word[i]) for i in range(4) for j in (i, (i+1) % 4))
        assert (1 in frames.values()) == (len(set(word)) > 1)
    # Strict majorities form a partial permutation, weak ones can repeat.
    weak_collision = False
    for ps in product(permutations(range(3)), repeat=4):
        counts = [Counter(col) for col in zip(*ps)]
        strong = [next((j for j in c if c[j] > 2), None) for c in counts]
        nonzero = [a for a in strong if a is not None]
        assert len(nonzero) == len(set(nonzero))
        weak_collision |= any(counts[0][j] >= 2 and counts[1][j] >= 2 for j in range(3))
        contrast = [(strong[0] == j) - (strong[1] == j) for j in range(3)]
        norm2 = sum(a*a for a in contrast)
        assert norm2 <= 2
        if None not in strong[:2]:
            assert norm2 == 2
    assert weak_collision


if __name__ == "__main__":
    cuts()
    slots()
    assert congestion(3, 3) and congestion(2, 5)
    assert not congestion(6, 2)
    print("LS236: cuts, paths, mixed frames and majority contrasts passed")
