"""FB137 finite proof diagnostics. Exact arithmetic and no external packages."""
from fractions import Fraction as F
from itertools import product


def geometry(h):
    # The time projection of the support, with nine boxes per test buffer.
    t = h * h
    d0 = 4 * t + 2
    b = h * ((d0 + 2 + h - 1) // h)
    w = b + 9 * h
    times = set(range(-w, w))
    core = set(range(-b, b))
    assert set(range(-4 * t - 1, 4 * t + 2)) < core
    boxes = [tuple(range(k, k + h)) for k in range(-w, w, h)]
    assert all(set(block) <= core or set(block).isdisjoint(core) for block in boxes)
    # A time product includes the crossing and ends exactly at the next root.
    seen = []
    for left, right in zip(boxes, boxes[1:]):
        edges = [(j, j + 1) for j in left]
        assert edges[-1][1] == right[0]
        assert all(x in times and y in times for x, y in edges)
        assert all(x in left and y in left for x, y in edges[:-1])
        if (left[-1] in core) != (right[0] in core):
            seen.append(edges[-1])
    assert seen == [(-b - 1, -b), (b - 1, b)]
    # Only this time incidence can arise for a mixed plaquette.
    for k in range(-w, w - 1):
        if {k, k + 1}.isdisjoint(core):
            assert k + 1 < -b or k >= b
        elif not {k, k + 1} <= core:
            assert (k, k + 1) in seen
    for u in (2 * w, 3 * w, 13 * w + 1):
        other = {z + u for z in times}
        assert times.isdisjoint(other) and min(other) - max(times) == u - 2 * w + 1
    # An extra crossing at the right end would use an exterior vertex.
    assert boxes[-1][-1] + 1 not in times


def absorption():
    # Two values of an unconditioned boundary Z, three of the center C.
    # A very large additive mark leaves the centered calculation invariant.
    rows = [[F(31), F(8), F(1, 97)], [F(33), F(7), F(1, 88)]]
    normalized = [[p / sum(line) for p in line] for line in rows]
    cross = max(a[i] * b[j] / (a[j] * b[i])
                for a, b in product(rows, repeat=2) for i, j in product(range(3), repeat=2))
    assert 1 < cross < F(3, 2)
    for mark in ([F(0), F(1), F(10000)], [F(10 ** 20 + v) for v in (0, 1, 10000)]):
        for q in (F(1, 2), F(1, 9981), F(993, 995)):
            zlaw = (q, 1 - q)
            center = [sum(w * row[i] for w, row in zip(zlaw, normalized)) for i in range(3)]
            assert all(1 / cross <= p / center[i] <= cross
                       for row in normalized for i, p in enumerate(row))
            mean = sum(p * g for p, g in zip(center, mark))
            variance = sum(p * (g - mean) ** 2 for p, g in zip(center, mark))
            var_means, within = F(), F()
            for w, law in zip(zlaw, normalized):
                m = sum(p * g for p, g in zip(law, mark))
                within += w * sum(p * (g - m) ** 2 for p, g in zip(law, mark))
                var_means += w * (m - mean) ** 2
            assert variance == within + var_means
            assert var_means <= (cross - 1) ** 2 * variance
            assert variance <= F(4, 3) * within


def records(r, w, u):
    # A reversible sign row with eigenvalue r and two independent noisy ends.
    # Compute the complete two-record law by summing over the raw boundaries.
    bits = (-1, 1)
    pairs = list(product(bits, repeat=2))
    q = u - 2 * w + 1
    assert q > 0

    def edge(x, y, lag):
        return (1 + x * y * r ** lag) / 2

    def law(a, x, y):
        return edge(x, a[0], 1) * edge(y, a[1], 1)

    def raw(x, y, z):
        return F(1, 2) * edge(x, y, w) * edge(y, z, w - 1)

    labels = list(product(bits, repeat=3))
    marg = {a: sum(raw(x, y, z) * law(a, x, z) for x, y, z in labels) for a in pairs}
    mean = [{a: sum(row[j] * raw(*row) * law(a, row[0], row[2]) for row in labels) / marg[a]
             for a in pairs} for j in range(3)]
    assert sum(marg.values()) == 1
    eps = 1 - sum(marg[a] * mean[1][a] ** 2 for a in pairs)
    assert 0 <= eps <= 1 - r ** (2 * w)  # using the right report alone
    centered_sq = F()
    projected = F()
    for a, b in product(pairs, repeat=2):
        joint = sum(F(1, 2) * edge(x, y, 2 * w - 1) * law(a, x, y) * edge(y, z, q)
                    * edge(z, v, 2 * w - 1) * law(b, z, v)
                    for x, y, z, v in product(bits, repeat=4))
        centered = joint - marg[a] * marg[b]
        assert centered == marg[a] * marg[b] * r ** q * mean[2][a] * mean[0][b]
        centered_sq += centered ** 2 / (marg[a] * marg[b])
        projected += joint * mean[1][a] * mean[1][b]
    # Rank one above implies the squared operator norm equals the squared HS norm.
    norm = r ** q * sum(marg[a] * mean[0][a] ** 2 for a in pairs)
    assert centered_sq == norm ** 2 and abs(projected) <= norm <= r ** q
    assert F(q, u) * (1 - r ** u) <= 1 - norm
    # Upper bound the two endpoint errors via the exact epsilon. Each square root
    # is bounded by half the sum of its two nonnegative arguments.
    cost = r ** q * (4 * eps + 2 * (1 - r ** w))
    assert projected >= r ** u - cost
    assert cost <= F(10 * w, q) * (1 - r ** u)
    # The same fair coin in both records would give maximal correlation one.
    shared = sum(F(k * k, 2) for k in bits)
    independent = sum(F(k * j, 4) for j, k in product(bits, repeat=2))
    assert independent == 0 and shared == 1 > r ** q
    return (1 - norm) / (1 - r ** u)


if __name__ == "__main__":
    for h in (2, 3, 4, 11):
        geometry(h)
    absorption()
    for rho in (F(1, 3), F(7, 8), F(999999, 1000000)):
        for width in (2, 4):
            for lag in (2 * width, 3 * width, 32 * width):
                loss_ratio = records(rho, width, lag)
    print("Last finite record/row loss ratio %.10f" % float(loss_ratio))
    print("Support, centered absorption and disjoint record checks completed.")
