"""SR134 finite diagnostics. Exact small identities only. Run with assertions."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


Q = (1, 2, 3, 4, -1, -2, -3, -4)  # signed 1,i,j,k
TABLE = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))


def mul(a, b):
    return (-1 if a * b < 0 else 1) * TABLE[abs(a) - 1][abs(b) - 1]


def inv(a):
    return a if abs(a) == 1 else -a


def word(edges):
    v = 1
    for a in edges:
        v = mul(v, a)
    return v


def gauge():
    # Each row lists the four already oriented factors of a face.
    sheets = ((2, -4, 1, 3), (3, 2, -3, -1))
    for mask in product(range(2), repeat=4):
        changes = [i for i in range(4) if mask[i] != mask[(i + 1) % 4]]
        for i in changes or [0]:
            seen = set()
            for g in Q:
                fields = [list(v) for v in sheets]
                a = fields[mask[i]]
                j = (i + 1) % 4
                a[i] = mul(a[i], inv(g))
                a[j] = mul(g, a[j])
                original = word(sheets[mask[i]])
                expected = mul(mul(g, original), inv(g)) if j == 0 else original
                assert word(a) == expected
                seen.add(word(fields[r][k] for k, r in enumerate(mask)))
            # Without a genuine change of sheet the Haar conclusion fails.
            assert len(seen) == (len(Q) if changes else 1)


def local():
    # Finite surrogate for two conditionally independent samples.
    # The retained prefix z is shared. Candidate u enters one of six faces.
    def weight(x, z, u, y):
        return 2 ** sum(1 + (t == y) - (t == -y)
                        for t in (x, x, z, 1, 2, u))

    mass = defaultdict(int)
    signed = defaultdict(int)
    grouped = defaultdict(int)
    grouped_sign = defaultdict(int)
    norm = {}
    bad = False
    for z in (1, -1):
        w = {(x, u, y): weight(x, z, u, y)
             for x, u, y in product((1, 2), (1, -1, 2), Q)}
        sums = {(x, u): sum(w[x, u, y] for y in Q)
                for x, u in product((1, 2), (1, -1, 2))}
        norm[z] = sum(w.values())
        for (x, u), (xx, v) in product(sums, repeat=2):
            p = [F(w[x, u, y], sums[x, u]) for y in Q]
            q = [F(w[x, v, y], sums[x, v]) for y in Q]
            score = sum(a * (a - b) / (a + b) for a, b in zip(p, q))
            tri = sum((a - b) ** 2 / (2 * (a + b)) for a, b in zip(p, q))
            assert score == tri
            wrong = sum(a * F(w[x, u, y] - w[x, v, y],
                               w[x, u, y] + w[x, v, y])
                        for y, a in zip(Q, p))
            bad |= wrong != tri
            for y, yy in product(Q, repeat=2):
                m = w[x, u, y] * w[xx, v, yy]
                record = tuple(tuple(sorted(pair))
                               for pair in ((x, xx), (u, v), (y, yy)))
                for sign, shown in ((1, u), (-1, v)):
                    d = (z, x, shown)
                    mass[d] += m
                    signed[d] += sign * m
                    grouped[d, record] += m
                    grouped_sign[d, record] += sign * m
        for x, u in sums:
            f = F(sums[x, u], sum(t for (i, _), t in sums.items() if i == x))
            h = F(sum(t for (_, j), t in sums.items() if j == u), norm[z])
            d = (z, x, u)
            assert F(signed[d], mass[d]) == (f - h) / (f + h)
    assert bad, "dropping both staple normalizers went undetected"
    delta = F(0)
    for d in mass:
        keys = [k for k in grouped if k[0] == d]
        b = F(signed[d], mass[d])
        assert sum(grouped_sign[k] for k in keys) == b * sum(grouped[k] for k in keys)
        delta += sum(F(grouped_sign[k] ** 2, grouped[k]) for k in keys) - mass[d] * b * b
    assert delta > 0, "moving the square through the posterior had no effect"


def dual():
    # Enumerate all corner-separating two-colorings. A crossing dual edge
    # joins the centers on the two sides of the primal bond, or an outer arc.
    w, h = 2, 3
    corners = ((0, 0), (w, h))
    sites = set(product(range(w + 1), range(h + 1)))
    free = sorted(sites.difference(corners))
    bonds = []
    for i, j in sites:
        if i < w:
            bonds.append(((i, j), (i + 1, j),
                          "A" if not j else (i, j - 1),
                          "B" if j == h else (i, j)))
        if j < h:
            bonds.append(((i, j), (i, j + 1),
                          "B" if not i else (i - 1, j),
                          "A" if i == w else (i, j)))
    for colors in product((0, 1), repeat=len(free)):
        labels = dict(zip(free, colors))
        labels[corners[0]], labels[corners[1]] = 0, 1
        graph = defaultdict(list)
        for u, v, a, b in bonds:
            if labels[u] != labels[v]:
                graph[a].append(b)
                graph[b].append(a)
        seen, stack = {"A"}, ["A"]
        while stack:
            for node in graph[stack.pop()]:
                if node not in seen:
                    seen.add(node)
                    stack.append(node)
        assert "B" in seen


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    gauge()
    local()
    dual()
    print("SR134 exact finite diagnostics passed. Omitted normalizers and early square detected.")
