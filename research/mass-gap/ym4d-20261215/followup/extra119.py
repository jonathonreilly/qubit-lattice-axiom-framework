"""Exact cubical incidences and Taylor enclosures for the two shells."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import factorial

def shift(x, axis, steps):
    return tuple(a + (steps if j == axis else 0) for j, a in enumerate(x))

def cube_faces(x, axes):
    return {(shift(x, j, b), tuple(sorted(set(axes) - {j})))
            for j in axes for b in (0, 1)}

def shells():
    zero = (0, 0, 0, 0)
    center = (zero, (0, 1))
    first = Counter()
    outer = Counter()
    wrong = Counter()
    for a, sign in product((2, 3), (-1, 1)):
        axes = (0, 1, a)
        base = shift(zero, a, min(sign, 0))
        near = cube_faces(base, axes)
        assert center in near
        first.update(near - {center})
        for face in near - {center}:
            x, dirs = face
            normal, = set(axes) - set(dirs)
            step = 1 if x[normal] > base[normal] else -1
            new = cube_faces(shift(base, normal, step), axes)
            assert new & near == {face}
            outer.update(new - {face})
            bad = cube_faces(shift(base, normal, 1), axes)
            wrong.update(bad - {face})
    assert first.total() == len(first) == 20
    assert not (set(outer) & (set(first) | {center}))
    expected = {(shift(zero, i, sign), (0, 1))
                for i, sign in product((0, 1), (-1, 1))}
    assert {q for q, n in outer.items() if n == 4} == expected
    assert Counter(outer.values()) == {1: 84, 4: 4}
    assert sum(n*n for n in outer.values()) == 148
    assert set(wrong) & set(first)   # never extending backward fails

def atan_sum(x, last):
    return sum((-1)**j * x**(2*j+1)/(2*j+1) for j in range(last+1))

def cosine(x, last):
    return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(last+1))

def constants():
    # Machin's identity. Alternating Taylor bounds enclose pi.
    a, b = Q(1, 5), Q(1, 239)
    lo = 16*atan_sum(a, 7)-4*atan_sum(b, 4)
    hi = 16*atan_sum(a, 8)-4*atan_sum(b, 3)
    assert 3 < lo < hi < Q(22, 7)
    ring = 20*(1-cosine(lo/10, 4))
    assert hi*hi/8-ring < 1-cosine(lo/4, 4)
    lower = 1+ring+(Q(1, 2)-hi*hi/384)*4*lo*lo/148
    upper = 1+hi*hi/8-20*(lo*lo/200-1+cosine(hi/10, 5))
    assert Q(21, 10) < lower < upper < Q(4000, 1797)
    assert 1+lo*lo/8 > Q(4000, 1797)  # discarding the slack fails

if __name__ == "__main__":
    shells()
    constants()
    print("Two Bianchi shells, multiplicities and rational thresholds pass")
