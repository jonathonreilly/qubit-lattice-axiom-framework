"""Small exact controls for EC219, including an independent spatial solve."""
from fractions import Fraction as F
from itertools import product, permutations


def solve(a, b):
    rows = [[F(x) for x in row+[rhs]] for row, rhs in zip(a, b)]
    for i in range(len(rows)):
        p = rows[i][i]
        assert p > 0
        rows[i] = [x/p for x in rows[i]]
        for j in range(len(rows)):
            if j != i:
                f = rows[j][i]
                rows[j] = [x-f*y for x, y in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


def variational():
    # Solve on a 3-cube torus with one point fixed. The discrete target
    # excludes the zero mode before coordinate averaging.
    sites = list(product(range(3), repeat=3))
    edges = [(n, sites.index(tuple((x+(j == k)) % 3
                                   for k, x in enumerate(z))))
             for n, z in enumerate(sites) for j in range(3)]
    a = [[0]*len(sites) for _ in sites]
    for x, y in edges:
        a[x][x] += 1
        a[y][y] += 1
        a[x][y] -= 1
        a[y][x] -= 1
    source = [int(n == edges[0][1])-int(n == 0) for n in range(len(sites))]
    q = solve([row[:-1] for row in a[:-1]], source[:-1])+[F(0)]
    j = sum((q[y]-q[x])**2 for x, y in edges)
    b = q[edges[0][1]]-q[0]
    assert j == b == F(len(sites)-1, 3*len(sites))
    assert 2*b-j > 0 > -2*b-j
    print("Spatial solve: energy = dipole response =", b)


def contacts():
    for v in [(1, 4, 0, 3), (0, 0, 0, 1), (2, 3, 5, 7)]:
        ratios = [F(x[0]+x[1], sum(x)) for x in permutations(v)]
        assert sum(ratios)/len(ratios) == F(1, 2)
    # t = exp(-omega), q^2 = (1-t)^2/t. Average the two transverse
    # directions in the numerator over the spatial symmetry orbit.
    for t in [F(1, 5), F(1, 2), F(23, 24)]:
        q2 = (1-t)**2/t
        h = 1/t-t
        c0 = 1-F(2, 3)*q2/h
        c1 = -F(2, 3)*q2*t/h
        assert c1 < 0
        assert c0+2*c1/(1-t) == F(1, 3)
        assert c0-2*c1/(1-t) > F(1, 3)
    print("Contacts: permutation 1/2, axial 1/3, altered sign rejected")


def cross():
    # M skew, T positive with all entries positive. M T M is negative
    # semidefinite but a pairing between two different positive ends can rise.
    def pairing(x, y):
        return -2*x[0]*y[0]+x[1]*y[0]+x[0]*y[1]-2*x[1]*y[1]

    assert all(pairing(v, v) <= 0 for v in product(range(-2, 3), repeat=2))
    assert pairing((1, 0), (0, 1)) > 0
    print("Skew pair: different ends defeat the one-sided sign")


if __name__ == "__main__":
    variational()
    contacts()
    cross()
