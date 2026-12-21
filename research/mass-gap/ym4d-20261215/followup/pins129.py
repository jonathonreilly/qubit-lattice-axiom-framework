"""Exact exponent balances and triangular plaquette ordering for PI129."""

from fractions import Fraction as F
from itertools import product


def balances():
    p, j = F(1, 8), -F(1, 4)
    assert 4*p == F(1, 2) and 4*j + 1 == 0
    assert 8*p == 1 and 8*j + 1 < 0
    x, y = (1-3*p)/4, 3*(1-j)/4
    assert (x, y) == (F(5, 32), F(15, 16))
    a, l = 3/(1-x), y/(1-x)
    assert (a, l) == (F(32, 9), F(10, 9))
    assert (4-a*p, 1-j-l*p) == (a, l)
    assert F(7, 2) < a < F(80, 21)
    assert 2*p*9 > 1  # untruncated b^2 can exceed m
    print("Uniform powers", a, l)


def triangle(b):
    def shift(v, i, k):
        return tuple(z + (k if j == i else 0) for j, z in enumerate(v))

    def face(v, i):
        return {(v, i), (v, 3), (shift(v, i, 1), 3), (shift(v, 3, 1), i)}

    free = set()
    for x in product(range(b+1), repeat=4):
        for i in range(4):
            if x[i] >= b or any(x[j] in (0, b) for j in range(4) if j != i):
                continue
            if i == 3 and x[3] < b-1:
                continue  # temporal tree link
            free.add((x, i))
    assert len(free) == (3*b+1)*(b-1)**3
    # The next pivot must disappear from every face remaining after its own.
    order = sorted(free, reverse=True, key=lambda z: (z[1] == 3, z[0][0 if z[1] == 3 else 3]))
    faces = [face(shift(x, 0, -1), 0) if i == 3
             else face(shift(x, 3, -1), i) for x, i in order]
    seen = set()
    for edge, f in zip(order, faces):
        assert edge in f and not (f & seen)
        seen.add(edge)
    if b >= 3:
        assert any(len(f & free) > 1 for f in faces)  # reverse order fails
    print("Side and pivots", b, len(seen))


if __name__ == "__main__":
    balances()
    for side in (2, 3, 4, 7, 9):
        triangle(side)
