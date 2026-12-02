"""Exact rational tests on one free four-dimensional Wilson box.

Run with Python 3 and no third-party modules. All printed decimal endpoints
are rounded out. The graph enumeration stores counts, never field samples.
The note gives separate short hand bounds for all three decisions.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial


BETA_HALF = F(2, 5)
MARK = F(101, 100)
LAST_SPIN = 6


def bessel(order):
    """Bracket I_order(4/5) by positive terms and a geometric tail."""
    term = BETA_HALF**order / factorial(order)
    total = term
    for k in range(1, 13):
        term *= BETA_HALF**2 / (k * (order + k))
        total += term
    ratio = BETA_HALF**2 / (13 * (order + 13))
    return total, total + term * ratio / (1 - ratio)


def divide_positive(a, b):
    return a[0] / b[1], a[1] / b[0]


def display(pair, digits=9):
    unit = 10**digits
    low = pair[0] * unit
    high = pair[1] * unit
    lo = low.numerator // low.denominator
    hi = -((-high.numerator) // high.denominator)
    return f"[{lo // unit}.{lo % unit:0{digits}d}, {hi // unit}.{hi % unit:0{digits}d}]"


def fourier_tests():
    vals = [divide_positive(bessel(k + 1), bessel(1)) for k in range(LAST_SPIN + 2)]
    vals[0] = (F(1), F(1))
    # Compress exact endpoints outwards before taking high powers.
    unit = 10**15
    def grid(pair):
        low, high = (value * unit for value in pair)
        return (F(low.numerator // low.denominator, unit),
                F(-((-high.numerator) // high.denominator), unit))
    vals = [grid(pair) for pair in vals]
    t = vals[1]
    circle = divide_positive(bessel(1), bessel(0))
    print("SU(2) fundamental", display(t), "U(1) charge one", display(circle))
    print("marked string prices: SU(2), s=3", display(tuple(5 * MARK * x for x in t)),
          "SU(2), s=4", display(tuple(7 * MARK * x for x in t)),
          "U(1), s=3", display(tuple(5 * MARK * x for x in circle)))
    assert 5 * MARK * t[1] < 1 < min(7 * MARK * t[0], 5 * MARK * circle[0])

    def tail(power):
        ratio = F(4, 5**power)
        return ratio**(LAST_SPIN + 1) / (1 - ratio)

    def endpoints(which):
        r = [pair[which] for pair in vals]
        z = a = c = d = F(0)
        for k in range(LAST_SPIN + 1):
            dim = k + 1
            fusion = [k + 1] if k == 0 else [k - 1, k + 1]
            adj = sum((i + 1) * r[i] for i in fusion)
            adj2 = sum((i + 1) * r[i]**2 for i in fusion)
            z += dim**2 * r[k]**6
            a += dim * r[k]**5 * adj
            c += dim * r[k]**4 * adj2
            d += r[k]**4 * adj**2
        sign = -1 if which == 0 else 1
        return (z + sign * tail(5), a + sign * 2 * tail(5),
                c + sign * 2 * tail(4), d + sign * 4 * tail(4))

    z, a, c, d = zip(endpoints(0), endpoints(1))
    mean = divide_positive(a, z)
    q = [t[i] * (1 + mean[i]**2) / (1 + t[i] * mean[i]**2) for i in (0, 1)]
    assert q[0] > F(99, 500)
    print("ceiling: square character mean", display(mean), "conditional", display(q), "> 99/500")
    delta = 2 * d[0] - c[1], 2 * d[1] - c[0]
    assert c[0] > 0 and delta[0] > 0
    bypass = [1 / (1 + vals[2][1-i] * delta[1-i]**2 / (3 * c[i]**2)) for i in (0, 1)]
    assert bypass[0] > F(1, 4)
    print("fusion: unnormalized rim", display(c), "two traces", display(d),
          "singlet fraction", display(bypass), "> 1/4")


def cube_inventory():
    vertices = list(product(range(2), repeat=3))
    edges = [(i, j) for i, a in enumerate(vertices) for j, b in enumerate(vertices[:i])
             if sum(x != y for x, y in zip(a, b)) == 1]
    counts = Counter()
    # Edge zero is fixed. All twelve roots are equivalent by cube symmetry.
    for mask in range(1, 1 << len(edges), 2):
        neighbors = [set() for _ in vertices]
        for k, (a, b) in enumerate(edges):
            if mask & (1 << k):
                neighbors[a].add(b)
                neighbors[b].add(a)
        used = {i for i, adj in enumerate(neighbors) if adj}
        if any(len(neighbors[i]) < 2 for i in used):
            continue
        reached = {edges[0][0]}
        stack = list(reached)
        while stack:
            for i in neighbors[stack.pop()] - reached:
                reached.add(i)
                stack.append(i)
        if reached == used:
            counts[len(used), mask.bit_count()] += 1
    # Positive Bessel series: r_1 <= 1/5 and r_(k+1)/r_k <= (2/5)/(k+2).
    tree = MARK * F(1, 5) / (1 - F(2, 15))
    chord = MARK * F(4, 5) / (1 - F(3, 10))
    total = sum(count * tree**(v - 1) * chord**(m - v + 1)
                for (v, m), count in counts.items())
    assert total < 1
    print("rooted cube graphs (vertices, edges):", dict(sorted(counts.items())))
    print("marked component sum upper bound", display((total, total)), "< 1")
    print("rooted graphs", sum(counts.values()))


if __name__ == "__main__":
    fourier_tests()
    cube_inventory()
