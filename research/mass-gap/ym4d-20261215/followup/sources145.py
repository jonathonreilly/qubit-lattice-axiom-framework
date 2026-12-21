"""Exact finite checks of the graph changes and equal increments."""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as Q
from math import prod


def graph_check(shape):
    s, B, r = 8, 4, 3
    h = s//2
    nx = (1, 0, 3, 4, 5, 6, 7, 2)
    sides = (8, h, h, s, s) if shape else (1, 2*r*B, s, s, s)

    def shift(v, d, new):
        tile, *pos = v
        original = pos[d]
        pos[d] = (original+1) % sides[d+1]
        if shape:
            if d < 2 and pos[d] == 0:
                if new:
                    tile = tile if d == 0 else nx[tile]
                else:
                    tile ^= (2 >> d)
        elif d == 0:
            a = B if new else r*B
            if original == a-1:
                pos[d] = 0
            if original == 2*r*B-1:
                pos[d] = a
        return (tile, *pos)

    count = 0
    for v in product(*(range(x) for x in sides)):
        for i, j in combinations(range(4), 2):
            ab = [[shift(v, k, n) for k in (i,j)] for n in (0,1)]
            if ab[0] == ab[1]:
                continue
            count += 1
            for n in (0,1):
                a,b = ab[n]
                c,d = ab[1-n]
                assert shift(a,j,n) == shift(b,i,n)
                endpoints = Counter([v,a,v,b,c,shift(c,j,n),d,shift(d,i,n)])
                assert any(m % 2 for m in endpoints.values())
    if shape:
        assert 4*s**3 <= count <= 24*s**3
        assert count == (3*h*11-3)*s*s
    else:
        assert count == 9*s**3
    return count


def steps(N):
    base = (Q(1,2), Q(3,4), Q(7,9))
    factor = (Q(1,3), Q(2), Q(3,2))
    Z = lambda j: sum(x*y**j for x,y in zip(base,factor))
    ratio = prod(Z(j+1)/Z(j) for j in range(N))
    second = prod(Z(j+2)/Z(j) for j in range(N))
    assert ratio == Z(N)/Z(0)
    assert second/ratio**2 == Z(N+1)*Z(0)/(Z(1)*Z(N)) > 1
    assert second/ratio**2 != Z(N+1)/Z(N)


for N in (1, 2, 7, 31):
    steps(N)
for s in (12, 24, 36):
    Z = lambda u: 1 + 3*Q(4,5)**u + 17*Q(1,2)**u
    H4 = Z(s)*Z(s//3)**3/Z(s//2)**4
    assert H4 >= 1
    for scalar in (Q(1,2), Q(2)):
        W = lambda u: 41*scalar**u*Z(u)
        assert W(s)*W(s//3)**3/W(s//2)**4 == H4
        assert W(s)*W(s//3)**3/W(s//2)**3 != H4
print("Changed faces, A and G", graph_check(False), graph_check(True))
print("Opposite gauge signs, matched factors and independent increments passed")
