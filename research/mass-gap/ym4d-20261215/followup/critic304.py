"""AM304 finite algebra controls. No Wilson heat or continuum estimate is sampled."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import e, exp, pi, sin


def geometry():
    # A reversed/forward two-cell axis times the other three binary axes.
    grid = list(product((0, 3, 8, 11), (0, 4), (0, 5), (0, 6)))
    width = (2, 3, 4, 5)
    for i, j, k in permutations(grid, 3):
        assert any(k[a] > max(i[a], j[a]) + width[a]
                   or k[a] < min(i[a], j[a]) - width[a]
                   for a in range(4)) or any(
                   i[a] > max(j[a], k[a]) + width[a]
                   or i[a] < min(j[a], k[a]) - width[a] for a in range(4))
        # Keeping i and j fixed, a move beyond j opposite i always exists.
        assert any(abs(i[a] - j[a]) > width[a] for a in range(4))
    # Exterior half-spaces intersect when their axes differ.
    def component(d):
        signs = set(product(range(d), (-1, 1)))
        reached = {(0, 1)}
        for _ in range(len(signs)):
            reached |= {u for u in signs if any(u[0] != v[0] for v in reached)}
        return len(reached)
    assert component(4) == 8 and component(1) == 1


def matching():
    # Unit coordinate vectors and a second orthonormal Walsh basis.
    basis = [tuple(Q(i == j) for j in range(4)) for i in range(4)]
    walsh = [tuple(Q((-1)**bin(i & j).count('1'), 2)
                   for j in range(4)) for i in range(4)]

    def absolute_sum(vectors):
        return sum(abs(sum(a*b for a, b in zip(x, y)))
                   for x, y in combinations(vectors, 2))

    # The first control saturates the matching bound. The second has only
    # cross-edges between two levels, with no ordered triple in that axis.
    assert absolute_sum(basis + basis) == 4
    assert absolute_sum(basis + walsh) == 8 > 4
    # At n periods, count just cross-orientation pairs with fixed offset.
    for n in (2, 3):
        cells = list(product(range(n), repeat=4))
        for offset in ((0, 0, 0, 0), (1, -1, 1, 0), (2, 1, -1, -1)):
            actual = sum(tuple(y - x for x, y in zip(i, j)) == offset
                         for i in cells for j in cells)
            expected = 1
            for k in offset:
                expected *= max(n-abs(k), 0)
            assert actual == expected


def windows():
    # Integrate the periodized interval exactly, in turns. Radii over
    # a half turn require overlapping translates with their multiplicities.
    for a in (Q(1, 5), Q(1, 2), Q(7, 4), Q(11, 3)):
        lengths = [max(0, min(1, k+a) - max(0, k-a)) for k in range(-6, 7)]
        assert sum(lengths) / (2*a) == 1
        if a > Q(1, 2):
            assert min(1, 2*a) / (2*a) < 1
        for k in range(1, 9):
            u = 2*pi*k*float(a)
            assert abs(sin(u)/u) <= 1
    # The primitive is -exp(-u)*(u**3 + 3*u**2 + 6*u + 6).
    for u in (Q(0), Q(1, 3), Q(1)):
        poly = u**3 + 3*u*u + 6*u + 6
        assert poly - (3*u*u + 6*u + 6) == u**3
    assert 0.1 < 6 - 16/e < 0.12
    # Check the lag comparison direction, including its first interval.
    for r in range(5):
        for t in (r+0.125, r+0.875):
            assert exp(-r) >= exp(-t)
            assert exp(-r-1) < exp(-t)


def spectral():
    for n in (2, 8, 32):
        levels = [Q(1, 2**k) for k in range(1, n+1)]
        # A truncated gapped list and the partial sums of the gapless list.
        assert sum(x**5 / x**4 for x in levels) == 1-Q(1, 2**n)
        assert sum(x**4 / x**4 for x in levels) == n
        for j, x in enumerate(levels):
            assert sum(y**4 for y in levels[j:]) <= Q(16, 15)*x**4
        # One zero level in n unit columns has weight 1/n even as its
        # individual zero-energy projection remains exactly one.
        assert sum([1] + [0]*(n-1)) * Q(1, n) == Q(1, n)


if __name__ == '__main__':
    geometry()
    matching()
    windows()
    spectral()
    print('AM304 finite geometry, signed matching, windows and spectra passed')
