"""SQ289. Exact digit covers and finite skew-complex checks."""
from itertools import combinations, product
from math import isqrt
from collections import defaultdict


def digits(n, d):
    b = 1 + isqrt(n-1)
    assert d <= n//b
    I = list(range(b))
    J = [j*n//b for j in range(b)]
    A1 = [z+u*b for z in I for u in range(d)]
    B2 = [(z+v)%n for z in J for v in range(d)]
    assert len(set(A1)) == len(set(B2)) == b*d
    def coverage(a, bset):
        w = [0]*n
        for x in a:
            for y in bset:
                w[(y-x)%n] += 1
        return min(w)
    assert coverage(A1,J)*coverage(I,B2)*coverage(I,J) >= d*d
    if n == b*b:
        assert coverage(I,J[:-1]) == 0


def tubes():
    n, t = 8, 2
    s = (3,2,1)
    def step(x,j):
        y = list(x)
        y[j] += 1
        carry, y[0] = divmod(y[0],t)
        return (y[0],)+tuple((y[h+1]+carry*s[h])%n for h in range(3))
    at = defaultdict(list)
    for x in product(range(t),range(n),range(n),range(n)):
        for axes in combinations(range(4),3):
            boundary = set()
            for i in axes:
                j,k = (j for j in axes if j!=i)
                boundary.update(((x,j,k),(step(x,i),j,k)))
            for face in boundary:
                at[face].append(boundary)
    # Work with the true electric seam word, restricted to one thickened sweep.
    start = (0,0,0,0)
    path = [0]*t + [2]*(n-s[1]) + [3]*(n-s[2]) + [1]*(n-s[0])
    surface = set()
    x = start
    for i in path:
        if i != 1:
            z = x
            for _ in range(n):
                face = (z,min(i,1),max(i,1))
                surface.symmetric_difference_update([face])
                z = step(z,1)
        x = step(x,i)
    assert x == start
    seen = surface.copy()
    for depth in [1,2]:
        inner = seen.copy()
        seen.update(w for f in inner for cube in at[f] for w in cube)
        assert all(len(at[f]) == 4 and all(c <= seen for c in at[f]) for f in inner)
        seam = {f for f in seen if f[1:] == (0,1) and
                f[0][0] == t-1 and f[0][1] == n-1}
        assert len(seam & surface)%2
        assert all(len(seam & c)%2 == 0 for f in seen for c in at[f] if c <= seen)
        # One face on the central cycle cannot flip alone after the thickening.
        for f in surface:
            assert any(c <= seen and len(c & (seam ^ {f}))%2 for c in at[f])
        if depth == 1:
            assert len(seen) < len(at)
            assert any(not c <= surface for f in surface for c in at[f])


for n in [32,64,72,80,121,128,136,1000,1024]:
    digits(n, min(7,n//(1+isqrt(n-1))))
tubes()
print("SQ289: cyclic symbol sets, local closure and missing-face controls passed")
