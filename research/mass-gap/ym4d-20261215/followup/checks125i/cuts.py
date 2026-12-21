"""Exact discrete checks of RP125i. Anisotropic Ising weights in 1+1 dimensions."""

from itertools import product
from math import prod

import os
import resource
import sys


def budget():
    assert __debug__ and sys.platform == "darwin"
    for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                 "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[name] == "1"
    nice = os.getpriority(os.PRIO_PROCESS, 0)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert nice > 0 and 0 < rss < 1_000_000_000
    return nice, rss


def multiply(a, b):
    bt = tuple(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in bt] for row in a]


def power(a, k):
    assert k > 0
    if k == 1:
        return a
    h = power(a, k//2)
    square = multiply(h, h)
    return multiply(square, a) if k % 2 else square


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def cycle(row):
    return prod(1 + (s == t) for s, t in zip(row, row[1:] + row[:1]))


letters = list(product((0, 1), repeat=2))
test = {(0, 0): 1, (0, 1): 2, (1, 0): 4, (1, 1): 3}
norm = sum(v*v for v in test.values())


def columns(n):
    """Time loops assigned to the left column. Keep the insertion scaled by norm."""
    cols = list(product((0, 1), repeat=n))
    size = len(cols)
    t = [cycle(c) for c in cols]
    step = [[t[i] * prod((1 + (x == y))**2 for x, y in zip(c, d))
             for d in cols] for i, c in enumerate(cols)]
    cuts = [[[0]*size for _ in cols] for _ in range(4)]
    cache = {}
    for a, b, c, d in product(range(size), repeat=4):
        w = step[a][b]*step[b][c]*step[c][d]
        key = cols[a][0], cols[b][:2], cols[c][:2], cols[d][0]
        if key not in cache:
            left, (x, u), (y, v), right = key
            terms = []
            for halves, rev in [(1, False), (1, True), (0, False), (2, False)]:
                def departure(z):
                    i, k = z
                    space = (1+(left == i)) * (1+(i == k)) * (1+(k == right))
                    return space**halves * (1+(i == u)) * (1+(k == v))

                def score(z):
                    return test[z[::-1] if rev else z]

                terms.append((departure((x, y)),
                              score((x, y))*sum(score(z)*departure(z) for z in letters)))
            cache[key] = terms
        for mat, (den, num) in zip(cuts, cache[key]):
            assert w % den == 0
            mat[a][d] += (w//den)*num
    forward, reverse, _, _ = cuts
    assert all(reverse[i][j]*t[j] == forward[j][i]*t[i]
               for i, j in product(range(size), repeat=2))
    assert forward != reverse
    return step, cuts


def rows(n):
    """Independent time transfer, repeated timelike bonds at period two included."""
    states = list(product((0, 1), repeat=6))
    matrix = [[cycle(x)*cycle(y)*2**sum(i == j for i, j in zip(x, y))
               for y in states] for x in states]
    tn = power(matrix, n)
    single = both = free = 0
    for i, x in enumerate(states):
        for j, y in enumerate(states):
            mark = test[x[1:3]] * test[y[1:3]]
            if x[:1]+x[3:] == y[:1]+y[3:]:
                single += tn[i][j]*mark
            weight = tn[i][j]*mark*test[x[4:6][::-1]]*test[y[4:6][::-1]]
            free += weight  # sum before averaging the two missing ties
            if x[::3] == y[::3]:
                both += weight
    assert 4*both <= (2**6)*free and free <= (2**6)*4*both
    assert free <= 4*norm**2 * max(map(sum, tn))
    return trace(tn), single, both


def run():
    for n in (2, 4):
        step, (fwd, rev, none, full) = columns(n)
        for count in (2, 4, 6):
            z = trace(power(step, 3*count))
            rest = power(step, 3*(count-1))
            one = trace(multiply(fwd, rest))
            copies = trace(power(multiply(fwd, rev), count//2))
            assert one**count <= copies*z**(count-1)
            if count == 2:
                assert (z, one, copies) == rows(n)
                assert all(trace(multiply(bad, rest)) != one for bad in (none, full))
                assert trace(multiply(fwd, fwd)) != copies
                print(f"period {n}, side 6, (Z, {norm}Z1, {norm**2}Z2) = {z, one, copies}")
            budget()
    print("6 reflection inequalities, 2 time-transfer comparisons, 6 mutants rejected")


if __name__ == "__main__":
    budget()
    run()
    print("nice, peak RSS bytes", budget(), file=sys.stderr)
