"""Finite exact controls for TS219. Run under Python 3 with assertions."""
from fractions import Fraction as F
from itertools import product
from math import comb


def circle():
    # Enumerate four-row histories in a three-site ferromagnetic chain.
    states = list(product((-1, 1), repeat=3))

    def shift(x):
        return x[1:] + x[:1]

    def spatial(x):
        return 3 ** sum(a == b for a, b in zip(x, shift(x)))

    def kinetic(x, y):
        return 2 ** sum(a == b for a, b in zip(x, y))

    def step(x, y):
        return spatial(x) * kinetic(x, y) * spatial(y)

    k = {(x, y): sum(step(x, z) * step(z, y) for z in states)
         for x, y in product(states, repeat=2)}
    weights = [0, 0, F(0)]
    last = [F(0)] * 3
    first = {}
    for x, z, y, w in product(states, repeat=4):
        start = step(x, z) * step(z, y)
        p = start * step(y, w) * step(w, x)
        q = start * step(y, w) * step(w, shift(x))
        l = p * F(k[y, shift(x)], k[x, y])
        first[x, z, y] = first.get((x, z, y), 0) + q - l
        for j, v in enumerate([p, q, l]):
            weights[j] += v
            # Kinetic eigenvalues 3,1 on constants and signs for counting measure.
            h = F(2, 27) - F(2 * x[0] * w[0], 9)
            last[j] += v * h / (spatial(w)**2 * kinetic(y, w))
    assert set(first.values()) == {0}
    assert weights[0] > weights[1] == weights[2] > 0
    assert last[0] == last[2] == 0 < last[1]
    assert weights[0] == sum(c*c for c in k.values())
    assert weights[1] == sum(c*k[y, shift(x)] for (x, y), c in k.items())
    # The unlogged ratios pair to reciprocal values at equal weight.
    for (x, y), c in k.items():
        assert k[shift(x), shift(y)] == c
    assert any(k[x, y] != k[y, shift(x)] for x, y in k)
    print("Circle: 4096 histories, exact half marginal, affinity and final test")


def geometry():
    counts = set()
    bad = set()
    for s in range(4, 13):
        for r in range(1, s//2 + 2):
            for x, y in product(range(s), repeat=2):
                corners = [(x, y), ((x+1) % s, y),
                           ((x+1) % s, (y+1) % s), (x, (y+1) % s)]
                for box, seen in [(True, counts), (False, bad)]:
                    interior = []
                    for a, b in corners:
                        i, j = min(a, s-a), min(b, s-b)
                        interior.append((max(i, j) if box else i+j) <= r)
                    seen.add(sum(a and b for a, b in
                                 zip(interior, interior[1:] + interior[:1])))
    assert counts == {0, 1, 4}
    assert 2 in bad
    print("Cut: boxes use 0, 1 or 4 edges, diamond countertest uses 2")


def walk():
    for b in range(2, 14):
        p, q = F(3, 8), F(5, 8)
        for n in range(b-1, 5*b, 2):
            # Reflection enumeration before the final left step.
            def binom(k):
                return comb(n-1, k) if 0 <= k < n else 0

            right = (n-b+1)//2
            paths = sum(binom(right+j*b) - binom(right+b-1+j*b)
                        for j in range(-4, 5))
            assert paths >= 0
            forward = paths * p**(n-right) * q**right
            reverse = paths * q**(n-right) * p**right
            assert forward == reverse * (p/q)**(b-1)
            if n == b-1:
                assert forward == p**n and forward != reverse
            # Direct absorbing walk, comparing the flux at step n.
            a = [F(i == b-1) for i in range(b+1)]
            for _ in range(n-1):
                a = [0]+[p*a[i+1]+q*a[i-1] for i in range(1, b)]+[0]
            assert p*a[1] == forward
    print("Walk: exact first-passage counts agree, opposite drift changes cost")


if __name__ == "__main__":
    circle()
    geometry()
    walk()
