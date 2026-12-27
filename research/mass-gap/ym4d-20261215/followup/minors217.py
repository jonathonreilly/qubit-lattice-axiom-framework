"""MR217. Run with python3 -I minors217.py. Only exact finite controls."""
from fractions import Fraction as F
from itertools import product
from math import prod, gcd, comb


def tensor(a, b):
    return [[u*v for u in x for v in y] for x in a for y in b]


def valuation(a, p):
    if not a:
        return 10**6
    n = 0
    while a % p == 0:
        n += 1
        a //= p
    return n


def pivots(a, p):
    # Eliminate over rational numbers integral at this prime.
    a = [list(map(F, row)) for row in a]
    out = []
    while a:
        n = len(a)
        v, i, j = min((valuation(a[i][j].numerator, p)
                       - valuation(a[i][j].denominator, p), i, j)
                      for i in range(n) for j in range(n))
        out.append(v)
        a[i], a[0] = a[0], a[i]
        for row in a:
            row[j], row[0] = row[0], row[j]
        a = [[row[c] - row[0]*a[0][c]/a[0][0] for c in range(1, n)]
             for row in a[1:]]
    return out


def all_places():
    # Primitive positive tables with determinant 4, 6, 9, 25.
    dets = (4, 6, 9, 25)
    a = [[1]]
    for d in dets:
        a = tensor(a, [[1, 1], [1, 1+d]])
    n = len(dets)
    for p in [2, 3, 5, 7]:
        v = pivots(a, p)
        expected = sorted(valuation(prod(d for d, b in zip(dets, bits) if b), p)
                          for bits in product([0, 1], repeat=n))
        assert v == expected
        for k in [1, 2, 3]:
            for s in range(2, comb(n, k)+1):
                price = sum(max(0, s - sum(e < q for e in v))
                            for q in range(1, max(v)+2))
                assert price == sum(v[:s])
                assert n*price <= s*k*sum(valuation(d, p) for d in dets)
    # Rank by nonzero determinant modulo 4 misses a dimension of 2 I.
    assert 2*2 % 4 == 0
    assert sum(e < 2 for e in pivots([[2, 0], [0, 2]], 2)) == 2


def quaternion(a, b):
    w, x, y, z = a
    v, i, j, k = b
    return w*v-x*i-y*j-z*k, w*i+x*v+y*k-z*j, w*j+y*v+z*i-x*k, w*k+z*v+x*j-y*i


def plaquette():
    # The two inverse edges are already reversed in both lists.
    axes = [tuple(F(sign*int(i == j)) for i in range(4))
            for j in range(4) for sign in (-1, 1)]
    x = [(F(3, 5), F(4, 5), F(0), F(0)), axes[3], axes[7], axes[5]]
    def face(y):
        a, b, c, d = y
        return quaternion(quaternion(a, b), quaternion(c, d))[0]
    target = face(x)
    assert target
    def term(z):
        return face(z)*prod((1+sum(u*v for u, v in zip(a, b)))/2
                            for a, b in zip(x, z))
    out = sum(term(z) for z in product(axes, repeat=4)) / 8**4
    assert out == target / 8**4
    assert out != target / 4**4


def projected():
    # A charged two-state example with a rational paired probability.
    m = [[7, 3], [3, 7]]
    c = tensor(m, m)
    c = [[c[i][j] + c[3-i][j] for j in range(4)] for i in range(4)]
    a = [[v*v for v in row] for row in c]
    scale = gcd(*(v for row in a for v in row))
    a = [[v//scale for v in row] for row in a]
    assert a[0][0]*a[1][1] > a[0][1]*a[1][0]
    h = sum(map(sum, a))
    b = tensor(a, a)
    assert sum(map(sum, b)) == h*h
    assert gcd(*(v for row in b for v in row)) == 1


if __name__ == "__main__":
    all_places()
    plaquette()
    projected()
    print("MR217 arithmetic, quaternion and projected controls passed")
