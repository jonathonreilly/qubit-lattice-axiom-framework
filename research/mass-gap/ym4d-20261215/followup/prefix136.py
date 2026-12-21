"""Graph check for FP136. No field samples or mass estimate."""
from itertools import product, combinations


def check(s, b, h):
    origin = (0, 0, 0)
    vertices = list(product(range(s), repeat=3))

    def shift(v, i, k):
        return tuple((x + k*(i == j)) % s for j, x in enumerate(v))

    def edge(x, y):
        d, = [i for i in range(3) if x[i] != y[i]]
        if shift(y, d, 1) == x:
            return (y, d)
        assert shift(x, d, 1) == y
        return (x, d)

    def inside(v, q):
        return all(y <= x <= y+b for x, y in zip(v, q))

    def planar(xvals, yvals):
        return [(x, y) for j, y in enumerate(yvals)
                for x in (xvals if not j % 2 else list(reversed(xvals)))]

    def traverse(path, root):
        assert len(set(path)) == len(path)
        k = path.index(root)
        for i, x in enumerate(path):
            if i != k:
                parent[x] = path[i + (1 if i < k else -1)]
                edge(x, parent[x])

    small = list(product((s//4, 3*s//8), repeat=3))
    parent = {}
    for v in vertices[1:]:
        i = next(i for i, x in enumerate(v) if x)
        for q in small:
            if v[0] == q[0] and v != q and inside(v, q):
                i = 1 if v[1] != q[1] else 2
        parent[v] = shift(v, i, -1)
    long = []
    m = 2 * (s//16)
    for i in range(3):
        plane = planar(range(m), range(m))
        path = [tuple((s//2+j, y, z)[(a-i) % 3] for a in range(3))
                for j in range(m)
                for y, z in (plane if j % 2 == 0 else plane[::-1])]
        traverse(path, path[0])
        long.append((shift(origin, i, -1), i))

    corners = sorted(product(range(5*s//8, 7*s//8-h+1, h), repeat=3), key=sum)
    for x0, y0, z0 in corners:
        half = planar(list(reversed(range(h//2))), range(h))
        left = [(x0+x, y0+y, z0+j) for j in range(h)
                for x, y in (half if not j % 2 else half[::-1])]
        path = left + [(2*x0+h-1-x, y, z) for x, y, z in left[::-1]]
        traverse(path, (x0, y0, z0))
        long.append(edge(path[0], path[-1]))

    def attachment(x):
        seen = set()
        while x != origin:
            e = edge(x, parent[x])
            assert e not in seen
            seen.add(e)
            x = parent[x]
        return seen

    tree = {edge(x, y) for x, y in parent.items()}
    assert len(tree) == s**3-1
    assert not tree.intersection(long)
    for x in vertices:
        attachment(x)
    faces = [{(v, i), (v, j), (shift(v, i, 1), j), (shift(v, j, 1), i)}
             for v in vertices for i, j in combinations(range(3), 2)]

    def close(edges, pending):
        result = set(edges)
        while True:
            start = len(result)
            unresolved = []
            for face in pending:
                missing = face - result
                if len(missing) == 1:
                    result.update(missing)
                elif missing:
                    unresolved.append(face)
            if len(result) == start:
                return result
            pending = unresolved

    known, used = set(tree), set()
    for q in small:
        local = [f for f in faces if all(inside(x, q) and inside(shift(x, i, 1), q)
                                        for x, i in f)]
        done = close(known, local)
        assert len(done-known) == b*b*(2*b+3)
        for x, i in done-known:
            used |= attachment(x) | attachment(shift(x, i, 1)) | {(x, i)}
        known = done

    for j, (x, i) in enumerate(long):
        a, c = attachment(x), attachment(shift(x, i, 1))
        private = (a ^ c) | {(x, i)}
        # Earlier cube attachments can use the straight portion of an
        # axis. Only the interior of its late detour needs to stay private.
        if j < 3:
            available = {e for e in private if s//2 <= e[0][j] < s//2+m
                         and s//2 <= shift(e[0], e[1], 1)[j] < s//2+m}
            assert len(available) == m**3-1
        else:
            available = private
        assert not used.intersection(available)
        assert len(private) == (s+m**3-m if j < 3 else h**3)
        used |= a | c | {(x, i)}
    assert len(close(known.union(long), faces)) == 3*s**3
    assert len(close(known.union(long[1:]), faces)) < 3*s**3
    print("side, early squares, winding, contractible, total links",
          s, len(known-tree), 3, len(corners), 3*s**3)


if __name__ == "__main__":
    check(16, 1, 2)
    check(32, 2, 4)
