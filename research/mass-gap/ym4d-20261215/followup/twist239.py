"""Exact controls for PB239b, including a broken twist and overlap."""
from fractions import Fraction as F
from itertools import product

for N in range(3, 10):
    w = [i*(N-i) for i in range(N+1)]
    for inner in product((1, 4), repeat=N-1):
        v = (0, *inner, 0)
        P = F(sum((x-y)**2 for x, y in zip(v, v[1:])), 2)
        assert P == sum(x*x-x*y for x,y in zip(v, v[1:]))
        assert sum(v)**2 <= P*sum(w)
    for i in range(N):
        for j in range(i+1, N):
            d = [int(i<=q<j) for q in range(N)]
            h = [F(j-i, 2)]
            for b in d:
                h.append(h[-1]-b)
            assert h[-1] == -h[0] and h[-1] != h[0]
            for a in product((-1, 1), repeat=N):
                X = (*a, -a[0])
                change = sum((X[q+1]-X[q]+h[q+1]-h[q])**2 -
                             (X[q+1]-X[q])**2 for q in range(N))
                assert -change/2 == X[j]-X[i]-F(j-i, 2)
for N in range(512, 3000):
    k = (257*N)//512 - (255*N+511)//512 + 1
    assert 512*k >= N
assert 4*(3*F(22,7)**2+2)/256 < 1
assert 6*F(1, 6)*512**2 == 512**2
print("PB239b: exact shifts, cap symmetry interval, and weight costs OK")
