"""Exact finite pair check of EH85 (3) and the CI62 starting weights."""
import os
import resource
import sys
from fractions import Fraction
from itertools import permutations, product

if os.getpriority(os.PRIO_PROCESS, 0) <= 0 or not __debug__:
    raise RuntimeError("positive nice and assertions required")
for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS"):
    if os.environ.get(name) != "1":
        raise RuntimeError("set thread limits before running")


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def main():
    # Nonconstant adjacent-pin law. K is the square of a symmetric transfer.
    t = [[4, 1, 1, 1], [1, 3, 1, 1], [1, 1, 5, 2], [1, 1, 2, 6]]
    k = mul(t, t)
    k2 = mul(k, k)
    k3 = mul(k, k2)
    states = range(len(t))
    pairs = list(product(states, repeat=2))
    adjacent = [[0]*len(t) for _ in states]
    for x, y, z, w in product(states, repeat=4):
        adjacent[x][y] += k[x][y]*k[y][z]*k[z][w]*k[w][x]
    assert all(adjacent[x][y] == k[x][y]*k3[y][x] for x, y in pairs)
    partition = sum(map(sum, adjacent))
    values = []
    for p, q in product(permutations(states), repeat=2):
        mean = sum(adjacent[x][y]*Fraction(k[p[x]][q[y]], k[x][y])
                   for x, y in pairs)/partition
        assert mean <= 1
        values.append(mean)
    assert max(values) == 1 and min(values) < 1
    # Selecting the two permutations from the observed pair can violate the bound.
    maximum = max(map(max, k))
    adaptive = sum(adjacent[x][y]*Fraction(maximum, k[x][y])
                   for x, y in pairs)/partition
    assert adaptive > 1
    print("Adjacent four-state marginal agrees by direct enumeration.")
    print("Fixed permutation pairs", len(values), "range", min(values), max(values))
    print("Adaptive permutation control", adaptive)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert peak*(1 if sys.platform == "darwin" else 1024) < 2_000_000_000


if __name__ == "__main__":
    main()
