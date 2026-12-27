"""Run python3 -I hopf218.py. Exact finite implications, no Wilson gap test."""
from itertools import product, permutations
from fractions import Fraction as F


def check_modes(s):
    grid = list(product(range(s), repeat=3))
    lines = {p for p in grid if p[1:] == (0, 0) or
             (p[1] == p[2] and all(2*u % s == 0 for u in p))}
    assert len(lines) == s + 2*(s % 2 == 0)
    for p in grid:
        if any(q in lines for q in permutations(p)):
            continue
        for q in permutations(p):
            reflected = ((-q[0]) % s, q[1], q[2])
            r = tuple((a-b) % s for a, b in zip(q, reflected))
            if r in lines and any(r):
                break
        else:
            raise AssertionError(p)
    if s % 4:
        return
    costs = []
    for k in product(range(-2, 3), repeat=3):
        if not any(k):
            continue
        momentum = tuple((s//4)*(sum((1 if i == j else 2)*v
                                     for j, v in enumerate(k)) % 4)
                         for i in range(3))
        if momentum in lines:
            costs.append(sum(v*v for v in k))
    assert min(costs) == 4


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def quadratic(z):
    a, b, c, d = z
    return a*a+b*b-c*c-d*d, 2*(a*c+b*d), 2*(b*c-a*d)


def check_hopf():
    vectors = list(product(range(-1, 2), repeat=4))
    for x in vectors:
        u = quadratic(x)
        assert dot(u, u) == dot(x, x)**2
        for y in vectors:
            v = quadratic(y)
            # Exact squared chord inequality after clearing the radical.
            # 2<u,v> >= (8<x,y> - 3(|x|²+|y|²)) |x||y|.
            a = 2*dot(u, v)
            b = 8*dot(x, y) - 3*(dot(x, x)+dot(y, y))
            if b > 0:
                assert a >= 0 and a*a >= b*b*dot(x, x)*dot(y, y)
            elif a < 0:
                assert b < 0 and a*a <= b*b*dot(x, x)*dot(y, y)


def check_pair():
    # Difference between a single conditional pair and using two pairs.
    n = 4
    w = [F(3, 8), F(1, 8), F(3, 8), F(1, 8)]
    Y = [[F(1 + (x == y), 5) for y in range(n)] for x in range(n)]
    def c(g, x, y):
        return Y[(x+g) % n][y]
    pairs = list(product(range(n), repeat=2))
    A = {(x, y): sum(w[g]*c(g, x, y) for g in range(n))**2
         for x, y in pairs}
    W = sum(A.values())
    overlaps = {(g, h): sum(c(g, x, y)*c(h, x, y) for x, y in pairs)
                for g, h in pairs}
    assert W == sum(w[g]*w[h]*a for (g, h), a in overlaps.items())
    assert W != sum(w[g]*w[h]*a*a for (g, h), a in overlaps.items())
    for (x, y), target in A.items():
        assert target/W == sum(w[g]*w[h]*a/W*c(g, x, y)*c(h, x, y)/a
                               for (g, h), a in overlaps.items())


if __name__ == "__main__":
    for side in range(4, 18):
        check_modes(side)
    check_hopf()
    check_pair()
    print("Residues, sharpness example, radial chords and shift laws verified.")
