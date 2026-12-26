"""Finite checks of CO210b. Run with Python 3, no Wilson sampling."""
from itertools import product, combinations
from fractions import Fraction as F


def curl(c, color=None):
    # Spatial coloring by direction and parity of spatial start.
    def link(x, i):
        if i == 3:
            return 0
        s = sum(x[:3]) % 2
        return c[i] * (1 - 2*s) if color in (None, (i, s)) else 0

    def move(x, i):
        return tuple((y + int(i == j)) % 4 for j, y in enumerate(x))
    total = 0
    for x in product(range(4), repeat=4):
        for i, j in combinations(range(4), 2):
            d = link(x, i) + link(move(x, i), j) - link(move(x, j), i) - link(x, j)
            total += d*d
    return F(total, 4**4)


wave = [1, -1, 0]
energy = curl(wave)
diagonal = sum(curl(wave, ij) for ij in product(range(3), range(2)))
assert (energy, diagonal, curl([1, 1, 1])) == (24, 8, 0)
print("transverse, diagonal, longitudinal", energy, diagonal, curl([1, 1, 1]))
for m in (1, 2, 4):
    def clip(x):
        return min(m, max(-m, x))
    for f, g, z in product(range(-8, 9), repeat=3):
        lm = clip(f) + clip(g)
        bad = max(abs(f), abs(g)) > m or abs(z) > 2*m
        assert abs(lm) <= min(2*m, abs(f+g))
        assert abs(z-lm) <= 2*abs(z)*bad + min(4*m, abs(z-f-g))
for k in range(-9, 10):
    t = F(k, 10)
    # Unit a,b, inner product t. Residuals a-tb,b-ta.
    ab = t - t - t + t**3
    assert ab == -t*(1-t*t)
    if k > 0:
        assert ab < 0
print("clipped sums and signed singular directions passed")
