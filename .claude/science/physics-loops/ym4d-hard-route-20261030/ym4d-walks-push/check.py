"""Exact diagnostics for row 2118. Prints aggregates and writes no data files."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.dont_write_bytecode = True
lane = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(lane / "ym4d-sfsheet-repair"))
sys.path.insert(0, str(lane / "ym4d-sfsheet-repair-check"))
from walks import advance, neighbours
from graph import col, plaqs


def four_step_endpoints():
    """Build from plaquette boundaries on the cover, without Laurent multiplication."""
    root = ((0, 0, 0, 0), 0)
    paths = Counter({(root, node): 1 for node in neighbours(root, None)})
    for _ in range(3):
        paths = advance(paths, None)
    ends = [Counter() for _ in range(4)]
    for (_, (site, axis)), count in paths.items():
        ends[axis][site] += count
    assert sum(sum(dist.values()) for dist in ends) == 750

    def shifted_product(dist, steps):
        total = 0
        for point, count in dist.items():
            for axis in range(4):
                other = list(point)
                other[axis] += steps
                total += count * dist[tuple(other)]
        return total

    table = [(sum(v*v for v in row.values()), shifted_product(row, 6),
              shifted_product(row, 8)) for row in ends]
    assert table == [(754, 0, 1), (992, 4, 0), (992, 4, 0), (1008, 0, 0)]
    collisions = sum(a + 2*(b+c) for a, b, c in table)
    cyclic_eight = collisions - 750 - 8*170 - 56*4
    d_five = 6*5**5 + 16*(3*25*4 + 2*5*170 + cyclic_eight)
    assert (cyclic_eight, d_five) == (1430, 73630)
    print("Cover four-step squared norms and positive shifts (6, 8):", table)
    print("Enlarged cyclic eight-step and squared five-step bounds:", cyclic_eight, d_five)


def parity_returns():
    """Match two half-paths at their endpoint, forbidding common first or last edges."""
    periods = (6,)*4
    adj = defaultdict(list)
    for _, boundary in plaqs(periods):
        chosen = [link for link, _ in boundary if col(*link) < 2]
        mark = 0
        for (z, axis), _ in boundary:
            if col(z, axis) >= 2:
                key = axis + 4*sum(v*6**j for j, v in enumerate(z))
                mark ^= 1 << key
        v, w = chosen
        adj[v].append((w, mark))
        adj[w].append((v, mark))

    def cyclic_count(paths, use_mark):
        all_ends, firsts, lasts, both = (Counter() for _ in range(4))
        for first, last, end, mark in paths:
            key = (end, mark if use_mark else 0)
            all_ends[key] += 1
            firsts[key, first] += 1
            lasts[key, last] += 1
            both[key, first, last] += 1
        norm = lambda hist: sum(n*n for n in hist.values())
        return norm(all_ends) - norm(firsts) - norm(lasts) + norm(both)

    root = ((0, 0, 0, 0), 0)
    paths = [(end, root, end, mark) for end, mark in adj[root]]
    counts = []
    for _ in range(2, 6):
        paths = [(first, end, nxt, mark ^ extra)
                 for first, last, end, mark in paths
                 for nxt, extra in adj[end] if nxt != last]
        counts.append((cyclic_count(paths, False), cyclic_count(paths, True)))
    assert [ordinary for ordinary, _ in counts] == [4, 170, 1428, 30480]
    assert [neutral for _, neutral in counts[:3]] == [0, 24, 4]
    assert counts[-1][1] <= 744
    print("Six-torus cyclic words (all, zero mark), at lengths 4,6,8,10:", counts)

    ordinary_norm_sum = 0
    greatest_marked_norm = 0
    for neighbour, first_mark in adj[root]:
        # Store the parity at the head of the current arc. For equal terminal
        # arcs this differs from tail parity by the same fixed translation.
        states = Counter({(root, neighbour, first_mark): 1})
        for steps in range(1, 7):
            following = Counter()
            for (previous, head, mark), n in states.items():
                for nxt, extra in adj[head]:
                    if nxt != previous:
                        following[head, nxt, mark ^ extra] += n
            states = following
            if steps == 5:
                projected = Counter()
                for (tail, head, _), n in states.items():
                    projected[tail, head] += n
                ordinary_norm_sum += sum(n*n for n in projected.values())
        assert sum(states.values()) == 5**6
        greatest_marked_norm = max(greatest_marked_norm, sum(n*n for n in states.values()))
    assert ordinary_norm_sum == 73630 - 16*2
    assert greatest_marked_norm <= 26985
    print("Six-torus unmarked D5 sum and largest lifted D6 at the root:",
          ordinary_norm_sum, greatest_marked_norm)


def prices():
    old_x = Q(1, 6)
    def word_price(x):
        return 2*(4*x**4 + 170*x**6 + 1430*x**8 + 73630*x**10/(1-25*x*x))
    old_s = word_price(old_x)
    cap = Q(29, 1250)
    a, b = Q(1, 50), Q(1, 10000)
    assert old_s == Q(26713, 1154736) < cap
    assert cap - 8*old_x**4*(1-20*cap) < a
    beta = Q(601, 1000)
    t = beta**2/4
    assert beta/4*(1+t/3/(1-t/8))/(1+t/2) < Q(1482, 10000)
    assert Q(1482, 10000) < old_x*(1-2*(a+b)-3*cap)
    end = Q(1, 5)
    assert 1+24*end**4+1700*end**6+14280*end**8 > Q(20, 17)
    assert 96*end**3+10200*end**5+114240*end**7 < Q(11, 2) < Q(100, 17)
    print("Original charged test at 601/1000, selected price:", old_s)

    x = Q(9, 50)
    beta = Q(7, 10)
    t = beta**2/4
    assert beta/4*(1+t/3)/(1+(t/2)/(1-t/6)) > Q(17, 100)
    cube_and_detours = 2*180 + 4*(12*6+2*12)
    marked_norm = 5**6+4*(3*25*24+2*5*4+1000)
    assert cube_and_detours == 744 < 1000 and marked_norm == 26985 < 27000
    ten = x**10
    tail = 27000*x**12/(1-25*x*x)
    selected = [48*x**6, 8*x**8, 2000*ten, 12*tail]
    unselected = [48*x**6, 16*x**8, 24000*ten, 24*tail]
    prescribed = [16*x**4, 680*x**6, 5720*x**8, 4*73630*ten, 24*tail]
    s, u, a, b = Q(3, 400), Q(7, 500), Q(3, 400), Q(1, 1000)
    raw = word_price(x)
    assert raw < Q(51, 1000)
    assert sum(selected) < Q(37, 10000)
    assert sum(unselected) < Q(65, 10000)
    assert sum(prescribed) < Q(1, 16)
    multi = Q(51, 16*898)
    assert raw*sum(prescribed)/(1-2*raw) < multi
    assert Q(37, 10000)+multi < Q(73, 10000) < s
    assert Q(65, 10000)+2*multi < u
    charge = 2*(a+b) + s + u
    assert charge == Q(77, 2000)
    assert Q(3, 25) < t < Q(1, 8)
    assert 1+Q(1, 24)/(1-Q(1, 64)) == Q(197, 189)
    assert beta/4*Q(197, 189)/Q(53, 50) < Q(69, 400) < x*(1-charge)
    print("Endpoint 7/10, a =", a, "b =", b, "total exponential price =", charge)
    print("Exact return, block-weight and Bessel comparisons passed.")


if __name__ == "__main__":
    four_step_endpoints()
    parity_returns()
    prices()
