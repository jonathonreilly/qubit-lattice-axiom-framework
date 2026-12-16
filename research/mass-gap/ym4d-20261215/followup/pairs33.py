"""Finite geometric checks for pairs33. These do not certify Wilson estimates."""
from itertools import product


def walk(start, end, order):
    y = list(start)
    for i in order:
        while y[i] != end[i]:
            y[i] += 1 if y[i] < end[i] else -1
            yield tuple(y)


def tree_path(root, x, side):
    y = list(root)
    for j in reversed(range(side.bit_length() - 1)):
        for i in range(4):
            if abs(x[i] - root[i]) & (1 << j):
                for _ in range(1 << j):
                    y[i] += 1 if x[i] > root[i] else -1
                    yield tuple(y)
    assert tuple(y) == x


def check(s, shift, exterior=True):
    H, m = 8, 2
    c = s // 2
    lo = (-H // 2, 0, 0, 0)
    hi = (s + H // 2, *shift)
    X = min(lo[1], hi[1]) - 1 if exterior else 0
    start = (lo[0], X, *lo[2:])
    connector = [*walk(lo, start, [1]), *walk(start, hi, [0, 2, 3, 1])]
    parent = {lo: None}
    for upper, root in enumerate((lo, hi)):
        for offset in product(range(H), repeat=4):
            x = tuple(a + (d if not upper or i else -d)
                      for i, (a, d) in enumerate(zip(root, offset)))
            if (x[0] > c) != upper:
                continue
            path = [lo] + (connector if upper else []) + list(tree_path(root, x, H))
            if len(set(path)) < len(path):
                raise ValueError("repeated vertex")
            for u, v in zip(path, path[1:]):
                if parent.setdefault(v, u) != u:
                    raise ValueError("conflicting parent")
        # Exact spatial and temporal packet endpoints, independent of c.
        origin = (s + m if upper else -m, *(y + H // 2 for y in root[1:]))
        for offset in product(range(m), repeat=4):
            x = tuple(a + (d if not upper or i else -d)
                      for i, (a, d) in enumerate(zip(origin, offset)))
            z = x
            while z != origin:
                assert all(abs(z[i] - origin[i]) < m for i in range(4))
                z = parent[z]
            suffix = [origin, *tree_path(origin, x, m)]
            assert all(parent[v] == u for u, v in zip(suffix, suffix[1:]))


def reduced(word):
    out = []
    for a in word:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return out


for lag, delta in product(range(4), [(0, 0, 0), (-1, 1, 2), (2, -2, 0)]):
    check(lag, delta)
try:
    check(0, (0, 0, 0), exterior=False)
except ValueError:
    pass
else:
    raise AssertionError("interior connector should repeat upper tree vertices")

# Edge 1 is up at the left, 2 right at top, 3 up at right, 4 right at bottom.
p = [1, 2, -3, -4]
inv = [-a for a in reversed(p)]
ref = [-1, 4, 3, -2]
assert reduced([-1] + inv + [1]) == ref
assert reduced(inv) != ref
print("Prefix and suffix checks completed for 12 small configurations.")
print("The interior connector and omitted plaquette conjugation both fail.")
