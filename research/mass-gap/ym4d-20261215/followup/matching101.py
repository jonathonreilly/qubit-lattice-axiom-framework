"""Finite algebra and counting diagnostics for MC101, standard Python only."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod


class WordSum(Counter):
    def __mul__(self, rhs):
        out = WordSum()
        for u, a in self.items():
            for v, b in rhs.items():
                out[u + v] += a * b
        return out

    def __add__(self, rhs):
        out = WordSum(self)
        out.update(rhs)
        return out

    def __sub__(self, rhs):
        out = WordSum(self)
        out.subtract(rhs)
        return out


def bracket(a, b):
    return a * b - b * a


def test_commuting():
    l, k, i, j = (WordSum({u: 1}) for u in "lkij")
    li, lj, ki, kj = [bracket(a, b) for a in (l, k) for b in (i, j)]
    first = i*j*l*k + li*kj + ki*lj
    second = j*li*k + i*lj*k + i*kj*l + j*ki*l
    third = (bracket(li, j)*k + bracket(ki, j)*l + i*bracket(l, kj)
             + j*bracket(l, ki) + bracket(bracket(l, ki), j))
    assert not any((first + second + third - l*k*i*j).values())
    assert any((first + second - l*k*i*j).values())
    print("double commutation: exact in the free algebra; dropping last line fails")


def path(z):
    halves, center = [], []
    for axis, r in enumerate(z, 1):
        step = axis if r > 0 else -axis
        halves.extend([step] * (abs(r) // 2))
        if r % 2:
            center.append(step)
    if next((v for v in z if v), 1) < 0:
        center.reverse()
    return halves + center + halves[::-1]


def test_paths():
    total = 0
    for z in product(range(-6, 7), repeat=4):
        steps = path(z)
        assert len(steps) == sum(map(abs, z))
        assert path(tuple(-a for a in z)) == [-a for a in steps[::-1]]
        assert [steps.count(i) - steps.count(-i) for i in range(1, 5)] == list(z)
        total += 1
    print("reversed shortest paths:", total)


def test_walk():
    # Test the flat trace and convolution against the direct four-dimensional
    # difference stencil. P has holding weight 24 and unit weights on neighbors.
    zero = (0,) * 4
    nbr = tuple(d for d in product((-1, 0, 1), repeat=4) if sum(map(abs, d)) == 1)
    assert len(nbr) == 8

    def neighbors(x):
        for d in nbr:
            yield tuple(a+b for a, b in zip(x, d))

    for n in (1, 2, 5):
        walks = [Counter({zero: 1})]
        for k in range(2*n):
            walk = Counter()
            for x, value in walks[-1].items():
                walk[x] += 24 * value
                for y in neighbors(x):
                    walk[y] += value
            assert sum(walk.values()) == 32**(k+1)
            walks.append(walk)
        g = Counter()
        for j in range(n):
            for x, value in walks[j].items():
                g[x] += value * 32**(n-1-j)
        scale = 32**n
        assert sum(g.values()) == n * scale // 32
        assert sum(v*v for v in g.values()) == sum(
            walks[j+k][zero] * 32**(2*n-2-j-k) for j, k in product(range(n), repeat=2))
        h = {x: 8*g[x] - sum(g[y] for y in neighbors(x)) for x in walks[n]}
        assert all(h[x] == scale*(x == zero)-walks[n][x] for x in h)
        first = 9*Fraction(h[zero], scale)
        second = 18*Fraction(sum(v*v for v in h.values()), scale**2)
        assert first - second/4 == Fraction(9, 2)*(1-Fraction(walks[2*n][zero], scale**2))
        print("flat variance certificate", n, first - second/4)


def test_frequency():
    total = 0
    for size in range(2, 18):
        def dist(k):
            return min(k % size, (-k) % size)
        for q in product(range(size), repeat=3):
            # Cyclic distances count numerator steps before the chord bound.
            assert 2*max(dist(sum(q[j:])) for j in range(3)) >= max(map(dist, q))
            total += 1
    assert total == sum(prod((size,)*3) for size in range(2, 18))
    print("suffix frequency selections:", total)


if __name__ == "__main__":
    test_commuting()
    test_paths()
    test_walk()
    test_frequency()
