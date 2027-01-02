"""Exact diagnostics accompanying the general hand proofs of row 2334."""

from fractions import Fraction as F
from itertools import product
from math import factorial, prod


def order_by_addition(character, sides):
    position = (0, 0, 0)
    for step in range(1, prod(sides) + 1):
        position = tuple((x + m) % n for x, m, n in zip(position, character, sides))
        if position == (0, 0, 0):
            return step
    raise AssertionError("character failed to close")


def check_geometry(sides, mesh):
    # Offset the first cut so the final segment and its interior cross the seam.
    cuts = [set((1 + i * mesh) % n for i in range(n // mesh)) for n in sides]
    vertices = list(product(*(range(n) for n in sides)))
    lengths = []
    for n, axis_cuts in zip(sides, cuts):
        cycles = []
        for start in axis_cuts:
            end = (start + 1) % n
            length = 1
            while end not in axis_cuts:
                end = (end + 1) % n
                length += 1
            cycles.append(length)
        assert sum(cycles) == n and all(mesh <= m < 2 * mesh for m in cycles)
        lengths.append(cycles)
    for a in range(3):
        starts = [v for v in vertices if all(v[c] in cuts[c] for c in range(a + 1))]
        assert len(starts) == prod(len(s) for s in cuts[:a + 1]) * prod(sides[a + 1:])
        for v in starts:
            u = list(v)
            count = 0
            while True:
                count += sum(u) % 2 == 0
                u[a] = (u[a] + 1) % sides[a]
                if u[a] in cuts[a]:
                    break
            assert count >= mesh // 2
    return tuple(tuple(sorted(axis)) for axis in lengths)


for j in range(4):
    sides = (8,) * j + (4,) * (3 - j)
    count = sum(order_by_addition(m, sides) == 2 for m in product(*(range(n) for n in sides)))
    assert count == 7
    print(f"order two, sides={sides}: {count}")

assert F(3, 12) >= F(1, 5) > F(3, 24)
assert order_by_addition((3, 0, 0), (24, 12, 12)) == 8
print("elongated witness: index 3, side 24, character order 8")

for D in range(2, 42):
    # Signed real sine/cosine pairs, plus the one real Nyquist coordinate.
    real_count = 1 + sum(2 for m in range(1, D) if F(m, D) >= F(1, 2))
    assert real_count == D + int(D % 2 == 0)
print("real band counts: even D + 1, odd D, for 2 through 41")

for sides, mesh in [((8, 8, 8), 6), ((16, 8, 8), 6), ((16, 16, 8), 7),
                    ((16, 16, 16), 7)]:
    print(f"cyclic segments, sides={sides}: {check_geometry(sides, mesh)}")

charge = F(1, 2**14)
weights = [8, 4, 2, 1]
both = 2 * sum(w * 2 * charge for w in weights)
one = 2 * sum(w * charge for w in weights)
assert (both, F(1, 100) - both) == (F(15, 4096), F(649, 102400))
assert (one, F(1, 100) - one) == (F(15, 8192), F(1673, 204800))
assert 2 * charge + F(1, 8192) == F(1, 4096)
assert 25**3 < 2**14 < 26**3
print(f"two-charge ceiling {both}, remaining {F(1, 100) - both}")
print(f"one-charge ceiling {one}, remaining {F(1, 100) - one}")

small = F(1, 100)
for _ in range(6):
    small = 70 * small**2
assert small * sum(16**i for i in range(9)) <= F(511 * 3, 20)
z = F(3, 10)
upper_exp = sum(z**i / factorial(i) for i in range(7)) + z**7 / factorial(7) / (1 - z / 8)
assert 1 / upper_exp >= F(457, 625)
print("six quadratic doublings, nine subsequent folds and purity constants: verified")
