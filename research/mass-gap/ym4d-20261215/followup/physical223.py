"""Exact finite controls for PS223. Run with python3 -I physical223.py."""
from fractions import Fraction as Q
from math import comb


def powers(common_color):
    """Each iteration loses at most five available degrees at the upper end."""
    rounds, top = 31, 9 + 5 * 31
    b = [0] * (top + 1)
    b[1] = 100  # infinite price for the zero one-slot mean, capped above 8
    m = [0] * (top + 1)
    for _ in range(rounds):
        top -= 5
        new_b, new_m = b[:top + 1], m[:top + 1]
        for k in range(2, top + 1):
            if k % 2:
                smooth = [2 * (k - j) + Q(m[j - 1] + m[j + 1], 2)
                          for j in range(3, k + 1, 2)]
            else:
                smooth = [2 * (k - j) + m[j] for j in range(0, k, 2)]
            general, diagonal = [8] + smooth, [8] + smooth
            for n in range(1, 6):
                for c in range(n + 2):
                    j = k + n - 2 * c
                    if j < 0 or (j == 0 and k > n + 2):
                        continue
                    price = Q(3 * n, 2) - 1 + c + b[j]
                    general.append(price)
                    if not (common_color and n == 1 and c > 0):
                        diagonal.append(price)
            new_b[k] = max(b[k], min(general))
            if k % 2 == 0:
                new_m[k] = max(m[k], min(diagonal))
        b, m = new_b, new_m
    return b[2:], m[2::2]


def pairings(slots):
    """All complete pairings, even slot 2i local and odd slot 2i+1 segment."""
    if not slots:
        yield ()
        return
    for j in range(1, len(slots)):
        for tail in pairings(slots[1:j] + slots[j + 1:]):
            yield ((slots[0], slots[j]),) + tail


def graph_cost(pairs):
    """Sum all directed chain sources, dropping one arrow per residual cycle."""
    links = {}
    local = segment = 0
    for x, y in pairs:
        if x % 2 == y % 2:
            if x % 2:
                segment += 1
            else:
                local += 1
        else:
            if x % 2:
                x, y = y, x
            links[x // 2] = y // 2
    assert local == segment
    cost = segment
    while links:
        sources = set(links) - set(links.values())
        if sources:
            del links[min(sources)]
        else:
            cost += 1
            del links[min(links)]
    return cost


def test_graphs():
    all_graphs = list(pairings(tuple(range(8))))
    assert len(all_graphs) == 105
    good = [g for g in all_graphs if all(x // 2 != y // 2 for x, y in g)]
    # Inclusion-exclusion for four forbidden internal pairs.
    assert len(good) == 105 - 4 * 15 + 6 * 3 - 4 + 1 == 60
    assert max(map(graph_cost, good)) == 2
    assert max(map(graph_cost, all_graphs)) == 4  # with self-pairings
    # Incomplete pairings before the four factors of epsilon.
    b = {8: 8, 6: 5, 4: 4, 2: 3}
    assert [8 - c - b[8 - 2 * c] for c in range(4)] == [0, 2, 2, 2]
    assert 8 - 1 - 4 > 2  # a weaker estimate for the sixth entry fails
    # A tempting two-term bound for (4) misses the one-pair contribution.
    s, radius = 32, 32**2
    assert Q(1, s**4 * radius**5) > (Q(1, s**2) + Q(1, radius))**8


def plus(*polys):
    return tuple(sum(p[j] for p in polys if j < len(p))
                 for j in range(max(map(len, polys))))


def times(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return tuple(out)


def derivative(p):
    # sin(theta) d/dtheta = (x^2 - 1) d/dx on x = cos(theta).
    return times((-1, 0, 1), tuple(i * p[i] for i in range(1, len(p))))


def haar(p):
    # Constant Fourier component of x^j.
    return sum(Q(p[i] * comb(i, i // 2), 2**i) for i in range(0, len(p), 2))


def test_two_replacements():
    x = (0, 1)
    f = (-1, 2, 2)  # cos(2 theta) + 2 cos(theta)
    t = plus(f, x)
    # E[D Y] = -E[x Y], so E[f Y] = E[t Y] + E[D Y].
    for n in range(9):
        y = (0,) * n + (1,)
        assert haar(times(f, y)) == haar(times(t, y)) + haar(derivative(y))
    result = plus(times(t, t), derivative(f), derivative(t))
    target = haar(times(f, f))
    assert target == haar(result) == Q(5, 2)
    for bad in (f, t):
        assert target != haar(plus(times(t, t), derivative(bad)))
    # Y=x is not exterior. Keeping it in (13) without its derivative is wrong.
    assert haar(times(times(f, f), x)) != haar(times(result, x))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    b, m = powers(True)
    assert [2 * x for x in b] == [6, 5, 8, 11, 10, 13, 16, 15]
    assert m == [3, 5, 7, 8]
    assert powers(False)[0][6] < 8
    test_graphs()
    test_two_replacements()
    print("PS223 exact controls passed: powers, pairings, dyadic term, exterior derivatives")


if __name__ == "__main__":
    main()
