"""Exact Taylor control for GF80 on a face with three active links."""

from itertools import product
from math import comb
import resource
import sys

from controls import check, resources

ONE = (1, 0, 0, 0)
ZERO = (0, 0, 0, 0)
# Adjoint rotations from Haar on the quaternion group.
FRAMES = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
AXES = ((1, 2, -1), (0, 1, 2), (0, 0, 0), (3, 1, 2))
FIELD = ((1, 1, 1, 1), (0, 2, 0, 0), (1, 1, 1, -1), (0, 0, 0, 2))
# Every field quaternion has norm two. Divide the final trace by 16.
BASES = (0, 1, 2, 0)


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def conj(x):
    a, b, c, d = x
    return a, -b, -c, -d


def const(x):
    return (x,) + (ZERO,)*4


def times(f, g):
    # Derivatives at the origin, with the binomial Leibniz factors.
    result = []
    for n in range(5):
        v = [0]*4
        for i in range(n+1):
            for j, a in enumerate(mul(f[i], g[n-i])):
                v[j] += comb(n, i) * a
        result.append(tuple(v))
    return tuple(result)


def inverse(f):
    return tuple(map(conj, f))


def draw(pair):
    frames = pair + (FRAMES[0],)
    out = []
    for axis, base in zip(AXES, BASES):
        v = (0,) + tuple(a*b for a, b in zip(axis, frames[base]))
        jet = [ONE]
        for _ in range(4):
            jet.append(mul(v, jet[-1]))
        out.append(tuple(jet))
    return out


def apply(a, b):
    return [times(x, y) for x, y in zip(a, b)]


def face(links):
    a, b, c, d = links
    hol = times(times(a, b), inverse(times(d, c)))
    return [q[0] for q in hol]


def main():
    resources()
    draws = [draw(pair) for pair in product(FRAMES, repeat=2)]
    initial = [const(q) for q in FIELD]
    count = noncommuting = 0
    sums = [0]*5
    max_second = 0
    for a, b in product(draws, repeat=2):
        combined = apply(a, b)
        noncommuting += combined != apply(b, a)
        moved = apply(list(map(inverse, combined)), initial)
        check(apply(combined, moved) == initial)
        entries = [face(apply(a, moved)), face(apply(b, moved)),
                   face(moved), face(initial)]
        delta = [x+y-z-w for x, y, z, w in zip(*entries)]
        check(delta[0] == delta[1] == 0)
        max_second = max(max_second, abs(delta[2]))
        sums = [x+y for x, y in zip(sums, delta)]
        count += 1
    check(noncommuting > 0 and max_second > 0)
    check(sums[:4] == [0]*4)
    print("ordered frame pairs", count, "noncommuting", noncommuting)
    print("maximum absolute second derivative at scale 16", max_second)
    print("summed derivatives at scale 16", sums)
    print("through cubic order cancelled exactly")
    resources()
    print("peak RSS raw", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          file=sys.stderr)


if __name__ == "__main__":
    main()
