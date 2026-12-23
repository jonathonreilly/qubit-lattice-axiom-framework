"""GT176i finite combinatorial controls. No Wilson samples or scaling inference."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial


def intersections(h, mix):
    # One end only. Index the edge by direction and base, with x along the run.
    words = []
    for u, v in product(range(h), repeat=2):
        d = 1
        edges = [(0, 0, 0, 0)]
        while d < h:
            y, z = u % d, v % d
            a, b = u % (2*d), v % (2*d)
            c = d + ((u+v) % d if mix else 0)
            edges.extend((0, x, y, z) for x in range(d, c))
            edges.extend((1, c, j, z) for j in range(y, a))
            edges.extend((2, c, a, j) for j in range(z, b))
            edges.extend((0, x, a, b) for x in range(c, 2*d))
            d *= 2
        assert len(edges) == len(set(edges)) == h+u+v
        words.append(edges)
    counts = Counter(x for w in words for x in w)
    if mix:
        for (axis, x, _, _), n in counts.items():
            if x:
                d = 1 << (x.bit_length()-1)
                assert n*d*d <= h*h*(2 if axis == 0 else 1)
    sums = [sum(counts[e] for e in w) for w in words]
    assert sum(sums) == sum(n*n for n in counts.values())
    return Fraction(max(sums), h*h)


def star_count(r, s):
    # Exhaust all labelled simple bipartite graphs, retaining minimal edge covers.
    found = 0
    for mask in range(1 << (r*s)):
        edges = [(i, j) for i in range(r) for j in range(s)
                 if mask & (1 << (i*s+j))]
        left = Counter(i for i, j in edges)
        right = Counter(j for i, j in edges)
        if len(left) != r or len(right) != s:
            continue
        if all(left[i] == 1 or right[j] == 1 for i, j in edges):
            found += 2**sum(left[i] == right[j] == 1 for i, j in edges)
    return found


def recurrence(r, s):
    # Enumerate the component containing the distinguished first left vertex.
    if not r or not s:
        return int(r == s == 0)
    a = sum(comb(s, j) * recurrence(r-1, s-j) for j in range(1, s+1))
    b = sum(s * comb(r-1, i-1) * recurrence(r-i, s-1) for i in range(1, r+1))
    return a+b


def graph_controls():
    # Truncated bivariate exponential of x(exp y - 1) + y(exp x - 1).
    terms = Counter()
    for k in range(1, 5):
        for key in ((1, k), (k, 1)):
            terms[key] += Fraction(1, factorial(k))
    series = Counter()
    power = {(0, 0): Fraction(1)}
    for k in range(5):
        nxt = Counter()
        for (i, j), x in power.items():
            series[i, j] += x / factorial(k)
            for (u, v), y in terms.items():
                if max(i+u, j+v) <= 4:
                    nxt[i+u, j+v] += x*y
        power = nxt
    for i, j in product(range(5), repeat=2):
        exact = star_count(i, j)
        assert exact == recurrence(i, j)
        assert exact == series[i, j]*factorial(i)*factorial(j)
    print("GT labelled minimal covers with chosen centers, 4 by 4", recurrence(4, 4))


if __name__ == "__main__":
    graph_controls()
    for h in (2, 4, 8, 16, 32):
        good, fixed = intersections(h, True), intersections(h, False)
        assert good < 7
        print("GT width, maximal intersections per word divided by count",
              h, good, "fixed-column control", fixed)
    assert fixed > good
