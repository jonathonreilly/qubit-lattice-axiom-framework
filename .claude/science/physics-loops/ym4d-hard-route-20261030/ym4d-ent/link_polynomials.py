"""Check every partial vertex link containing a specified two-edge path.

Signed rays are paired as (0,1), (2,3), (4,5), (6,7). The two possible
endpoint types represent all initial paths under signed axis permutations.
All weights are rational. Only summary statistics are printed.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations


def edge(u, v):
    return (min(u, v), max(u, v))


def completions(path):
    base = frozenset(edge(u, v) for u, v in zip(path, path[1:]))
    unused = set(range(8)).difference(path)
    out = defaultdict(list)
    for t in range(len(unused) + 1):
        for middle in permutations(unused, t):
            arc = (path[-1], *middle, path[0])
            if any(u == (v ^ 1) for u, v in zip(arc, arc[1:])):
                continue
            added = [edge(u, v) for u, v in zip(arc, arc[1:])]
            rays = frozenset((*path, *middle))
            # Delete an arbitrary subset of added edges. The full-mask
            # case is a complete cycle and has exactly one continuation.
            for mask in range((1 << len(added)) - 1):
                known = base.union(e for i, e in enumerate(added) if mask >> i & 1)
                out[known].append((rays, len(rays) - len(known)))
    return base, out


def check(path):
    x = Fraction(2, 7)
    discount = Fraction(4, 5)
    base, states = completions(path)
    largest_forbidden = Fraction(0)
    largest_other = Fraction(0)
    for known, choices in states.items():
        if known != base:
            largest_other = max(largest_other, sum(x**j for _, j in choices))
        for forbidden in range(8):
            value = sum(x**j for rays, j in choices if forbidden not in rays)
            largest_forbidden = max(largest_forbidden, value)
    assert largest_other <= 1 and largest_forbidden <= discount

    total = Fraction(0)
    coeff = Counter()
    for rays, j in states[base]:
        coeff[j] += 1
        extra = rays.difference(path)
        eligible = len(rays) >= 5 or (len(rays) == 4 and all((r ^ 1) not in rays for r in extra))
        total += x**j * (discount if eligible else 1)
    assert total < 1
    print("path", path, "counts", [coeff[j] for j in range(1, 7)])
    print("  other one-vertex maximum", largest_other)
    print("  forbidden-ray maximum", largest_forbidden)
    print("  two-vertex block bound", total)


def check_root():
    counts = Counter()
    for first in range(8):
        for size in range(3, 9):
            for rest in permutations(range(first + 1, 8), size - 1):
                if rest[0] > rest[-1]:
                    continue
                cycle = (first, *rest, first)
                if all(u != (v ^ 1) for u, v in zip(cycle, cycle[1:])):
                    counts[size] += 1
    weight = sum(n * Fraction(2, 7)**size for size, n in counts.items())
    assert weight < 3
    print("root cycles by degree 3..8:", *(counts[d] for d in range(3, 9)))
    print("root weight bound:", weight)


if __name__ == "__main__":
    for path in ((0, 2, 4), (0, 2, 1)):
        check(path)
    check_root()
